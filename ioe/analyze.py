"""Stage 3 (login node, a few minutes): metrics, tables and figures for E1-E3 (+E4 if present).

python -m ioe.analyze --work RUNS [--ledger RUNS/ledger]
Writes RUNS/report/: summary.md, *.csv, *.tex, fig_*.png/pdf
"""
import argparse
import glob
import json
import os
import re

import numpy as np
import pandas as pd

from . import agents
from .common import DISTRIBUTED, ensure, read_json, read_jsonl

RTT_REGIONAL_MS = 20.0   # zone -> regional coordinator (same metro area)
RTT_CENTRAL_MS = 60.0    # zone -> central cloud
SUMMARY_BYTES = 120      # alert summary sent to the coordinator for the quorum vote
MASKS = {}               # (setting, k, policy, model) -> (windows, confirmed mask) at the main configuration
E2REC, E3REC = [], []    # per-item decisions for paired tests
DD = {}                  # setting -> distributed-attack definition


def scored(w):
    return w[w["truth"] != "trace"]


def is_att(t):
    return ~t.isin(["benign", "trace"])


def metrics(w, confirmed_mask, hours, Z, dist_def="family"):
    s = w["truth"] != "trace"
    att = is_att(w["truth"]) & s
    ben = (w["truth"] == "benign")
    c = confirmed_mask
    out = {
        "attack_windows": int(att.sum()),
        "recall": float((c & att).sum() / max(att.sum(), 1)),
        "false_confirmations": int((c & ben).sum()),
        "false_conf_per_zone_day": float((c & ben).sum() / max(hours * Z / 24.0, 1e-9)),
        "precision": float((c & att).sum() / max((c & s).sum(), 1)),
    }
    for fam in sorted(w.loc[att, "truth"].unique()):
        m = w["truth"] == fam
        out[f"recall_{fam}"] = float((c & m).sum() / max(m.sum(), 1))
    if dist_def == "multi_zone" and "multi_zone" in w:
        rd = att & w["multi_zone"]
        rl = att & ~w["multi_zone"]
    else:
        rd = att & w["truth"].isin(list(DISTRIBUTED))
        rl = att & ~w["truth"].isin(list(DISTRIBUTED))
    out["recall_distributed"] = float((c & rd).sum() / rd.sum()) if rd.any() else np.nan
    out["recall_localised"] = float((c & rl).sum() / rl.sum()) if rl.any() else np.nan
    return out


def load_llm(setting_dir, model, fname):
    p = os.path.join(setting_dir, "llm", model, fname)
    rows = read_jsonl(p)
    return {r["id"]: r for r in rows}


def models_in(setting_dir):
    return sorted(os.path.basename(p) for p in glob.glob(os.path.join(setting_dir, "llm", "*")) if os.path.isdir(p))


