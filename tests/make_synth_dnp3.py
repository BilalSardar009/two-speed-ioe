"""Tiny synthetic copy of the DNP3 dataset layout (offline smoke test only)."""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
from make_synth import COLS

CAPS = [("20200514", "DNP3_Disable_Unsolicited_Messages_Attack", "DISABLE_UNSOLICITED"),
        ("20200515", "DNP3_Cold_Restart_Attack", "COLD_RESTART"), ("20200516", "DNP3_Enumerate", "DNP3_ENUMERATE"),
        ("20200518", "DNP3_Replay_Attack", "REPLAY"), ("20200519", "DNP3_Stop_Application_Attack", "STOP_APP")]
ENTS = ["Master", "Attacker_01"] + [f"Slave_{i:02d}" for i in range(1, 9)]


def make(out, seed=0):
    rng = np.random.default_rng(seed)
    for date, cap, lab_att in CAPS:
        folder = f"{date}_{cap}"
        d = os.path.join(out, folder, "CSV Files", "120_timeout", "CIC_Flow_Labeled")
        os.makedirs(d, exist_ok=True)
        t0 = pd.Timestamp(f"{date[:4]}-{date[4:6]}-{date[6:]} 22:00:00")
        targets = rng.choice(ENTS[2:], 4, replace=False)
        for e in ENTS:
            n = 3000
            ts = t0 + pd.to_timedelta(np.sort(rng.integers(0, 7200, n)), unit="s")
            X = rng.lognormal(3, 1.2, (n, len(COLS) - 2))
            lab = np.array(["NORMAL"] * n, dtype=object)
            if e in targets:
                idx = rng.choice(np.where((ts > t0 + pd.Timedelta(minutes=30)) & (ts < t0 + pd.Timedelta(minutes=90)))[0], 400, replace=False)
                lab[idx] = lab_att
                X[idx] *= 2.5
            lab[:3] = "No Label"
            df = pd.DataFrame(X, columns=[c for c in COLS if c not in ("Timestamp", "Label")])
            df["Dst Port"] = rng.choice([20000, 443], n); df["Protocol"] = 6
            df.insert(2, "Timestamp", ts.strftime("%d/%m/%Y %I:%M:%S %p")); df["Label"] = lab
            df = df[COLS]
            for c, v in (("Dst IP", "10.0.0.2"), ("Src Port", 5555), ("Src IP", "10.0.0.9"), ("Flow ID", "x")):
                df.insert(0, c, v)
            df.insert(0, "Unnamed: 0", np.arange(n))
            df.to_csv(os.path.join(d, f"{folder}_UOWM_DNP3_Dataset_{e}.pcap_FlowLABELED.csv"), index=False)
    print("ok", out)


if __name__ == "__main__":
    make(sys.argv[1])
