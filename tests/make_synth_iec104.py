"""Tiny synthetic copy of the IEC 104 dataset layout (offline smoke test only)."""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
from make_synth import COLS

CAPS = [("20200425", "m_sp_na_1_DoS"), ("20200426", "c_ci_na_1"), ("20200428", "c_se_na_1_DoS"),
        ("20200605", "c_rd_na_1"), ("20200606", "c_rp_na_1_DoS"), ("20200608", "mitm_drop")]
ENTS = ["qtester"] + [f"iecserver{i}" for i in range(1, 8)]


def make(out, seed=0):
    rng = np.random.default_rng(seed)
    for date, att in CAPS:
        cap = f"{date}_UOWM_IEC104_Dataset_{att}"
        t0 = pd.Timestamp(f"{date[:4]}-{date[4:6]}-{date[6:]} 00:10:00")
        targets = rng.choice(ENTS[1:], 3 if att.endswith("DoS") else 1, replace=False)
        for e in ENTS:
            d = os.path.join(out, cap, cap, f"{cap}_{e}")
            os.makedirs(d, exist_ok=True)
            n = 4000
            ts = t0 + pd.to_timedelta(np.sort(rng.integers(0, 7200, n)), unit="s")
            X = rng.lognormal(3, 1.2, (n, len(COLS) - 2))
            lab = np.array(["NORMAL"] * n, dtype=object)
            if e in targets:
                k = 1500 if att.endswith("DoS") else 300
                idx = rng.choice(np.where((ts > t0 + pd.Timedelta(minutes=30)) & (ts < t0 + pd.Timedelta(minutes=90)))[0], k, replace=False)
                lab[idx] = att
                X[idx] *= 4 if att.endswith("DoS") else 1.6
            df = pd.DataFrame(X, columns=[c for c in COLS if c not in ("Timestamp", "Label")])
            df["Dst Port"] = rng.choice([2404, 443, 53], n); df["Protocol"] = 6
            df.insert(2, "Timestamp", ts.strftime("%d/%m/%Y %I:%M:%S %p")); df["Label"] = lab
            df = df[COLS]
            for c, v in (("Dst IP", "10.0.0.2"), ("Src Port", 5555), ("Src IP", "10.0.0.9"), ("Flow ID", "x")):
                df.insert(0, c, v)
            df.to_csv(os.path.join(d, f"{cap}_{e}.pcap_Flow.csv"), index=False)
            df[(df["Dst Port"] == 2404) | (df["Label"] != "NORMAL")].to_csv(os.path.join(d, f"{cap}_{e}_iec104_only.pcap_Flow.csv"), index=False)
    print("ok", out)


if __name__ == "__main__":
    make(sys.argv[1])