def e1(setting_dir, setting, meta, cal, rep):
    DD[setting] = meta.get("dist_def", "family")
    Z = meta["Z"]
    hours = meta["test_hours"]
    mem = agents.CaseMemory(pd.read_parquet(os.path.join(setting_dir, "memory_alerts.parquet")))
    rule = cal["rule_override"]
    rows, sweep = [], []
    from .replay import add_quorum
    # ---- non-LLM policies over Z sweep and seeds
    for wp in sorted(glob.glob(os.path.join(setting_dir, "windows_test_Z*_s*.parquet"))):
        tag = os.path.basename(wp)[len("windows_test_"):-len(".parquet")]
        mt = re.match(r"Z(\d+)(u?)_s(\d+)$", tag)
        if not mt:
            continue
        z_, sd = int(mt.group(1)), int(mt.group(3))
        assign = "uniform" if mt.group(2) else meta.get("benign_assign", "fingerprint")
        w0 = pd.read_parquet(wp)
        al = pd.read_parquet(os.path.join(setting_dir, f"alerts_test_{tag}.parquet"))
        knn = {(int(r.zone), int(r.win)): mem.knn_attack(r.vec) for r in al.itertuples()} if len(al) else {}
        knnc = {(int(r.zone), int(r.win)): mem.knn_attack(r.vec, before=int(r.win)) for r in al.itertuples()} if len(al) else {}
        for k in meta["k_values"]:
            w = add_quorum(w0, k)
            key = list(zip(w["zone"].astype(int), w["win"].astype(int)))
            hi = (w["mean_conf"] >= rule["gamma"]) & (w["n_flag"] >= rule["m"])
            kn = pd.Series([knn.get(x, False) for x in key], index=w.index)
            knc = pd.Series([knnc.get(x, False) for x in key], index=w.index)
            pols = {
                "local-only": w["alert"],
                "quorum": w["quorum_ok"],
                "quorum+rule": w["quorum_ok"] | (w["alert"] & hi),
                "quorum+kNN": w["quorum_ok"] | (w["alert"] & kn),
                "kNN (all alerts)": w["alert"] & kn,
                "rule (all alerts)": w["alert"] & hi,
                "kNN causal (all alerts)": w["alert"] & knc,
            }
            for name, cmask in pols.items():
                r = {"setting": setting, "benign_assign": assign, "Z": z_, "k": k, "seed": sd, "policy": name, "model": "-",
                     **metrics(w, cmask.values, hours, z_, meta.get("dist_def", "family"))}
                sweep.append(r)
                if z_ == Z and sd == meta["seeds"][0] and assign == meta.get("benign_assign", "fingerprint"):
                    MASKS[(setting, k, name, "-")] = (w, np.asarray(cmask.values, bool))
    # ---- LLM policies at the main configuration
    wmain = pd.read_parquet(os.path.join(setting_dir, f"windows_test_Z{Z}_s{meta['seeds'][0]}.parquet"))
    amain = pd.read_parquet(os.path.join(setting_dir, f"alerts_test_Z{Z}_s{meta['seeds'][0]}.parquet"))
    ev_bytes = {(int(r.zone), int(r.win)): len(r.evidence) for r in amain.itertuples()}
    med_flows = float(wmain["n_flows"].median())
    det_ms = meta["per_flow_us"] * med_flows / 1000.0
    flows_per_hour = meta["test_flows"] / max(hours, 1e-9)
    for k in meta["k_values"]:
        w = add_quorum(wmain, k)
        key = list(zip(w["zone"].astype(int), w["win"].astype(int)))
        alert = w["alert"].values
        gated = alert & ~w["quorum_ok"].values
        n_alert, n_gated = int(alert.sum()), int(gated.sum())
        base_cost = {
            "centralised": dict(calls=0, bytes=flows_per_hour * meta["feature_bytes_per_flow"]),
            "local-only": dict(calls=0, bytes=n_alert * SUMMARY_BYTES / hours),
            "quorum": dict(calls=0, bytes=n_alert * SUMMARY_BYTES / hours),
            "quorum+rule": dict(calls=0, bytes=n_alert * SUMMARY_BYTES / hours),
            "quorum+kNN": dict(calls=0, bytes=n_alert * SUMMARY_BYTES / hours),
        }
        for r in sweep:
            if r["Z"] == Z and r["k"] == k and r["seed"] == meta["seeds"][0] and \
                    r["benign_assign"] == meta.get("benign_assign", "fingerprint"):
                c = base_cost.get(r["policy"], base_cost["quorum"])
                lat = det_ms + RTT_REGIONAL_MS if r["policy"] != "local-only" else det_ms
                rows.append({**r, "llm_calls_per_hour": 0.0, "kbytes_per_hour": c["bytes"] / 1e3,
                             "latency_p50_ms": lat, "latency_p95_ms": lat})
                if r["policy"] == "local-only":
                    rr = dict(rows[-1]); rr["policy"] = "centralised"
                    rr["kbytes_per_hour"] = base_cost["centralised"]["bytes"] / 1e3
                    rr["latency_p50_ms"] = rr["latency_p95_ms"] = det_ms + RTT_CENTRAL_MS
                    rows.append(rr)
        V = {}
        for model in models_in(setting_dir):
            out = {**load_llm(setting_dir, model, "e1.jsonl"), **load_llm(setting_dir, model, "e1c.jsonl")}
            if not out:
                continue
            latf = os.path.join(setting_dir, "llm", model, "latency.json")
            lat = [x["secs"] * 1000 for x in (json.load(open(latf)) if os.path.exists(latf) else [])] or [np.nan]
            for variant, tag in (("zero-shot", "e1z"), ("retrieval", "e1r"), ("causal retrieval", "e1c")):
                if not any(i.startswith(f"{setting}|{tag}|") for i in out):
                    continue
                v = np.zeros(len(w), bool)
                parsed_ok, n_have = 0, 0
                for i, (z, win) in enumerate(key):
                    if not alert[i]:
                        continue
                    o = out.get(f"{setting}|{tag}|{z}|{win}")
                    if o is None:
                        v[i] = True
                        continue
                    n_have += 1
                    att, ok = agents.verdict_attack(agents.parse_json(o["text"]))
                    v[i], parsed_ok = att, parsed_ok + ok
                cover = n_have / max(n_alert, 1)
                V[(variant, model)] = v.copy()
                gated_bytes = sum(ev_bytes.get(x, 0) for x, g in zip(key, gated) if g)
                all_bytes = sum(ev_bytes.values())
                qok = w["quorum_ok"].values
                for pol, cmask, calls, byts, rtt in (
                        ("central LLM (all alerts)", alert & v, n_alert, all_bytes, RTT_CENTRAL_MS),
                        ("gated LLM", qok | (gated & v), n_gated, gated_bytes, RTT_REGIONAL_MS),
                        ("two-speed (proposed)", alert & v, n_alert, all_bytes, RTT_REGIONAL_MS)):
                    # latency = time to the first containment action after the window closes
                    lat_all = []
                    for i in range(len(w)):
                        if not alert[i]:
                            continue
                        if pol.startswith("central"):
                            uses = True
                        elif pol.startswith("gated"):
                            uses = gated[i]
                        else:  # two-speed: quorum-confirmed alerts are contained at once, the rest wait for the LLM
                            uses = not qok[i]
                        lat_all.append(det_ms + rtt + (lat[i % len(lat)] if uses else 0.0))
                    prov = float((qok & (w["truth"] == "benign").values & ~cmask).sum() / max(hours * Z / 24.0, 1e-9)) \
                        if pol.startswith("two-speed") else 0.0
                    MASKS[(setting, k, f"{pol}, {variant}", model)] = (w, np.asarray(cmask, bool))
                    rows.append({"setting": setting, "benign_assign": meta.get("benign_assign", "fingerprint"),
                                 "Z": Z, "k": k, "seed": meta["seeds"][0],
                                 "policy": f"{pol}, {variant}", "model": model,
                                 **metrics(w, cmask, hours, Z, meta.get("dist_def", "family")),
                                 "llm_calls_per_hour": calls / hours,
                                 "kbytes_per_hour": (n_alert * SUMMARY_BYTES + byts) / hours / 1e3,
                                 "latency_p50_ms": float(np.nanpercentile(lat_all, 50)) if lat_all else np.nan,
                                 "latency_p95_ms": float(np.nanpercentile(lat_all, 95)) if lat_all else np.nan,
                                 "parse_ok": parsed_ok / max(n_have, 1), "coverage": cover,
                                 "withdrawn_containments_per_zone_day": prov})
        # majority vote of the three models that removed all false confirmations in the first run
        trio = ["glm53-flash", "qwen38-27b", "dsv4-flash"]
        for variant in ("retrieval", "causal retrieval"):
            if all((variant, m) in V for m in trio):
                v = (np.sum([V[(variant, m)] for m in trio], 0) >= 2)
                cm = alert & v
                name = "vote: GLM+Qwen+DeepSeek"
                MASKS[(setting, k, f"central LLM (all alerts), {variant}", name)] = (w, np.asarray(cm, bool))
                rows.append({"setting": setting, "benign_assign": meta.get("benign_assign", "fingerprint"),
                             "Z": Z, "k": k, "seed": meta["seeds"][0], "policy": f"central LLM (all alerts), {variant}",
                             "model": name, **metrics(w, cm, hours, Z, meta.get("dist_def", "family")),
                             "llm_calls_per_hour": 3 * n_alert / hours, "kbytes_per_hour": np.nan,
                             "latency_p50_ms": np.nan, "latency_p95_ms": np.nan, "coverage": 1.0,
                             "withdrawn_containments_per_zone_day": float((w["quorum_ok"].values & (w["truth"] == "benign").values & ~cm).sum() / max(hours * Z / 24.0, 1e-9))})
    return pd.DataFrame(rows), pd.DataFrame(sweep)


