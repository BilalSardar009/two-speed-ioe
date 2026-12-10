"""Time-ordered case history: rebuild the retrieval prompts so that every alert only sees past alerts
from EARLIER windows (no look-ahead). Runs on the login node in seconds and writes prompts/e1c.jsonl
next to the existing prompt files; nothing else changes.

python -m ioe.causal --work RUNS
"""
import argparse
import glob
import os

import numpy as np
import pandas as pd

from . import agents
from .common import read_json, write_jsonl


def build(setting_dir, k=5):
    meta = read_json(os.path.join(setting_dir, "meta.json"))
    setting, Z, sd = meta["setting"], meta["Z"], meta["seeds"][0]
    ap = os.path.join(setting_dir, f"alerts_test_Z{Z}_s{sd}.parquet")
    mp = os.path.join(setting_dir, "memory_alerts.parquet")
    if not (os.path.exists(ap) and os.path.exists(mp)):
        return None
    al, mem = pd.read_parquet(ap), agents.CaseMemory(pd.read_parquet(mp))
    rows, n_cases = [], []
    for a in al.itertuples():
        cases = mem.cases_for_prompt(a.vec, k, before=int(a.win))
        n_cases.append(len(cases))
        rows.append({"id": f"{setting}|e1c|{a.zone}|{a.win}", "exp": "e1_causal", "setting": setting,
                     "zone": int(a.zone), "win": int(a.win), "truth": a.truth, "n_cases": len(cases),
                     "messages": agents.e1_messages(a.evidence, cases or None, classes=meta.get("classes"))})
    write_jsonl(os.path.join(setting_dir, "prompts", "e1c.jsonl"), rows)
    n = np.array(n_cases) if n_cases else np.zeros(1)
    print(f"{setting}: {len(rows)} prompts; earlier cases available: full {k} for {(n == k).mean():.0%}, "
          f"none for {(n == 0).mean():.0%}")
    return len(rows)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--work", required=True)
    args = a.parse_args()
    for m in sorted(glob.glob(os.path.join(args.work, "*", "meta.json"))):
        build(os.path.dirname(m))


if __name__ == "__main__":
    main()
