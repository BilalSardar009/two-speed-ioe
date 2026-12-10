"""Write small synthetic CSVs with the exact CSE-CIC-IDS2018 layout (for the offline smoke test only)."""
import os
import sys

import numpy as np
import pandas as pd

COLS = ("Dst Port,Protocol,Timestamp,Flow Duration,Tot Fwd Pkts,Tot Bwd Pkts,TotLen Fwd Pkts,TotLen Bwd Pkts,"
        "Fwd Pkt Len Max,Fwd Pkt Len Min,Fwd Pkt Len Mean,Fwd Pkt Len Std,Bwd Pkt Len Max,Bwd Pkt Len Min,"
        "Bwd Pkt Len Mean,Bwd Pkt Len Std,Flow Byts/s,Flow Pkts/s,Flow IAT Mean,Flow IAT Std,Flow IAT Max,"
        "Flow IAT Min,Fwd IAT Tot,Fwd IAT Mean,Fwd IAT Std,Fwd IAT Max,Fwd IAT Min,Bwd IAT Tot,Bwd IAT Mean,"
        "Bwd IAT Std,Bwd IAT Max,Bwd IAT Min,Fwd PSH Flags,Bwd PSH Flags,Fwd URG Flags,Bwd URG Flags,"
        "Fwd Header Len,Bwd Header Len,Fwd Pkts/s,Bwd Pkts/s,Pkt Len Min,Pkt Len Max,Pkt Len Mean,Pkt Len Std,"
        "Pkt Len Var,FIN Flag Cnt,SYN Flag Cnt,RST Flag Cnt,PSH Flag Cnt,ACK Flag Cnt,URG Flag Cnt,"
        "CWE Flag Count,ECE Flag Cnt,Down/Up Ratio,Pkt Size Avg,Fwd Seg Size Avg,Bwd Seg Size Avg,"
        "Fwd Byts/b Avg,Fwd Pkts/b Avg,Fwd Blk Rate Avg,Bwd Byts/b Avg,Bwd Pkts/b Avg,Bwd Blk Rate Avg,"
        "Subflow Fwd Pkts,Subflow Fwd Byts,Subflow Bwd Pkts,Subflow Bwd Byts,Init Fwd Win Byts,"
        "Init Bwd Win Byts,Fwd Act Data Pkts,Fwd Seg Size Min,Active Mean,Active Std,Active Max,Active Min,"
        "Idle Mean,Idle Std,Idle Max,Idle Min,Label").split(",")

DAYS = {
    "Wednesday-14-02-2018": ["FTP-BruteForce", "SSH-Bruteforce"],
    "Thursday-15-02-2018": ["DoS attacks-GoldenEye", "DoS attacks-Slowloris"],
    "Friday-16-02-2018": ["DoS attacks-SlowHTTPTest", "DoS attacks-Hulk"],
    "Thuesday-20-02-2018": ["DDoS attacks-LOIC-HTTP", "DDOS attack-LOIC-UDP"],
    "Wednesday-21-02-2018": ["DDOS attack-LOIC-UDP", "DDOS attack-HOIC"],
    "Thursday-22-02-2018": ["Brute Force -Web", "Brute Force -XSS", "SQL Injection"],
    "Friday-23-02-2018": ["Brute Force -Web", "Brute Force -XSS", "SQL Injection"],
    "Wednesday-28-02-2018": ["Infilteration"],
    "Thursday-01-03-2018": ["Infilteration"],
    "Friday-02-03-2018": ["Bot"],
}
SHIFT = {"FTP": 2, "SSH": 2.5, "GoldenEye": 3, "Slowloris": 3.5, "SlowHTTPTest": 4, "Hulk": 4.5, "LOIC-HTTP": 5,
         "LOIC-UDP": 5.5, "HOIC": 6, "Web": 1.5, "XSS": 1.6, "SQL": 1.7, "Infil": 0.3, "Bot": 2.2}


def shift_of(label):
    for k, v in SHIFT.items():
        if k.lower() in label.lower():
            return v
    return 0.0


def make(out, minutes=360, benign_per_min=60, seed=0):
    os.makedirs(out, exist_ok=True)
    rng = np.random.default_rng(seed)
    for name, labels in DAYS.items():
        d = name.split("-", 1)[1]
        t0 = pd.Timestamp(f"{d[6:10]}-{d[3:5]}-{d[0:2]} 08:00:00")
        rows = []
        nb = minutes * benign_per_min
        ts = t0 + pd.to_timedelta(np.sort(rng.integers(0, minutes * 60, nb)), unit="s")
        X = rng.lognormal(3, 1.5, (nb, len(COLS) - 2))
        lab = np.array(["Benign"] * nb, dtype=object)
        for j, L in enumerate(labels):
            start = 30 + j * 90
            dur = 40
            dist = ("DDOS" in L.upper()) or L == "Bot"
            n = dur * (300 if dist else 25)
            tsa = t0 + pd.to_timedelta(start * 60 + np.sort(rng.integers(0, dur * 60, n)), unit="s")
            Xa = rng.lognormal(3 + shift_of(L), 1.0, (n, len(COLS) - 2))
            ts = ts.append(tsa)
            X = np.vstack([X, Xa])
            lab = np.concatenate([lab, np.array([L] * n, dtype=object)])
        df = pd.DataFrame(X, columns=[c for c in COLS if c not in ("Timestamp", "Label")])
        df["Dst Port"] = rng.choice([80, 443, 21, 22, 53, 3389], len(df))
        df["Protocol"] = rng.choice([6, 17, 0], len(df), p=[0.8, 0.18, 0.02])
        df.insert(2, "Timestamp", ts.strftime("%d/%m/%Y %H:%M:%S"))
        df["Label"] = lab
        df.iloc[5, 3] = np.inf
        df = df[COLS]
        if name.startswith("Thuesday"):
            df.insert(0, "Dst IP", "172.31.0.1"); df.insert(0, "Src Port", 1234)
            df.insert(0, "Src IP", "18.0.0.1"); df.insert(0, "Flow ID", "x")
        hdr = pd.DataFrame([df.columns.tolist()], columns=df.columns)
        df = pd.concat([df.iloc[:100], hdr, df.iloc[100:]])  # a repeated header row, as in the real files
        df.to_csv(os.path.join(out, f"{name}_TrafficForML_CICFlowMeter.csv"), index=False)
        print(name, len(df))


if __name__ == "__main__":
    make(sys.argv[1])
