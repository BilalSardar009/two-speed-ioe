"""Emulate Z distributed-cloud zones by replaying labelled flows, and summarise each zone-window.

Benign flows are spread uniformly over the zones. Each attack campaign (a run of flows with the same
label and gaps under 5 minutes) is replayed into a set of zones: distributed families (DDoS, botnet)
into `s_dist` zones at once, all other families into one zone. Every zone runs the same detector
on its own flows and raises an alert for a window when at least `m` flows are flagged with
confidence >= gamma.
"""
import json

import numpy as np
import pandas as pd

from .common import DISTRIBUTED, FAMILIES, quorum_key

EVID_COLS = {
    "Flow Pkts/s": "pkts_s", "Flow Byts/s": "byts_s", "Flow Duration": "dur_us",
    "Tot Fwd Pkts": "fwd", "Tot Bwd Pkts": "bwd", "TotLen Fwd Pkts": "fwdlen",
    "TotLen Bwd Pkts": "bwdlen", "SYN Flag Cnt": "syn", "RST Flag Cnt": "rst",
    "Dst Port": "dport", "Protocol": "proto", "Init Fwd Win Byts": "initwin",
}
GAP_S = 300
M_TRUE = 5  # attack flows needed for a window to count as an attack window (1..4 = 'trace', not scored)


def flows_for_replay(df, split, pred, conf, which):
    m = split == which
    cols = ["ts", "day", "label", "family"] + (["zone_name"] if "zone_name" in df.columns else []) + \
        [c for c in EVID_COLS if c in df.columns]
    fl = df.loc[m, cols].rename(columns=EVID_COLS).reset_index(drop=True)
    fl["pred"] = pred[m]
    fl["conf"] = conf[m]
    for c in EVID_COLS.values():
        if c not in fl.columns:
            fl[c] = 0.0
    return fl


def assign_zones(fl, Z, s_dist, seed, benign="fingerprint"):
    """benign='fingerprint': benign flows go to the zone of their sender profile (protocol, service port,
    initial TCP window), so one device class lives in one zone and its benign quirks stay local.
    benign='uniform': every benign flow to a random zone (spreads every benign burst over all zones)."""
    rng = np.random.default_rng(seed)
    zone = rng.integers(0, Z, len(fl))
    if benign == "fingerprint":
        key = (fl["proto"].values.astype(np.int64) * 65536 + fl["dport"].values.astype(np.int64)) * 1_000_003 \
            + fl["initwin"].values.astype(np.int64)
        h = pd.util.hash_array(key ^ np.int64(seed * 7919 + 17))
        zone = (h % np.uint64(Z)).astype(np.int64)
    episode = np.full(len(fl), -1, dtype=np.int64)
    att = np.where(fl["family"].values != "benign")[0]
    if len(att):
        sub = fl.iloc[att][["day", "label", "ts"]].copy()
        sub["i"] = att
        sub = sub.sort_values(["day", "label", "ts"])
        new = (sub["day"] != sub["day"].shift()) | (sub["label"] != sub["label"].shift()) | \
              (sub["ts"] - sub["ts"].shift() > GAP_S)
        sub["ep"] = new.cumsum() - 1
        fam = fl["family"].values
        for ep, g in sub.groupby("ep"):
            f = fam[g["i"].iloc[0]]
            k = min(s_dist, Z) if f in DISTRIBUTED else 1
            zs = rng.choice(Z, k, replace=False)
            zone[g["i"].values] = rng.choice(zs, len(g))
            episode[g["i"].values] = ep
    return zone, episode


def given_zones(fl, zone_names):
    """Zones fixed by the data (IEC 104: the entity that recorded the flow); episodes as in assign_zones."""
    zmap = {z: i for i, z in enumerate(zone_names)}
    zone = fl["zone_name"].map(zmap).values.astype(np.int64)
    episode = np.full(len(fl), -1, dtype=np.int64)
    att = np.where(fl["family"].values != "benign")[0]
    if len(att):
        sub = fl.iloc[att][["day", "label", "ts"]].copy()
        sub["i"] = att
        sub = sub.sort_values(["day", "label", "ts"])
        new = (sub["day"] != sub["day"].shift()) | (sub["label"] != sub["label"].shift()) | \
              (sub["ts"] - sub["ts"].shift() > GAP_S)
        episode[sub["i"].values] = (new.cumsum() - 1).values
    return zone, episode