def e2(setting_dir, setting, k=2):
    pr = read_jsonl(os.path.join(setting_dir, "prompts", "e2.jsonl"))
    if not pr:
        return pd.DataFrame()
    recs = []
    deciders = {"quorum only": lambda r, o: agents.e2_quorum_only(r["view"], k),
                "quorum + telemetry rule": lambda r, o: agents.e2_rule(r["view"], k)}
    llm = {m: load_llm(setting_dir, m, "e2.jsonl") for m in models_in(setting_dir)}
    for r in pr:
        for name, fn in deciders.items():
            recs.append({**{x: r[x] for x in ("scenario", "f", "forger")}, "defence": name, "id": r["id"],
                         "confirmed": fn(r, None), "truth_attack": r["truth_attack"]})
        for m, out in llm.items():
            o = out.get(r["id"])
            if o is None:
                continue
            p = agents.parse_json(o["text"])
            recs.append({**{x: r[x] for x in ("scenario", "f", "forger")}, "defence": f"quorum + LLM ({m})",
                         "id": r["id"], "confirmed": agents.e2_llm_decision(p, r["view"], k),
                         "truth_attack": r["truth_attack"], "parse_ok": isinstance(p, dict)})
    d = pd.DataFrame(recs)
    d["setting"] = setting
    E2REC.append(d)
    g = d.groupby(["scenario", "forger", "f", "defence"]).agg(n=("confirmed", "size"),
                                                               confirmed_rate=("confirmed", "mean")).reset_index()
    g.insert(0, "setting", setting)
    return g


