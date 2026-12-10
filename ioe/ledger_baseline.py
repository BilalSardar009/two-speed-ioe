"""E4 baseline: the simpler alternative to a consensus ledger, a signed and hash-chained central log.

Each zone signs its decision record (secp256k1, as for the ledger transactions) and sends it to one log
server at the regional coordinator. The server checks the signature, appends the record to a hash chain,
writes it to disk with fsync and returns a signed receipt. We measure
  (1) commit latency at 5, 20 and 50 records per second,
  (2) availability when the log server fails for a fixed outage (zones buffer and retry), and
  (3) whether a dishonest coordinator can remove records without the other zones noticing.

python -m ioe.ledger_baseline --out RUNS/ledger_baseline
"""
import argparse
import hashlib
import json
import os
import random
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import requests

ZONES = 7


def keys(n):
    from eth_account import Account
    return [Account.from_key("0x" + hashlib.sha256(f"ioe-zone-{i}".encode()).hexdigest()) for i in range(n)]


def record(i, zone, size):
    base = {"zone": f"Z{zone + 1}", "seq": i, "window": 1519200000 + 60 * i, "verdict": "attack",
            "model": "gated-llm", "evidence_sha256": hashlib.sha256(str(i).encode()).hexdigest()}
    s = json.dumps(base, separators=(",", ":"))
    if size > len(s):
        base["rationale"] = ("flagged share and cross-zone volume agree with a flood; quorum of two zones. " * 20)[:size - len(s) - 16]
    return json.dumps(base, separators=(",", ":"))


def sign(acct, msg):
    from eth_account.messages import encode_defunct
    return acct.sign_message(encode_defunct(text=msg)).signature.hex()


def recover(msg, sig):
    from eth_account import Account
    from eth_account.messages import encode_defunct
    return Account.recover_message(encode_defunct(text=msg), signature=sig)


class LogServer:
    """Hash-chained append-only log with signature checks and fsync, served over HTTP."""

    def __init__(self, path, port, zone_addrs, server_acct):
        self.path, self.port, self.allowed, self.acct = path, port, set(zone_addrs), server_acct
        self.lock = threading.Lock()
        self.head = "0" * 64
        self.n = 0
        self.f = open(path, "a")
        self.httpd = None

    def append(self, body):
        msg, sig = body["record"], body["sig"]
        if recover(msg, sig) not in self.allowed:
            raise ValueError("bad signature")
        with self.lock:
            h = hashlib.sha256((self.head + msg + sig).encode()).hexdigest()
            self.f.write(json.dumps({"i": self.n, "prev": self.head, "hash": h, "record": msg, "sig": sig}) + "\n")
            self.f.flush()
            os.fsync(self.f.fileno())
            self.head, idx = h, self.n
            self.n += 1
        return {"i": idx, "hash": h, "server_sig": sign(self.acct, h)}

    def serve(self):
        srv = self

        class H(BaseHTTPRequestHandler):
            def log_message(self, *a):
                pass

            def do_POST(self):
                try:
                    body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
                    out = json.dumps(srv.append(body)).encode()
                    self.send_response(200)
                except Exception as e:
                    out = json.dumps({"error": str(e)}).encode()
                    self.send_response(400)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(out)))
                self.end_headers()
                self.wfile.write(out)

        self.httpd = ThreadingHTTPServer(("127.0.0.1", self.port), H)
        self.httpd.daemon_threads = True
        threading.Thread(target=self.httpd.serve_forever, daemon=True).start()

    def stop(self):
        if self.httpd:
            self.httpd.shutdown()
            self.httpd.server_close()
            self.httpd = None


def load_run(port, accts, rate, duration, size, outage=None, server_ctl=None):
    """Zones send signed records at `rate`; records that cannot be delivered are buffered and retried.
    outage = (start_s, end_s): the server is stopped in that interval."""
    sess = requests.Session()
    pending = []                      # (seq, zone, first_send_time)
    lats, receipts, failures = [], {}, 0
    t0 = time.time()
    i = 0
    down = False
    sigs = {}
    while True:
        now = time.time() - t0
        if outage and server_ctl:
            if not down and outage[0] <= now < outage[1]:
                server_ctl("stop"); down = True
            elif down and now >= outage[1]:
                server_ctl("start"); down = False
        if now < duration:
            target = i / rate
            if target <= now:
                z = i % len(accts)
                pending.append((i, z, time.time()))
                i += 1
        elif not pending:
            break
        if now > duration + 120:
            break
        still = []
        for k, (seq, z, ts) in enumerate(pending):
            msg = record(seq, z, size)
            sig = sigs.setdefault(seq, sign(accts[z], msg))
            try:
                r = sess.post(f"http://127.0.0.1:{port}", json={"record": msg, "sig": sig}, timeout=2)
                if r.status_code == 200:
                    lats.append(time.time() - ts)
                    receipts[seq] = (z, r.json())
                    continue
            except Exception:
                failures += 1
                still.extend(pending[k:])     # server unreachable: keep the rest buffered and retry later
                break
            still.append((seq, z, ts))
        pending = still
        if pending:
            time.sleep(0.05)
        else:
            time.sleep(max(0.0, min(0.01, (i / rate) - (time.time() - t0))))
    lats.sort()
    pct = lambda q: float(lats[min(len(lats) - 1, int(q * len(lats)))]) if lats else None
    return {"sent": i, "committed": len(lats), "lat_p50_s": pct(0.5), "lat_p95_s": pct(0.95),
            "lat_max_s": pct(1.0), "delivery_attempt_failures": failures,
            "throughput_tx_s": len(lats) / max(duration, 1e-9)}, receipts


