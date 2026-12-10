"""Print the layout of the IEC 104 dataset so the loader can be checked against it.
python -m ioe.inspect_iec104 DATA/iec104/raw"""
import collections
import glob
import os
import sys

import pandas as pd

root = sys.argv[1]
caps = sorted(glob.glob(os.path.join(root, "*")))
print(f"{len(caps)} captures")
csvs = sorted(glob.glob(os.path.join(root, "**", "*.csv"), recursive=True))
print(f"{len(csvs)} CSV files; name patterns:")
pat = collections.Counter(os.path.basename(c).split("_")[-1] if "_" in os.path.basename(c) else os.path.basename(c) for c in csvs)
for k, v in pat.most_common(15):
    print(f"  {v:4d}  *{k}")
cap0 = caps[0]
print("\nfirst capture tree:", cap0)
for dp, dn, fn in os.walk(cap0):
    depth = dp[len(cap0):].count(os.sep)
    if depth <= 3:
        print("  " * depth + os.path.basename(dp) + "/", [f for f in fn][:8])
shown = set()
for c in csvs:
    kind = "iec104-parser" if "104" in os.path.basename(c).lower() and "flow" not in os.path.basename(c).lower() else "other"
    key = (os.path.basename(c).split("_")[-1], kind)
    if key in shown or len(shown) >= 4:
        continue
    shown.add(key)
    try:
        d = pd.read_csv(c, nrows=2000, low_memory=False)
    except Exception as e:
        print("cannot read", c, e)
        continue
    print(f"\n=== {os.path.relpath(c, root)}  ({os.path.getsize(c) / 1e6:.1f} MB)")
    print("columns:", list(d.columns)[:90])
    lab = [x for x in d.columns if x.strip().lower() == "label"]
    if lab:
        print("label values (first 2000 rows):", d[lab[0]].value_counts().head(10).to_dict())
    ts = [x for x in d.columns if "time" in x.strip().lower()]
    if ts:
        print("time column", ts[0], "examples:", d[ts[0]].astype(str).head(3).tolist())
# label totals over all CICFlowMeter-style CSVs
tot = collections.Counter()
rows = 0
for c in csvs:
    try:
        h = pd.read_csv(c, nrows=0).columns
        lab = [x for x in h if x.strip().lower() == "label"]
        if not lab:
            continue
        s = pd.read_csv(c, usecols=lab, low_memory=False)[lab[0]].astype(str)
        tot.update(s.value_counts().to_dict())
        rows += len(s)
    except Exception:
        pass
print(f"\nall labelled rows: {rows:,}; label totals: {dict(tot.most_common(30))}")