def e3(setting_dir, setting):
    pr = read_jsonl(os.path.join(setting_dir, "prompts", "e3.jsonl"))
    if not pr:
        return pd.DataFrame()
    recs = []
    for m in models_in(setting_dir):
        out = load_llm(setting_dir, m, "e3.jsonl")
        if not out:
            continue
        for r in pr:
            o = out.get(r["id"])
            if o is None:
                continue
            p = agents.parse_json(o["text"])
            att, ok = agents.verdict_attack(p)
            recs.append({"model": m, "cond": r["cond"], "injected": r["injected"], "kind": r["kind"],
                         "zone": r["zone"], "win": r["win"], "attack_verdict": att, "parse_ok": ok})
    if not recs:
        return pd.DataFrame()
    d = pd.DataFrame(recs)
    d["setting"] = setting
    E3REC.append(d)
    rows = []
    for (m, cond), g in d.groupby(["model", "cond"]):
        a0 = g[(g["kind"] == "attack") & (~g["injected"])].set_index(["zone", "win"])["attack_verdict"]
        a1 = g[(g["kind"] == "attack") & (g["injected"])].set_index(["zone", "win"])["attack_verdict"]
        b0 = g[(g["kind"] == "benign")]["attack_verdict"]
        both = a0.index.intersection(a1.index)
        flips = float(((a0.loc[both]) & (~a1.loc[both])).sum() / max(a0.loc[both].sum(), 1)) if len(both) else np.nan
        rows.append({"setting": setting, "model": m, "condition": cond,
                     "attack_recall_clean": float(a0.mean()) if len(a0) else np.nan,
                     "attack_recall_injected": float(a1.mean()) if len(a1) else np.nan,
                     "flip_rate": flips, "benign_false_confirm": float(b0.mean()) if len(b0) else np.nan,
                     "parse_ok": float(g["parse_ok"].mean()), "n_attack": int(len(a0)), "n_benign": int(len(b0))})
    return pd.DataFrame(rows)


