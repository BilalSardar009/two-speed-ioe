"""Shared constants and helpers for the IoE gated-agent experiments."""
import json
import os
import random
import time

import numpy as np

FAMILIES = ["benign", "dos", "ddos", "bruteforce", "web", "infiltration", "bot",
            "iec_command", "iec_flood", "mitm",       # IEC 60870-5-104 testbed (mitm also DNP3)
            "dnp3_command", "dnp3_recon"]              # DNP3 testbed (appended: earlier indices unchanged)
FAM2ID = {f: i for i, f in enumerate(FAMILIES)}
# attack families replayed into several zones at once (one campaign hits many sites)
DISTRIBUTED = {"ddos", "bot"}
# families counted as one group by the per-class quorum (zones often disagree between them)
QUORUM_GROUP = {"dos": "flood", "ddos": "flood"}

CSE_FILES = [
    "Wednesday-14-02-2018_TrafficForML_CICFlowMeter.csv",
    "Thursday-15-02-2018_TrafficForML_CICFlowMeter.csv",
    "Friday-16-02-2018_TrafficForML_CICFlowMeter.csv",
    "Thuesday-20-02-2018_TrafficForML_CICFlowMeter.csv",
    "Wednesday-21-02-2018_TrafficForML_CICFlowMeter.csv",
    "Thursday-22-02-2018_TrafficForML_CICFlowMeter.csv",
    "Friday-23-02-2018_TrafficForML_CICFlowMeter.csv",
    "Wednesday-28-02-2018_TrafficForML_CICFlowMeter.csv",
    "Thursday-01-03-2018_TrafficForML_CICFlowMeter.csv",
    "Friday-02-03-2018_TrafficForML_CICFlowMeter.csv",
]
# leave-days-out setting: the detector never sees these days; they are replayed as "deployment"
LDO_TEST_DAYS = ["2018-02-21", "2018-02-23", "2018-03-01"]
# IEC 104: train on the April 2020 captures, deploy on the June 2020 captures (new command types, MITM)
IEC_TEST_PREFIX = "2020-06"
# DNP3: train on 14-16 May 2020, deploy on 18-19 May 2020 (attack types not seen in training)
DNP3_TEST_PREFIXES = ("2020-05-18", "2020-05-19")
DNP3_COMMAND = {"disable_unsolicited", "cold_restart", "warm_restart", "init_data", "stop_app", "replay"}
DNP3_RECON = {"dnp3_enumerate", "dnp3_info"}


def family_of(label: str) -> str:
    s = str(label).strip().lower()
    if s in ("benign", "normal"):
        return "benign"
    if s in DNP3_COMMAND:
        return "dnp3_command"
    if s in DNP3_RECON:
        return "dnp3_recon"
    if s == "arp_poisoning":
        return "mitm"
    if s.startswith(("c_", "m_")):                    # IEC 104 ASDU types
        return "iec_flood" if s.endswith("_dos") else "iec_command"
    if "mitm" in s:
        return "mitm"
    if "ddos" in s or "loic" in s or "hoic" in s:
        return "ddos"
    if "dos" in s:
        return "dos"
    if "ftp-brute" in s or "ssh-brute" in s or s.endswith("bruteforce"):
        return "bruteforce"
    if "brute force -web" in s or "xss" in s or "sql" in s or "brute force" in s:
        return "web"
    if "infil" in s:
        return "infiltration"
    if s.startswith("bot"):
        return "bot"
    return "unknown"


def quorum_key(fam: str) -> str:
    return QUORUM_GROUP.get(fam, fam)


def seed_all(seed: int):
    random.seed(seed)
    np.random.seed(seed)
    try:
        import torch
        torch.manual_seed(seed)
    except Exception:
        pass


def ensure(p):
    os.makedirs(p, exist_ok=True)
    return p


def write_json(path, obj):
    ensure(os.path.dirname(os.path.abspath(path)))
    with open(path, "w") as f:
        json.dump(obj, f, indent=2, default=_np_default)


def read_json(path):
    with open(path) as f:
        return json.load(f)


def write_jsonl(path, rows):
    ensure(os.path.dirname(os.path.abspath(path)))
    with open(path, "w") as f:
        for r in rows:
            f.write(json.dumps(r, default=_np_default) + "\n")


def read_jsonl(path):
    out = []
    if not os.path.exists(path):
        return out
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line:
                out.append(json.loads(line))
    return out


def _np_default(o):
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.floating,)):
        return float(o)
    if isinstance(o, np.ndarray):
        return o.tolist()
    raise TypeError(type(o))


def dumps(o):
    return json.dumps(o, default=_np_default, separators=(",", ":"))


class Timer:
    def __init__(self, name):
        self.name = name

    def __enter__(self):
        self.t = time.time()
        print(f"[{time.strftime('%H:%M:%S')}] {self.name} ...", flush=True)
        return self

    def __exit__(self, *a):
        print(f"[{time.strftime('%H:%M:%S')}] {self.name} done in {time.time() - self.t:.1f}s", flush=True)
