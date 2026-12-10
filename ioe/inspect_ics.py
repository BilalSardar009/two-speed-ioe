"""Print the layout of an ICS flow dataset (IEC 104 or DNP3) so the loader can be checked against it.
python -m ioe.inspect_ics DATA/dnp3/raw"""
import collections
import glob
import os
import sys

import pandas as pd

root = sys.argv[1]
print("tree (depth <= 3, first 6 files per folder):")
for dp, dn, fn in sorted(os.walk(root)):
    depth = dp[len(root):].count(os.sep)
    if depth <= 3:
        print("  " * depth + (os.path.basename(dp) or dp) + "/", sorted(fn)[:6], f"(+{max(len(fn) - 6, 0)})" if len(fn) > 6 else "")
csvs = sorted(glob.glob(os.path.join(root, "**", "*.csv"), recursive=True))
print(f"\n{len(csvs)} CSV files; suffix patterns:")
pat = collections.Counter("_".join(os.path.basename(c).split("_")[-2:]) for c in csvs)
for k, v in pat.most_common(20):
    print(f"  {v:4d}  *{k}")
print("\nfirst 25 CSV paths:")
for c in csvs[:25]:
    print("  ", os.path.relpath(c, root), f"{os.path.getsize(c) / 1e6:.1f} MB")

shown = 0
for c in csvs:
    if shown >= 3 or "balanced" in c.lower():
        continue
    try:
        d = pd.read_csv(c, nrows=3000, low_memory=False)
    except Exception as e:
        print("cannot read", c, e)
        continue
    shown += 1
    print(f"\n=== {os.path.relpath(c, root)}")
    print("columns:", [x.strip() for x in d.columns][:95])
    lab = [x for x in d.columns if x.strip().lower() == "label"]
    if lab:
        print("label values:", d[lab[0]].astype(str).value_counts().head(10).to_dict())
    ts = [x for x in d.columns if "timestamp" in x.strip().lower()]
    if ts:
        print("time column", ts[0].strip(), "examples:", d[ts[0]].astype(str).head(3).tolist())

print("\nlabel totals per CSV group (CICFlowMeter-style files, excluding balanced train/test files):")
tot = collections.defaultdict(collections.Counter)
for c in csvs:
    if "balanced" in c.lower():
        continue
    try:
        h = pd.read_csv(c, nrows=0).columns
        lab = [x for x in h if x.strip().lower() == "label"]
        if not lab:
            continue
        s = pd.read_csv(c, usecols=lab, low_memory=False)[lab[0]].astype(str)
        grp = "cicflowmeter" if "flow id" in [x.strip().lower() for x in h] else "other-parser"
        tot[grp].update(s.value_counts().to_dict())
    except Exception:
        pass
for g, cnt in tot.items():
    print(f"  {g}: {sum(cnt.values()):,} rows; {dict(cnt.most_common(25))}")