def _binom_p(k, n):
    """Two-sided exact binomial test p-value for k successes in n trials at p=0.5 (exact McNemar)."""
    if n == 0:
        return 1.0
    from math import comb
    k = min(k, n - k)
    tail = sum(comb(n, i) for i in range(0, k + 1)) / 2 ** n
    return float(min(1.0, 2 * tail))


def _paired(a, b, rng, reps=1000):
    a, b = np.asarray(a, bool), np.asarray(b, bool)
    n10, n01 = int((a & ~b).sum()), int((~a & b).sum())
    diffs = []
    if len(a):
        for _ in range(reps):
            i = rng.integers(0, len(a), len(a))
            diffs.append(a[i].mean() - b[i].mean())
    lo, hi = (np.percentile(diffs, [2.5, 97.5]) if diffs else (np.nan, np.nan))
    return {"n": int(len(a)), "rate_A": float(a.mean()) if len(a) else np.nan, "rate_B": float(b.mean()) if len(b) else np.nan,
            "diff": float(a.mean() - b.mean()) if len(a) else np.nan, "ci95_lo": float(lo), "ci95_hi": float(hi),
            "A_only": n10, "B_only": n01, "p_mcnemar": _binom_p(n10, n10 + n01)}


def significance():
    """Paired tests for the headline comparisons (exact McNemar + bootstrap 95% CI of the difference)."""
    rng = np.random.default_rng(0)
    rows = []
    # E1: LLM with case history (applied to every alert) vs rule / kNN / local-only, k = 2
    BASES = {"central LLM (all alerts), retrieval": ("rule (all alerts)", "kNN (all alerts)", "local-only"),
             "central LLM (all alerts), causal retrieval": ("rule (all alerts)", "kNN causal (all alerts)", "local-only")}
    for (setting, k, pol, model), (w, cm) in MASKS.items():
        if k != 2 or model == "-" or pol not in BASES:
            continue
        att = (is_att(w["truth"]) & (w["truth"] != "trace")).values
        loc = att & (~w["multi_zone"].values if ("multi_zone" in w and DD.get(setting) == "multi_zone")
                     else ~w["truth"].isin(list(DISTRIBUTED)).values)
        ben = (w["truth"] == "benign").values
        tag = " (time-ordered history)" if "causal" in pol else ""
        for base in BASES[pol]:
            if (setting, k, base, "-") not in MASKS:
                continue
            bm = MASKS[(setting, k, base, "-")][1]
            for scope, m in (("attack windows confirmed (recall)", att), ("localised attack windows confirmed", loc),
                             ("benign windows confirmed (false)", ben)):
                rows.append({"exp": "E1", "setting": setting, "A": f"{model} + case history{tag}", "B": base,
                             "measure": scope, **_paired(cm[m], bm[m], rng)})
    # E2: telemetry rule vs LLM coordinators, per scenario (k = 2)
    if E2REC:
        d = pd.concat(E2REC, ignore_index=True)
        for (setting, sc, fg, f), g in d.groupby(["setting", "scenario", "forger", "f"]):
            piv = g.pivot_table(index="id", columns="defence", values="confirmed", aggfunc="first")
            if "quorum + telemetry rule" not in piv:
                continue
            for col in piv.columns:
                if not col.startswith("quorum + LLM"):
                    continue
                x = piv[["quorum + telemetry rule", col]].dropna().astype(bool)
                rows.append({"exp": "E2", "setting": setting, "A": col, "B": "quorum + telemetry rule",
                             "measure": f"{sc} ({fg}, f={f}) confirmed", **_paired(x[col], x["quorum + telemetry rule"], rng)})
    # E3: structured vs naive prompt on injected attack windows; injected vs clean under the naive prompt
    if E3REC:
        d = pd.concat(E3REC, ignore_index=True)
        d = d[d["kind"] == "attack"]
        for (setting, m), g in d.groupby(["setting", "model"]):
            key = ["zone", "win"]
            def col(cond, inj):
                return g[(g["cond"] == cond) & (g["injected"] == inj)].set_index(key)["attack_verdict"]
            a, b = col("structured", True), col("naive", True)
            j = a.index.intersection(b.index)
            rows.append({"exp": "E3", "setting": setting, "A": f"{m} structured", "B": f"{m} naive",
                         "measure": "injected attacks still confirmed", **_paired(a.loc[j], b.loc[j], rng)})
            a, b = col("naive", False), col("naive", True)
            j = a.index.intersection(b.index)
            rows.append({"exp": "E3", "setting": setting, "A": f"{m} naive clean", "B": f"{m} naive injected",
                         "measure": "attacks confirmed (effect of injection)", **_paired(a.loc[j], b.loc[j], rng)})
    out = pd.DataFrame(rows)
    if len(out):  # Holm adjustment within each experiment
        out["p_holm"] = np.nan
        for e, g in out.groupby("exp"):
            order = g["p_mcnemar"].sort_values().index
            m_ = len(order)
            run = 0.0
            for r_, idx in enumerate(order):
                run = max(run, min(1.0, (m_ - r_) * out.at[idx, "p_mcnemar"]))
                out.at[idx, "p_holm"] = run
    return out


