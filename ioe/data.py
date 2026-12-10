"""Load CSE-CIC-IDS2018 processed CSVs into clean per-day parquet files and make block-wise splits.

Block-wise split: each day is cut into contiguous 10-minute blocks and whole blocks are assigned to
train / val / test. Windows replayed from val or test blocks therefore keep the original traffic
density, which matters because the zone detector counts flagged flows per window.
"""
import glob
import os

import numpy as np
import pandas as pd

from .common import CSE_FILES, DNP3_TEST_PREFIXES, FAMILIES, IEC_TEST_PREFIX, LDO_TEST_DAYS, Timer, family_of, ensure

DROP_COLS = {"Flow ID", "Src IP", "Src Port", "Dst IP", "Timestamp", "Label", "Unnamed: 0"}  # Unnamed: 0 = row index in DNP3 files
BLOCK_S = 600


def _parse_ts(col):
    ts = pd.to_datetime(col, format="%d/%m/%Y %H:%M:%S", errors="coerce")
    if ts.isna().mean() > 0.5:   # IEC 104 files: 12-hour clock with AM/PM
        ts = pd.to_datetime(col, format="%d/%m/%Y %I:%M:%S %p", errors="coerce")
    return ts


def _clean_chunk(ch: pd.DataFrame, feat_cols):
    ch = ch[ch["Label"] != "Label"]  # repeated header rows inside some files
    ts = _parse_ts(ch["Timestamp"])
    ok = ts.notna()
    ch, ts = ch[ok], ts[ok]
    out = pd.DataFrame(index=ch.index)
    for c in feat_cols:
        v = pd.to_numeric(ch[c], errors="coerce").astype("float64")
        v = v.replace([np.inf, -np.inf], np.nan).fillna(0.0).clip(-1e12, 1e12)
        out[c] = v.astype("float32")
    out["ts"] = ((ts - pd.Timestamp("1970-01-01")) // pd.Timedelta(seconds=1)).astype("int64")
    out["label"] = ch["Label"].astype(str).str.strip()
    out["family"] = out["label"].map(family_of)
    return out


def common_features(raw_dir):
    cols = None
    for f in CSE_FILES:
        p = os.path.join(raw_dir, f)
        if not os.path.exists(p):
            continue
        hdr = pd.read_csv(p, nrows=0).columns.str.strip().tolist()
        c = [x for x in hdr if x not in DROP_COLS]
        cols = c if cols is None else [x for x in cols if x in c]
    if not cols:
        raise SystemExit(f"no CSE-CIC-IDS2018 CSVs found in {raw_dir}")
    return cols


def build_parquet(raw_dir, out_dir, chunksize=1_000_000, max_rows_per_file=None):
    """CSV -> one parquet per day. Re-running skips days already converted."""
    ensure(out_dir)
    feat_cols = common_features(raw_dir)
    for f in CSE_FILES:
        p = os.path.join(raw_dir, f)
        if not os.path.exists(p):
            print("missing", p, flush=True)
            continue
        done = glob.glob(os.path.join(out_dir, f"{f[:-4]}.parquet"))
        if done:
            continue
        with Timer(f"convert {f}"):
            parts, n = [], 0
            for ch in pd.read_csv(p, chunksize=chunksize, dtype=str, low_memory=False):
                ch.columns = ch.columns.str.strip()
                parts.append(_clean_chunk(ch, feat_cols))
                n += len(ch)
                if max_rows_per_file and n >= max_rows_per_file:
                    break
            df = pd.concat(parts, ignore_index=True)
            df["day"] = pd.to_datetime(df["ts"], unit="s").dt.strftime("%Y-%m-%d")
            # each file is one capture day; files contain a few stray rows dated elsewhere
            df["day"] = df["day"].mode().iloc[0]
            df = df[df["family"] != "unknown"]
            df.to_parquet(os.path.join(out_dir, f"{f[:-4]}.parquet"), index=False)
            print(f"  {len(df):,} flows, families: {df['family'].value_counts().to_dict()}", flush=True)
    return feat_cols


def iec104_files(raw_dir, traffic="all", drop=()):
    """(capture, entity, csv) per entity and capture. traffic='all': CICFlowMeter on the whole capture;
    'iec104_only': CICFlowMeter on the IEC 104 packets only. Entities in `drop` are skipped."""
    out = []
    for cap in sorted(glob.glob(os.path.join(raw_dir, "*"))):
        for f in sorted(glob.glob(os.path.join(cap, "**", "*.pcap_Flow.csv"), recursive=True)):
            b = os.path.basename(f)
            only = "_iec104_only" in b
            if only != (traffic == "iec104_only"):
                continue
            ent = b.replace("_iec104_only", "").replace(".pcap_Flow.csv", "").split("_")[-1]
            if ent in drop:
                continue
            out.append((os.path.basename(cap), ent, f))
    return out


def build_parquet_iec104(raw_dir, out_dir, traffic="all", drop=()):
    """One parquet per capture; 'zone' = testbed entity (HMI or IEC 104 server) that recorded the flow."""
    ensure(out_dir)
    files = iec104_files(raw_dir, traffic, drop)
    if not files:
        raise SystemExit(f"no IEC 104 *.pcap_Flow.csv under {raw_dir}")
    hdr = pd.read_csv(files[0][2], nrows=0).columns.str.strip().tolist()
    feat_cols = [c for c in hdr if c not in DROP_COLS]
    ents = sorted({e for _, e, _ in files})
    caps = sorted({c for c, _, _ in files})
    for cap in caps:
        op = os.path.join(out_dir, f"{cap}.parquet")
        if os.path.exists(op):
            continue
        with Timer(f"convert {cap}"):
            parts = []
            for c, e, f in files:
                if c != cap:
                    continue
                d = pd.read_csv(f, dtype=str, low_memory=False)
                d.columns = d.columns.str.strip()
                d = _clean_chunk(d, feat_cols)
                d["zone_name"] = e
                parts.append(d)
            df = pd.concat(parts, ignore_index=True)
            df["day"] = cap[:4] + "-" + cap[4:6] + "-" + cap[6:8] + "_" + cap.split("_Dataset_")[-1]
            df = df[df["family"] != "unknown"]
            df.to_parquet(op, index=False)
            print(f"  {len(df):,} flows, zones {df['zone_name'].nunique()}, labels {df['label'].value_counts().to_dict()}", flush=True)
    return feat_cols, ents


def dnp3_files(raw_dir, drop=()):
    """(capture, entity, csv) for the CICFlowMeter files of the DNP3 data set; entity = Slave_01, Master, Attacker_02, ...
    Entities whose name starts with an entry of `drop` are skipped."""
    out = []
    for f in sorted(glob.glob(os.path.join(raw_dir, "**", "*.pcap_FlowLABELED.csv"), recursive=True)):
        if "balanced" in f.lower():
            continue
        cap = os.path.relpath(f, raw_dir).split(os.sep)[0]
        ent = os.path.basename(f).split("_Dataset_")[-1].replace(".pcap_FlowLABELED.csv", "")
        if any(ent.lower().startswith(d.lower()) for d in drop if d):
            continue
        out.append((cap, ent, f))
    return out


def build_parquet_dnp3(raw_dir, out_dir, drop=("Master", "Attacker")):
    """One parquet per attack capture; 'zone' = DNP3 outstation that recorded the flow."""
    ensure(out_dir)
    files = dnp3_files(raw_dir, drop)
    if not files:
        raise SystemExit(f"no DNP3 *.pcap_FlowLABELED.csv under {raw_dir}")
    hdr = pd.read_csv(files[0][2], nrows=0).columns.str.strip().tolist()
    feat_cols = [c for c in hdr if c not in DROP_COLS]
    ents = sorted({e for _, e, _ in files})
    for cap in sorted({c for c, _, _ in files}):
        op = os.path.join(out_dir, f"{cap}.parquet")
        if os.path.exists(op):
            continue
        with Timer(f"convert {cap}"):
            parts = []
            for c, e, f in files:
                if c != cap:
                    continue
                d = pd.read_csv(f, dtype=str, low_memory=False)
                d.columns = d.columns.str.strip()
                if d.columns.duplicated().any():   # a few files repeat columns (e.g. two Label columns)
                    dup = sorted(set(d.columns[d.columns.duplicated()]))
                    if "Label" in dup:
                        labs = d.loc[:, d.columns == "Label"]
                        print(f"  {os.path.basename(f)}: duplicate Label columns, values "
                              f"{[labs.iloc[:, i].value_counts().head(3).to_dict() for i in range(labs.shape[1])]}", flush=True)
                    if "Label" in dup:   # keep the Label copy with real labels ("No Label" / empty = unusable)
                        bad = [((labs.iloc[:, i].fillna("").str.strip().isin(["", "No Label"])).sum(), i)
                               for i in range(labs.shape[1])]
                        best = labs.iloc[:, min(bad)[1]]
                        d = d.loc[:, d.columns != "Label"]
                        d["Label"] = best.values
                    d = d.loc[:, ~d.columns.duplicated()]
                for col in feat_cols:
                    if col not in d.columns:
                        d[col] = "0"
                d = _clean_chunk(d, feat_cols)
                d["zone_name"] = e
                parts.append(d)
            df = pd.concat(parts, ignore_index=True)
            df["day"] = cap[:4] + "-" + cap[4:6] + "-" + cap[6:8] + "_" + cap[9:]
            df = df[df["family"] != "unknown"]
            df.to_parquet(op, index=False)
            print(f"  {len(df):,} flows, zones {df['zone_name'].nunique()}, labels {df['label'].value_counts().to_dict()}", flush=True)
    return feat_cols, ents


def load_all(parq_dir, feat_cols=None):
    files = sorted(glob.glob(os.path.join(parq_dir, "*.parquet")))
    if not files:
        raise SystemExit(f"no parquet in {parq_dir}")
    dfs = [pd.read_parquet(p) for p in files]
    df = pd.concat(dfs, ignore_index=True)
    if feat_cols is None:
        feat_cols = [c for c in df.columns if c not in ("ts", "label", "family", "day", "zone_name")]
    return df, feat_cols


def assign_split(df, setting, seed=0, val_frac=0.15, test_frac=0.2):
    """Return a numpy array of 'train'/'val'/'test' per flow.

    setting='ldo'    : LDO_TEST_DAYS -> test (whole days); other days split by block into train/val.
    setting='random' : every day split by block into train/val/test.
    """
    rng = np.random.default_rng(seed)
    day_code, day_names = pd.factorize(df["day"].values)
    block = df["ts"].values // BLOCK_S
    key = day_code.astype(np.int64) * 10_000_000 + (block - block.min())
    uniq, inv = np.unique(key, return_inverse=True)
    r = rng.random(len(uniq))
    udays = np.asarray(day_names)[uniq // 10_000_000]
    if setting.endswith("ldo"):
        if setting == "ldo":
            is_test = np.isin(udays, LDO_TEST_DAYS)
        elif setting.startswith("dnp3"):
            is_test = np.array([str(d).startswith(DNP3_TEST_PREFIXES) for d in udays])
        else:
            is_test = np.array([str(d).startswith(IEC_TEST_PREFIX) for d in udays])
        lab = np.where(is_test, "test", np.where(r < val_frac, "val", "train"))
    elif setting.endswith("random"):
        lab = np.where(r < test_frac, "test", np.where(r < test_frac + val_frac, "val", "train"))
    else:
        raise ValueError(setting)
    return lab[inv]


def train_sample(df, split, caps, seed=0):
    """Indices of a capped, class-balanced-ish training sample."""
    rng = np.random.default_rng(seed)
    idx = np.where(split == "train")[0]
    fam = df["family"].values[idx]
    keep = []
    for f in FAMILIES:
        fi = idx[fam == f]
        cap = caps.get(f, caps.get("default", 400_000))
        if len(fi) > cap:
            fi = rng.choice(fi, cap, replace=False)
        keep.append(fi)
    keep = np.concatenate(keep)
    rng.shuffle(keep)
    return keep
