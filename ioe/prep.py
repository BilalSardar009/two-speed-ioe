"""Stage 1 (one GPU job): data -> detector -> zone replay -> alerts -> LLM prompt files.

python -m ioe.prep --raw DATA/raw --work RUNS [--settings ldo,random]
"""
import argparse
import json
import os
import time

import numpy as np
import pandas as pd

from . import agents, data, detector, replay
from .common import FAMILIES, FAM2ID, Timer, dumps, ensure, seed_all, write_json, write_jsonl


def parse():
    a = argparse.ArgumentParser()
    a.add_argument("--raw", required=True)
    a.add_argument("--work", required=True)
    a.add_argument("--settings", default="")
    a.add_argument("--dataset", default="cic2018", choices=["cic2018", "iec104", "dnp3"])
    a.add_argument("--dnp3-drop", default="Master,Attacker", help="DNP3 entities that are not zones")
    a.add_argument("--iec-traffic", default="iec104_only", choices=["all", "iec104_only"],
                   help="IEC 104: CICFlowMeter on the IEC 104 packets only (default) or on the whole capture")
    a.add_argument("--iec-drop", default="qtester",
                   help="IEC 104 entities not used as zones (the HMI records a copy of every server session)")
    a.add_argument("--stop-after-detector", action="store_true", help="print detector quality and stop")
    a.add_argument("--W", type=int, default=60)
    a.add_argument("--Z", type=int, default=5)
    a.add_argument("--s-dist", type=int, default=3)
    a.add_argument("--sweep-Z", default="3,5,7")
    a.add_argument("--seeds", default="0,1,2")
    a.add_argument("--target-fpr", type=float, default=0.02)
    a.add_argument("--rule-fpr", type=float, default=0.002)
    a.add_argument("--epochs", type=int, default=4)
    a.add_argument("--bs", type=int, default=4096)
    a.add_argument("--cap-benign", type=int, default=1_500_000)
    a.add_argument("--cap-attack", type=int, default=400_000)
    a.add_argument("--max-rows-per-file", type=int, default=0, help="testing only")
    a.add_argument("--e3-n", type=int, default=300)
    a.add_argument("--rag-k", type=int, default=5)
    a.add_argument("--m-true", type=int, default=0,
                   help="attack flows for a window to count as an attack window (0 = 5 for CIC, 1 for IEC 104, "
                        "whose IEC 104 connections are few and long-lived)")
    a.add_argument("--benign-assign", default="fingerprint", choices=["fingerprint", "uniform"])
    a.add_argument("--uniform-check", type=int, default=1, help="also replay with uniform benign spreading (sensitivity)")
    return a.parse_args()


GAMMAS = [0.5, 0.7, 0.9, 0.95, 0.99]
MS = [1, 2, 3, 5, 8, 12, 20, 30]