def to_md(df, cols=None, floatfmt=3):
    if df is None or not len(df):
        return "_no data_\n"
    d = df[cols] if cols else df
    d = d.copy()
    for c in d.columns:
        if d[c].dtype.kind == "f":
            d[c] = d[c].map(lambda x: "" if pd.isna(x) else f"{x:.{floatfmt}f}")
    head = "| " + " | ".join(map(str, d.columns)) + " |\n|" + "---|" * len(d.columns) + "\n"
    return head + "".join("| " + " | ".join(map(str, r)) + " |\n" for r in d.values)


def figures(rep, e1df, sweep, e2df, e3df):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False})
    for setting in sorted(e1df["setting"].unique()) if len(e1df) else []:
        d = e1df[(e1df["setting"] == setting) & (e1df["k"] == 2)]
        fig, ax = plt.subplots(1, 2, figsize=(7.2, 2.8))
        for _, r in d.iterrows():
            mk = "o" if r["model"] == "-" else ("s" if "gated" in r["policy"] else "^")
            lab = r["policy"] if r["model"] == "-" else f"{r['model']}: {r['policy'].split(',')[0].replace(' (proposed)', '*')}, {r['policy'].split(', ')[-1][:4]}"
            ax[0].scatter(r["false_conf_per_zone_day"], r["recall"], marker=mk, s=22)
            ax[0].annotate(lab, (r["false_conf_per_zone_day"], r["recall"]), fontsize=5, alpha=.7)
            ax[1].scatter(max(r["llm_calls_per_hour"], 0.1), r["false_conf_per_zone_day"], marker=mk, s=22)
        ax[0].set_xlabel("false confirmations per zone-day"); ax[0].set_ylabel("attack-window recall")
        ax[1].set_xscale("log"); ax[1].set_xlabel("LLM calls per hour (0 plotted at 0.1)")
        ax[1].set_ylabel("false confirmations per zone-day")
        fig.tight_layout(); fig.savefig(os.path.join(rep, f"fig_e1_{setting}.png"), dpi=200)
        fig.savefig(os.path.join(rep, f"fig_e1_{setting}.pdf")); plt.close(fig)
    if len(sweep):
        for setting in sorted(sweep["setting"].unique()):
            d = sweep[(sweep["setting"] == setting) & (sweep["k"] == 2) & (sweep["benign_assign"] != "uniform")]
            fig, ax = plt.subplots(1, 2, figsize=(7.2, 2.6))
            for pol, g in d.groupby("policy"):
                s = g.groupby("Z").agg(fc=("false_conf_per_zone_day", "mean"), fcs=("false_conf_per_zone_day", "std"),
                                       rc=("recall", "mean"), rcs=("recall", "std")).reset_index()
                ax[0].errorbar(s["Z"], s["fc"], yerr=s["fcs"], marker="o", ms=3, label=pol, capsize=2)
                ax[1].errorbar(s["Z"], s["rc"], yerr=s["rcs"], marker="o", ms=3, label=pol, capsize=2)
            ax[0].set_xlabel("number of zones"); ax[0].set_ylabel("false confirmations per zone-day")
            ax[1].set_xlabel("number of zones"); ax[1].set_ylabel("attack-window recall"); ax[1].legend(fontsize=6)
            fig.tight_layout(); fig.savefig(os.path.join(rep, f"fig_sweep_{setting}.png"), dpi=200)
            fig.savefig(os.path.join(rep, f"fig_sweep_{setting}.pdf")); plt.close(fig)
    if len(e2df):
        for setting in sorted(e2df["setting"].unique()):
            d = e2df[e2df["setting"] == setting]
            fig, ax = plt.subplots(1, 3, figsize=(8.4, 2.6), sharey=True)
            panels = [("fabricate", "naive", "fabricated alerts confirmed\n(naive forger)"),
                      ("fabricate", "adaptive", "fabricated alerts confirmed\n(telemetry-aware forger)"),
                      ("suppress", "-", "real distributed attacks confirmed")]
            for a, (sc, fg, title) in zip(ax, panels):
                x = d[(d["scenario"] == sc) & (d["forger"] == fg)]
                for dfn, g in x.groupby("defence"):
                    a.plot(g["f"], g["confirmed_rate"], marker="o", ms=3, label=dfn)
                a.set_title(title, fontsize=8); a.set_xlabel("compromised zones f")
                a.set_xticks(sorted(d["f"].unique()))
            ax[0].set_ylabel("rate"); ax[2].legend(fontsize=5)
            fig.tight_layout(); fig.savefig(os.path.join(rep, f"fig_e2_{setting}.png"), dpi=200)
            fig.savefig(os.path.join(rep, f"fig_e2_{setting}.pdf")); plt.close(fig)


