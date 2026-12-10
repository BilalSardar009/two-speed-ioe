"""Builds docs/data/results.json for the project page from runs/report/*.csv and the archived latency report."""
import csv, json, sys, re
# Run from the repository root:  python docs/build/build_data.py
R = sys.argv[1] if len(sys.argv) > 1 else "runs"
OUT = sys.argv[2] if len(sys.argv) > 2 else "docs/data/results.json"
FULL = sys.argv[3] if len(sys.argv) > 3 else "runs/report/archive/summary_with_llm_latency.md"
rep = f"{R}/report"
rows = lambda f: list(csv.DictReader(open(f"{rep}/{f}")))
num = lambda v: (None if v in ("", None, "nan") else float(v))
MODEL = {"glm53-flash": "GLM-5.3-Flash", "qwen38-27b": "Qwen3.8-27B", "dsv4-flash": "DeepSeek-V4-Flash",
         "gptoss-120b": "gpt-oss-120b", "granite33-8b": "Granite-3.3-8B", "-": None}

# latency (median time from window end to decision, LLM judging each alert first), from the archived analysis
lat = {}
sec = None
for l in open(FULL):
    if l.startswith("## "):
        sec = l
    if sec and "E1 placement" in sec and l.startswith("| random | 2 | central LLM (all alerts), retrieval |"):
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        lat[c[3]] = float(c[11]) / 1000

e1 = []
for r in rows("e1_main.csv"):
    if r["k"] != "2" or r["seed"] != "0":
        continue
    pol, m = r["policy"], r["model"]
    if "gated" in pol or "two-speed" in pol and "causal" not in pol:
        continue
    e1.append({"setting": r["setting"], "Z": int(r["Z"]), "policy": pol, "model": MODEL.get(m, m),
               "recall": num(r["recall"]), "localised": num(r["recall_localised"]), "distributed": num(r["recall_distributed"]),
               "false_conf": num(r["false_conf_per_zone_day"]), "precision": num(r["precision"]),
               "withdrawn": num(r["withdrawn_containments_per_zone_day"]), "kb_h": num(r["kbytes_per_hour"]),
               "calls_h": num(r["llm_calls_per_hour"]), "lat_p50_ms": num(r["latency_p50_ms"])})
sweep = []
for r in rows("e1_sweep.csv"):
    sweep.append({"setting": r["setting"], "Z": int(r["Z"]), "k": int(r["k"]), "seed": int(r["seed"]), "policy": r["policy"],
                  "recall": num(r["recall"]), "false_conf": num(r["false_conf_per_zone_day"]),
                  "localised": num(r["recall_localised"])})
e2 = [{"setting": r["setting"], "scenario": r["scenario"], "forger": r["forger"], "f": int(r["f"]), "defence": r["defence"],
       "model": MODEL.get(re.sub(r".*\((.*)\)", r"\1", r["defence"]), None) if "LLM" in r["defence"] else None,
       "n": int(r["n"]), "rate": num(r["confirmed_rate"])} for r in rows("e2.csv")]
e3 = [{"setting": r["setting"], "model": MODEL[r["model"]], "condition": r["condition"], "recall_clean": num(r["attack_recall_clean"]),
       "recall_injected": num(r["attack_recall_injected"]), "flip": num(r["flip_rate"]), "benign_fc": num(r["benign_false_confirm"]),
       "parse_ok": num(r["parse_ok"]), "n_attack": int(r["n_attack"])} for r in rows("e3.csv")]
e4 = [{"validators": int(r["validators"]), "faulty": int(r["faulty"]), "rate": int(r["rate_tx_s"]), "bytes": int(r["payload_bytes"]),
       "sent": int(r["sent"]), "committed": int(r["committed"]), "p50": num(r["lat_p50_s"]), "p95": num(r["lat_p95_s"])} for r in rows("e4_ledger.csv")]
base = [{"rate": int(r["rate_tx_s"]), "faulty": int(r["faulty"]), "outage": num(r["outage_s"]), "sent": int(r["sent"]),
         "committed": int(r["committed"]), "p50": num(r["lat_p50_s"]), "p95": num(r["lat_p95_s"]), "max": num(r["lat_max_s"]),
         "verifies": r["chain_verifies"]} for r in rows("e4_baseline.csv")]
tamper = json.load(open(f"{R}/ledger_baseline/tamper.json"))
det = []
for r in rows("detector.csv"):
    d = {"setting": r["setting"], "accuracy": num(r["accuracy"]), "benign_fpr": num(r["benign_flow_fpr"])}
    for k, v in r.items():
        if k.startswith("detected_") and v:
            d[k[9:]] = num(v)
    det.append(d)
sig = [{"exp": r["exp"], "setting": r["setting"], "A": r["A"], "B": r["B"], "measure": r["measure"], "n": int(r["n"]),
        "a": num(r["rate_A"]), "b": num(r["rate_B"]), "diff": num(r["diff"]), "lo": num(r["ci95_lo"]), "hi": num(r["ci95_hi"]),
        "p": num(r["p_mcnemar"]), "p_holm": num(r["p_holm"])} for r in rows("significance.csv")]
json.dump({"latency_s": lat, "e1": e1, "sweep": sweep, "e2": e2, "e3": e3, "e4": e4, "e4_baseline": base, "tamper": tamper,
           "detector": det, "significance": sig}, open(OUT, "w"), separators=(",", ":"))
print("latency", lat)
print({k: len(v) for k, v in [("e1", e1), ("sweep", sweep), ("e2", e2), ("e3", e3), ("e4", e4), ("sig", sig)]})