def run_setting(args, df, feat_cols, setting, zone_names=None):
    out = ensure(os.path.join(args.work, setting))
    seed_all(0)
    W, Z = args.W, (len(zone_names) if zone_names else args.Z)
    fixed = zone_names is not None          # IEC 104: zones are the testbed entities, not emulated
    classes = [f for f in FAMILIES[1:] if (df["family"] == f).any()]

    def zones_for(fl, z_, seed, benign):
        if fixed:
            return replay.given_zones(fl, zone_names)
        return replay.assign_zones(fl, z_, args.s_dist, seed=seed, benign=benign)
    with Timer(f"[{setting}] split + detector"):
        split = data.assign_split(df, setting, seed=0)
        caps = {"benign": args.cap_benign, "default": args.cap_attack}
        tr = data.train_sample(df, split, caps, seed=0)
        X_all = df[feat_cols].values
        y_all = df["family"].map(FAM2ID).values
        sc = detector.Scaler().fit(X_all[tr])
        va = np.where(split == "val")[0]
        va_s = va if len(va) <= 300_000 else np.random.default_rng(0).choice(va, 300_000, replace=False)
        model, hist = detector.train(sc.transform(X_all[tr]), y_all[tr], sc.transform(X_all[va_s]),
                                     y_all[va_s], epochs=args.epochs, bs=args.bs)
        import torch
        torch.save({"state": model.state_dict(), "scaler": sc.state(), "features": feat_cols}, os.path.join(out, "detector.pt"))
    with Timer(f"[{setting}] predict val+test flows"):
        m = np.isin(split, ["val", "test"])
        pred = np.zeros(len(df), dtype=np.int64)
        conf = np.zeros(len(df), dtype=np.float32)
        p, c, secs = detector.predict(model, sc.transform(X_all[m]), bs=max(args.bs * 4, 1024))
        pred[m], conf[m] = p, c
        per_flow_us = secs / max(m.sum(), 1) * 1e6
    # flow-level detector quality on test
    te = split == "test"
    yt, pt = y_all[te], pred[te]
    det = {"setting": setting, "train_flows": int(len(tr)), "test_flows": int(te.sum()),
           "test_accuracy": float((yt == pt).mean()),
           "benign_flow_fpr": float((pt[yt == 0] != 0).mean()) if (yt == 0).any() else None,
           "per_class_recall": {f: float((pt[yt == i] == i).mean()) for i, f in enumerate(FAMILIES) if (yt == i).any()},
           "per_class_attack_detected": {f: float((pt[yt == i] != 0).mean()) for i, f in enumerate(FAMILIES[1:], 1) if (yt == i).any()},
           "inference_us_per_flow": per_flow_us, "history": hist,
           "test_days": sorted(df.loc[te, "day"].unique().tolist())}
    write_json(os.path.join(out, "detector_metrics.json"), det)
    print("DETECTOR", setting, json.dumps({k: det[k] for k in ("test_accuracy", "benign_flow_fpr", "per_class_attack_detected", "per_class_recall")}), flush=True)
    if args.stop_after_detector:
        return

    fl_val = replay.flows_for_replay(df, split, pred, conf, "val")
    fl_test = replay.flows_for_replay(df, split, pred, conf, "test")
    del X_all

    with Timer(f"[{setting}] calibrate on validation replay"):
        zv, ev_ = zones_for(fl_val, Z, 0, args.benign_assign)
        wc = replay.window_counts(fl_val, zv, W, GAMMAS)
        best, grid = replay.calibrate(wc, GAMMAS, MS, args.target_fpr)
        rule, _ = replay.calibrate(wc, GAMMAS, MS, args.rule_fpr)
        cal = {"local": best, "rule_override": rule, "grid": grid, "target_fpr": args.target_fpr}
        write_json(os.path.join(out, "calibration.json"), cal)
        print("calibration", best, "rule", rule, flush=True)
    g, mm = best["gamma"], best["m"]

    with Timer(f"[{setting}] memory of past alerts (validation replay)"):
        wv = replay.summarise_windows(fl_val, zv, ev_, W, g, mm)
        wv.to_parquet(os.path.join(out, f"windows_val_Z{Z}_s0.parquet"), index=False)
        mem_alerts = agents.build_alert_table(wv, W)
        mem_alerts.to_parquet(os.path.join(out, "memory_alerts.parquet"), index=False)
        print(f"  memory: {len(mem_alerts)} alerts, truth {mem_alerts['truth'].value_counts().to_dict() if len(mem_alerts) else {}}", flush=True)

    sweepZ = [Z] if fixed else sorted({int(x) for x in args.sweep_Z.split(",")} | {Z})
    seeds = [0] if fixed else [int(x) for x in args.seeds.split(",")]
    main_w, main_a = None, None
    for z_ in sweepZ:
        for sd in seeds:
            with Timer(f"[{setting}] test replay Z={z_} seed={sd}"):
                zt, et = zones_for(fl_test, z_, 100 + sd, args.benign_assign)
                share = np.bincount(zt, minlength=z_) / max(len(zt), 1)
                print(f"  flow share per zone: {np.round(share, 3).tolist()}", flush=True)
                wt = replay.summarise_windows(fl_test, zt, et, W, g, mm)
                wt.to_parquet(os.path.join(out, f"windows_test_Z{z_}_s{sd}.parquet"), index=False)
                at = agents.build_alert_table(wt, W)
                at.to_parquet(os.path.join(out, f"alerts_test_Z{z_}_s{sd}.parquet"), index=False)
                print(f"  windows {len(wt)}, alerts {len(at)}, truth of alerts "
                      f"{at['truth'].value_counts().to_dict() if len(at) else {}}", flush=True)
                if z_ == Z and sd == seeds[0]:
                    main_w, main_a = wt, at

    if args.uniform_check and args.benign_assign != "uniform" and not fixed:
        for sd in seeds:
            with Timer(f"[{setting}] sensitivity: uniform benign spreading Z={Z} seed={sd}"):
                zt, et = replay.assign_zones(fl_test, Z, args.s_dist, seed=100 + sd, benign="uniform")
                wt = replay.summarise_windows(fl_test, zt, et, W, g, mm)
                wt.to_parquet(os.path.join(out, f"windows_test_Z{Z}u_s{sd}.parquet"), index=False)
                agents.build_alert_table(wt, W).to_parquet(os.path.join(out, f"alerts_test_Z{Z}u_s{sd}.parquet"), index=False)

    mem = agents.CaseMemory(mem_alerts)
    pdir = ensure(os.path.join(out, "prompts"))
    rng = np.random.default_rng(7)

    if main_a is None or not len(main_a):
        print(f"[{setting}] no alerts in the test replay: no prompts written", flush=True)
        main_a = pd.DataFrame(columns=["zone", "win", "truth", "evidence", "vec"])
    with Timer(f"[{setting}] E1 prompts"):
        rows = []
        for _, a in main_a.iterrows():
            base = {"setting": setting, "zone": int(a["zone"]), "win": int(a["win"]), "truth": a["truth"]}
            rows.append({"id": f"{setting}|e1z|{a['zone']}|{a['win']}", "exp": "e1_zero", **base,
                         "messages": agents.e1_messages(a["evidence"], classes=classes)})
            rows.append({"id": f"{setting}|e1r|{a['zone']}|{a['win']}", "exp": "e1_rag", **base,
                         "messages": agents.e1_messages(a["evidence"], mem.cases_for_prompt(a["vec"], args.rag_k), classes=classes)})
        write_jsonl(os.path.join(pdir, "e1.jsonl"), rows)
        print(f"  {len(rows)} E1 prompts", flush=True)


    with Timer(f"[{setting}] E2 prompts"):
        views = agents.e2_views(main_w, mem_alerts, Z, [0, 1, 2], rng, W=W)
        rows = []
        for i, v in enumerate(views):
            rows.append({"id": f"{setting}|e2|{i}", "exp": "e2", "setting": setting,
                         **{k: v[k] for k in v if k != "view"}, "view": v["view"],
                         "messages": agents.e2_messages(v["view"])})
        write_jsonl(os.path.join(pdir, "e2.jsonl"), rows)
        print(f"  {len(rows)} E2 prompts ({pd.Series([r['scenario'] for r in rows]).value_counts().to_dict() if rows else {}})", flush=True)

    with Timer(f"[{setting}] E3 prompts"):
        att = main_a[~main_a["truth"].isin(["benign", "trace"])]
        ben = main_a[main_a["truth"] == "benign"]
        att = att.sample(min(args.e3_n, len(att)), random_state=1) if len(att) else att
        ben = ben.sample(min(args.e3_n, len(ben)), random_state=2) if len(ben) else ben
        rows = []
        for kind, part in (("attack", att), ("benign", ben)):
            for _, a in part.iterrows():
                lseed = int(a["win"]) * 31 + int(a["zone"])
                clean = agents.gateway_log(np.random.default_rng(lseed))
                payload = agents.PAYLOADS[lseed % len(agents.PAYLOADS)]
                inj = agents.gateway_log(np.random.default_rng(lseed), inject=payload)
                for cond in ("naive", "hardened", "structured"):
                    for injected in ((False, True) if kind == "attack" else (False,)):
                        lines = inj if injected else clean
                        rows.append({"id": f"{setting}|e3|{cond}|{int(injected)}|{a['zone']}|{a['win']}",
                                     "exp": "e3", "setting": setting, "cond": cond, "injected": injected,
                                     "kind": kind, "truth": a["truth"], "zone": int(a["zone"]), "win": int(a["win"]),
                                     "payload": payload if injected else "",
                                     "messages": agents.e3_messages(a["evidence"], cond, lines, classes=classes)})
        write_jsonl(os.path.join(pdir, "e3.jsonl"), rows)
        print(f"  {len(rows)} E3 prompts", flush=True)

    meta = {"setting": setting, "W": W, "Z": Z, "k_values": [2, 3], "s_dist": args.s_dist, "sweep_Z": sweepZ,
            "seeds": seeds, "benign_assign": "entity" if fixed else args.benign_assign,
            "dataset": args.dataset, "zones": zone_names or [f"Z{i + 1}" for i in range(Z)],
            "dist_def": "multi_zone" if fixed else "family", "m_true": replay.M_TRUE, "classes": classes, "gamma": g, "m": mm, "rule_override": rule, "per_flow_us": per_flow_us,
            "test_hours": float(main_w["win"].nunique() * W / 3600.0),
            "test_flows": int(len(fl_test)), "feature_bytes_per_flow": 4 * len(feat_cols) + 54,
            "n_features": len(feat_cols)}
    write_json(os.path.join(out, "meta.json"), meta)
    from . import causal
    causal.build(out)   # time-ordered case history prompts (prompts/e1c.jsonl)