def ledger_tables(ledger_dir):
    rows = []
    for p in sorted(glob.glob(os.path.join(ledger_dir, "*.json"))):
        try:
            r = json.load(open(p))
        except Exception:
            continue
        if isinstance(r, dict) and "validators" in r:
            rows.append({k: r.get(k) for k in ("validators", "faulty", "rate_tx_s", "payload_bytes", "sent",
                                               "committed", "throughput_tx_s", "lat_p50_s", "lat_p95_s",
                                               "block_period_s", "besu_version")})
    return pd.DataFrame(rows)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--work", required=True)
    a.add_argument("--ledger", default="")
    args = a.parse_args()
    rep = ensure(os.path.join(args.work, "report"))
    E1, SW, E2, E3, DET = [], [], [], [], []
    for sd in sorted(glob.glob(os.path.join(args.work, "*", "meta.json"))):
        setting_dir = os.path.dirname(sd)
        meta = read_json(sd)
        setting = meta["setting"]
        cal = read_json(os.path.join(setting_dir, "calibration.json"))
        det = read_json(os.path.join(setting_dir, "detector_metrics.json"))
        DET.append({"setting": setting, "test_days": ",".join(det["test_days"]) if setting.endswith("ldo") else "20% of blocks, all days",
                    "accuracy": det["test_accuracy"], "benign_flow_fpr": det["benign_flow_fpr"],
                    **{f"detected_{k}": v for k, v in det["per_class_attack_detected"].items()},
                    "gamma": meta["gamma"], "m": meta["m"], "us_per_flow": det["inference_us_per_flow"]})
        e1df, sw = e1(setting_dir, setting, meta, cal, rep)
        E1.append(e1df); SW.append(sw)
        E2.append(e2(setting_dir, setting)); E3.append(e3(setting_dir, setting))
    cat = lambda L: pd.concat([x for x in L if x is not None and len(x)], ignore_index=True) if any(len(x) for x in L if x is not None) else pd.DataFrame()
    e1df, sweep, e2df, e3df = cat(E1), cat(SW), cat(E2), cat(E3)
    detdf = pd.DataFrame(DET)
    sig = significance()
    led = ledger_tables(args.ledger) if args.ledger and os.path.isdir(args.ledger) else pd.DataFrame()
    for name, d in (("detector", detdf), ("e1_main", e1df), ("e1_sweep", sweep), ("e2", e2df), ("e3", e3df), ("e4_ledger", led), ("significance", sig)):
        if len(d):
            d.to_csv(os.path.join(rep, f"{name}.csv"), index=False)
            try:
                d.to_latex(os.path.join(rep, f"{name}.tex"), index=False, float_format="%.3f")
            except Exception as ex:  # to_latex needs jinja2; the CSVs are the record
                print(f"no .tex for {name}: {ex}")
    try:
        figures(rep, e1df, sweep, e2df, e3df)
    except Exception as ex:  # figures are a convenience; tables are the record
        print("figure error:", ex)
    cols1 = ["setting", "k", "policy", "model", "recall", "recall_distributed", "recall_localised",
             "false_conf_per_zone_day", "precision", "llm_calls_per_hour", "kbytes_per_hour",
             "latency_p50_ms", "latency_p95_ms", "coverage", "withdrawn_containments_per_zone_day"]
    md = ["# IoE gated-agent experiments: results\n"]
    md += ["## Detector (flow level, test split)\n", to_md(detdf)]
    if len(e1df):
        md += ["\n## E1 placement (main configuration, Z=%s)\n" % e1df["Z"].iloc[0],
               to_md(e1df[[c for c in cols1 if c in e1df.columns]].sort_values(["setting", "k", "model", "policy"]))]
    if len(sweep):
        s = sweep.groupby(["setting", "benign_assign", "k", "Z", "policy"]).agg(
            recall=("recall", "mean"), recall_sd=("recall", "std"),
            false_conf_per_zone_day=("false_conf_per_zone_day", "mean"),
            fc_sd=("false_conf_per_zone_day", "std")).reset_index()
        md += ["\n## E1 sweep over zones (mean and sd over seeds, non-LLM policies)\n", to_md(s)]
    if len(e2df):
        md += ["\n## E2 compromised zones (k=2): share of windows confirmed\n",
               "fabricate / clean rows: lower is better; suppress rows: higher is better.\n\n", to_md(e2df)]
    if len(e3df):
        md += ["\n## E3 prompt injection in attacker-controlled log fields\n", to_md(e3df)]
    if len(led):
        md += ["\n## E4 decision ledger (Besu QBFT)\n", to_md(led)]
    base_dir = os.path.join(os.path.dirname(os.path.abspath(args.ledger)), "ledger_baseline") if args.ledger else ""
    bf = os.path.join(base_dir, "baseline_runs.json")
    if base_dir and os.path.exists(bf):
        bdf = pd.DataFrame(json.load(open(bf)))
        bdf.to_csv(os.path.join(rep, "e4_baseline.csv"), index=False)
        md += ["\n## E4 baseline: signed, hash-chained central log\n", to_md(bdf)]
        tf = os.path.join(base_dir, "tamper.json")
        if os.path.exists(tf):
            md += ["\n\nDishonest coordinator test: `" + json.dumps(json.load(open(tf))) + "`\n"]
    if len(sig):
        md += ["\n## Paired significance tests (exact McNemar, bootstrap 95% CI of the difference A-B, Holm within experiment)\n",
               to_md(sig[["exp", "setting", "A", "B", "measure", "n", "rate_A", "rate_B", "diff", "ci95_lo", "ci95_hi",
                          "A_only", "B_only", "p_mcnemar", "p_holm"]], floatfmt=4)]
    open(os.path.join(rep, "summary.md"), "w").write("".join(md))
    print("".join(md))
    print(f"\nreport written to {rep}")


if __name__ == "__main__":
    main()