def verify_chain(path):
    head = "0" * 64
    for line in open(path):
        e = json.loads(line)
        if e["prev"] != head or hashlib.sha256((head + e["record"] + e["sig"]).encode()).hexdigest() != e["hash"]:
            return False
        head = e["hash"]
    return True


def rewrite_without(path, out, drop_zone, frac, seed=0):
    """A dishonest coordinator deletes a share of one zone's records and recomputes the chain."""
    rng = random.Random(seed)
    head, kept, dropped = "0" * 64, [], []
    for line in open(path):
        e = json.loads(line)
        rec = json.loads(e["record"])
        if rec["zone"] == f"Z{drop_zone + 1}" and rng.random() < frac:
            dropped.append(rec["seq"])
            continue
        h = hashlib.sha256((head + e["record"] + e["sig"]).encode()).hexdigest()
        kept.append({"i": len(kept), "prev": head, "hash": h, "record": e["record"], "sig": e["sig"]})
        head = h
    with open(out, "w") as f:
        for e in kept:
            f.write(json.dumps(e) + "\n")
    return dropped


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--out", required=True)
    a.add_argument("--rates", default="5,20,50")
    a.add_argument("--payload", type=int, default=160)
    a.add_argument("--duration", type=int, default=60)
    a.add_argument("--outage", default="20,40", help="server down from s1 to s2 during the 20 records/s run")
    a.add_argument("--smoke", action="store_true")
    args = a.parse_args()
    os.makedirs(args.out, exist_ok=True)
    accts = keys(ZONES)
    from eth_account import Account
    server_acct = Account.from_key("0x" + hashlib.sha256(b"ioe-coordinator").hexdigest())
    port = random.Random(os.getpid()).randrange(20000, 50000)
    dur = 15 if args.smoke else args.duration
    rates = [5] if args.smoke else [int(x) for x in args.rates.split(",")]
    results = []

    for rate in rates:
        path = os.path.join(args.out, f"log_r{rate}.jsonl")
        if os.path.exists(path):
            os.remove(path)
        srv = LogServer(path, port, [x.address for x in accts], server_acct)
        srv.serve()
        res, _ = load_run(port, accts, rate, dur, args.payload)
        srv.stop()
        res.update({"system": "signed central log", "rate_tx_s": rate, "payload_bytes": args.payload,
                    "faulty": 0, "chain_verifies": verify_chain(path)})
        results.append(res)
        print(json.dumps(res), flush=True)

    # availability: the single log server is down for a fixed interval
    s1, s2 = [float(x) for x in args.outage.split(",")]
    if args.smoke:
        s1, s2 = 5.0, 10.0
    path = os.path.join(args.out, "log_outage.jsonl")
    if os.path.exists(path):
        os.remove(path)
    box = {"srv": LogServer(path, port, [x.address for x in accts], server_acct)}
    box["srv"].serve()

    def ctl(cmd):
        if cmd == "stop":
            box["srv"].stop()
        else:
            box["srv"].serve()

    res, receipts = load_run(port, accts, 20, dur, args.payload, outage=(s1, s2), server_ctl=ctl)
    box["srv"].stop()
    res.update({"system": "signed central log", "rate_tx_s": 20, "payload_bytes": args.payload, "faulty": 1,
                "outage_s": s2 - s1, "chain_verifies": verify_chain(path)})
    results.append(res)
    print(json.dumps(res), flush=True)

    # dishonest coordinator: delete 10% of one zone's records and recompute the chain
    forged = os.path.join(args.out, "log_outage_rewritten.jsonl")
    dropped = rewrite_without(path, forged, drop_zone=2, frac=0.10)
    kept = {json.loads(json.loads(l)["record"])["seq"] for l in open(forged)}
    # each zone checks only its own receipts against the published log
    noticed = sorted({receipts[s][0] for s in dropped if s in receipts and s not in kept})
    tamper = {"system": "signed central log", "test": "coordinator deletes 10% of one zone's records",
              "records_deleted": len(dropped), "chain_still_verifies": verify_chain(forged),
              "zones_that_can_notice": [f"Z{z + 1}" for z in noticed],
              "other_zones_that_can_notice": 0}
    json.dump(tamper, open(os.path.join(args.out, "tamper.json"), "w"), indent=2)
    print(json.dumps(tamper), flush=True)
    json.dump(results, open(os.path.join(args.out, "baseline_runs.json"), "w"), indent=2)
    print("LEDGER BASELINE DONE", flush=True)


if __name__ == "__main__":
    main()