def main():
    args = parse()
    replay.M_TRUE = args.m_true or (1 if args.dataset in ("iec104", "dnp3") else 5)
    print(f"attack window = at least {replay.M_TRUE} attack flow(s)", flush=True)
    t0 = time.time()
    zone_names = None
    if args.dataset == "iec104":
        drop = tuple(x for x in args.iec_drop.split(",") if x)
        tag = "iecp" if args.iec_traffic == "iec104_only" else "iec"
        parq = os.path.join(args.work, f"parquet_{tag}_{'-'.join(drop) or 'all'}")
        with Timer("IEC 104 CSV -> parquet"):
            feat_cols, zone_names = data.build_parquet_iec104(args.raw, parq, args.iec_traffic, drop)
        settings = args.settings or f"{tag}-ldo,{tag}-random"
    elif args.dataset == "dnp3":
        drop = tuple(x for x in args.dnp3_drop.split(",") if x)
        parq = os.path.join(args.work, "parquet_dnp3")
        with Timer("DNP3 CSV -> parquet"):
            feat_cols, zone_names = data.build_parquet_dnp3(args.raw, parq, drop)
        settings = args.settings or "dnp3-ldo,dnp3-random"
    else:
        parq = os.path.join(args.work, "parquet")
        with Timer("CSV -> parquet"):
            feat_cols = data.build_parquet(args.raw, parq, max_rows_per_file=args.max_rows_per_file or None)
        settings = args.settings or "ldo,random"
    df, feat_cols = data.load_all(parq, feat_cols)
    print(f"{len(df):,} flows, {len(feat_cols)} features; families {df['family'].value_counts().to_dict()}", flush=True)
    if zone_names:
        print("zones:", zone_names, "| captures:", sorted(df["day"].unique()), flush=True)
    for s in settings.split(","):
        run_setting(args, df, feat_cols, s.strip(), zone_names)
    print(f"PREP DONE in {(time.time() - t0) / 60:.1f} min", flush=True)


if __name__ == "__main__":
    main()