def _mode(s):
    v = s.value_counts()
    return v.index[0] if len(v) else ""


def window_counts(fl, zone, W, gammas):
    """Per zone-window flagged counts for each gamma (used for calibration)."""
    d = pd.DataFrame({"zone": zone, "win": fl["ts"].values // W,
                      "att": (fl["family"].values != "benign").astype(np.int32)})
    att_pred = fl["pred"].values != 0
    for g in gammas:
        d[f"f{g}"] = (att_pred & (fl["conf"].values >= g)).astype(np.int32)
    agg = d.groupby(["zone", "win"]).sum()
    agg["n_flows"] = d.groupby(["zone", "win"]).size()
    return agg.reset_index()


def calibrate(wc, gammas, ms, target_fpr):
    ben = wc["att"] == 0
    att = wc["att"] >= M_TRUE
    best = None
    rows = []
    for g in gammas:
        for m in ms:
            a = wc[f"f{g}"] >= m
            fpr = float(a[ben].mean()) if ben.any() else 0.0
            rec = float(a[att].mean()) if att.any() else 0.0
            rows.append({"gamma": g, "m": m, "fpr": fpr, "recall": rec})
            if fpr <= target_fpr and (best is None or rec > best["recall"] or
                                      (rec == best["recall"] and fpr < best["fpr"])):
                best = {"gamma": g, "m": m, "fpr": fpr, "recall": rec}
    if best is None:  # nothing meets the target: take the lowest-FPR setting
        best = min(rows, key=lambda r: (r["fpr"], -r["recall"]))
    return best, rows


def summarise_windows(fl, zone, episode, W, gamma, m):
    """One row per zone-window with ground truth, alert decision and evidence statistics."""
    pred_fam = np.array(FAMILIES)[fl["pred"].values]
    flagged = (fl["pred"].values != 0) & (fl["conf"].values >= gamma)
    d = fl[["ts", "family", "pkts_s", "byts_s", "dur_us", "fwd", "bwd", "fwdlen", "bwdlen",
            "syn", "rst", "dport", "proto", "conf"]].copy()
    d["zone"] = zone
    d["win"] = fl["ts"].values // W
    d["pred_fam"] = pred_fam
    d["flag"] = flagged
    d["ep"] = episode
    d["pkts"] = d["fwd"] + d["bwd"]
    d["bytes"] = d["fwdlen"] + d["bwdlen"]
    d["is_att"] = d["family"] != "benign"
    d["syn_b"] = (d["syn"] > 0).astype("float32")
    d["rst_b"] = (d["rst"] > 0).astype("float32")
    d["tcp_b"] = (d["proto"] == 6).astype("float32")
    d["udp_b"] = (d["proto"] == 17).astype("float32")
    key = ["zone", "win"]

    allg = d.groupby(key)
    base = pd.DataFrame({
        "n_flows": allg.size(),
        "router_pkts": allg["pkts"].sum(),
        "router_bytes": allg["bytes"].sum(),
        "n_attack_true": allg["is_att"].sum(),
        "ts0": allg["ts"].min(),
    })
    att = d[d["is_att"]]
    if len(att):
        base["true_family"] = att.groupby(key)["family"].agg(_mode)
        base["episodes"] = att.groupby(key)["ep"].agg(lambda s: ",".join(map(str, sorted(set(s)))))
    else:
        base["true_family"] = ""
        base["episodes"] = ""
    base["true_family"] = base["true_family"].fillna("")
    base["episodes"] = base["episodes"].fillna("")

    fd = d[d["flag"]]
    fg = fd.groupby(key)
    fs = pd.DataFrame({
        "n_flag": fg.size(),
        "mean_conf": fg["conf"].mean(),
        "med_pkts_s": fg["pkts_s"].median(),
        "med_byts_s": fg["byts_s"].median(),
        "med_dur_ms": fg["dur_us"].median() / 1000.0,
        "med_fwd": fg["fwd"].median(),
        "sum_fwd": fg["fwd"].sum(),
        "sum_bwd": fg["bwd"].sum(),
        "syn_share": fg["syn_b"].mean(),
        "rst_share": fg["rst_b"].mean(),
        "tcp_share": fg["tcp_b"].mean(),
        "udp_share": fg["udp_b"].mean(),
        "n_dports": fg["dport"].nunique(),
        "pred_family": fg["pred_fam"].agg(_mode),
    })
    if len(fd):
        votes = fd.groupby(key + ["pred_fam"]).size().rename("n").reset_index()
        fs["votes"] = votes.groupby(key).apply(
            lambda g: json.dumps(dict(zip(g["pred_fam"], g["n"].astype(int)))), include_groups=False)
        tp = fd.groupby(key + ["dport"]).size().rename("n").reset_index()
        tp = tp.sort_values(key + ["n"], ascending=[True, True, False]).groupby(key).head(3)
        fs["top_dports"] = tp.groupby(key).apply(
            lambda g: json.dumps([[int(p), int(n)] for p, n in zip(g["dport"], g["n"])]), include_groups=False)
    else:
        fs["votes"] = pd.Series(dtype=object)
        fs["top_dports"] = pd.Series(dtype=object)
    w = base.join(fs, how="left").reset_index()
    w["n_flag"] = w["n_flag"].fillna(0).astype(int)
    for c in ["mean_conf", "med_pkts_s", "med_byts_s", "med_dur_ms", "med_fwd", "sum_fwd", "sum_bwd",
              "syn_share", "rst_share", "tcp_share", "udp_share", "n_dports"]:
        w[c] = w[c].fillna(0.0)
    w["pred_family"] = w["pred_family"].fillna("benign")
    w["votes"] = w["votes"].fillna("{}")
    w["top_dports"] = w["top_dports"].fillna("[]")
    w["alert"] = w["n_flag"] >= m
    w["truth"] = np.where(w["n_attack_true"] >= M_TRUE, w["true_family"],
                          np.where(w["n_attack_true"] > 0, "trace", "benign"))
    w["qkey"] = w["pred_family"].map(quorum_key)
    att_scored = ~w["truth"].isin(["benign", "trace"])
    w["att_zones_in_win"] = w.groupby("win")["truth"].transform(lambda s: int((~s.isin(["benign", "trace"])).sum()))
    w["multi_zone"] = att_scored & (w["att_zones_in_win"] >= 2)

    # rolling per-zone baseline (previous 30 windows only, so no look-ahead)
    w = w.sort_values(["zone", "win"]).reset_index(drop=True)
    for c in ["n_flows", "router_pkts"]:
        g = w.groupby("zone")[c]
        med = g.transform(lambda s: s.shift(1).rolling(30, min_periods=5).median())
        mad = g.transform(lambda s: (s.shift(1) - s.shift(1).rolling(30, min_periods=5).median()).abs()
                          .rolling(30, min_periods=5).median())
        w[f"base_{c}"] = med.fillna(w[c])
        w[f"z_{c}"] = ((w[c] - w[f"base_{c}"]) / (1.4826 * mad.fillna(0) + 1.0)).fillna(0.0)
    return w


def add_quorum(w, k):
    """Quorum count: zones alerting in the same window with the same quorum group."""
    a = w[w["alert"]]
    cnt = a.groupby(["win", "qkey"]).size().rename("q_n").reset_index()
    out = w.merge(cnt, on=["win", "qkey"], how="left")
    out["q_n"] = out["q_n"].fillna(0).astype(int)
    out["quorum_ok"] = out["alert"] & (out["q_n"] >= k)
    nz = a.groupby("win").size().rename("alerts_in_win").reset_index()
    out = out.merge(nz, on="win", how="left")
    out["alerts_in_win"] = out["alerts_in_win"].fillna(0).astype(int)
    return out
