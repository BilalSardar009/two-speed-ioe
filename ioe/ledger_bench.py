"""E4: cost of writing agent decision records to a permissioned QBFT ledger (Hyperledger Besu).

Runs N validator processes on one CPU node (localhost), sends signed decision records at a fixed
rate and measures commit latency (send -> first block containing the transaction) and throughput.
A fault run stops floor((N-1)/3) validators to check that the ledger keeps committing.

python -m ioe.ledger_bench --besu "apptainer exec --bind /scratch $SIF /opt/besu/bin/besu" --out RUNS/ledger
"""
import argparse
import hashlib
import json
import os
import random
import shlex
import shutil
import signal
import subprocess
import threading
import time

import requests

CHAIN_ID = 1337


def rpc(port, method, params=None, timeout=5):
    r = requests.post(f"http://127.0.0.1:{port}", json={"jsonrpc": "2.0", "id": 1, "method": method,
                                                         "params": params or []}, timeout=timeout)
    j = r.json()
    if "error" in j:
        raise RuntimeError(f"{method}: {j['error']}")
    return j["result"]


def accounts(n):
    from eth_account import Account
    out = []
    for i in range(n):
        key = "0x" + hashlib.sha256(f"ioe-sender-{i}".encode()).hexdigest()
        out.append(Account.from_key(key))
    return out


class Net:
    def __init__(self, besu, root, n, port_base, block_period):
        self.besu, self.root, self.n, self.pb, self.bp = shlex.split(besu), root, n, port_base, block_period
        self.procs = {}

    def rpc_port(self, i):
        return self.pb + 100 + i

    def p2p_port(self, i):
        return self.pb + i

    def generate(self, senders):
        if os.path.exists(self.root):
            shutil.rmtree(self.root)
        os.makedirs(self.root)
        cfg = {"genesis": {"config": {"chainId": CHAIN_ID, "berlinBlock": 0,
                                      "qbft": {"blockperiodseconds": self.bp, "epochlength": 30000,
                                               "requesttimeoutseconds": max(4, 2 * self.bp)}},
                           "nonce": "0x0", "timestamp": "0x58ee40ba", "gasLimit": "0x1fffffffffffff",
                           "difficulty": "0x1",
                           "mixHash": "0x63746963616c2062797a616e74696e65206661756c7420746f6c6572616e6365",
                           "coinbase": "0x0000000000000000000000000000000000000000",
                           "alloc": {a.address[2:].lower(): {"balance": "0xad78ebc5ac6200000"} for a in senders}},
               "blockchain": {"nodes": {"generate": True, "count": self.n}}}
        cf = os.path.join(self.root, "qbftConfigFile.json")
        json.dump(cfg, open(cf, "w"), indent=1)
        cmd = self.besu + ["operator", "generate-blockchain-config", f"--config-file={cf}",
                           f"--to={os.path.join(self.root, 'net')}", "--private-key-file-name=key"]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
        keys = sorted(os.listdir(os.path.join(self.root, "net", "keys")))
        self.pubs = []
        for i, k in enumerate(keys):
            d = os.path.join(self.root, f"node{i}")
            os.makedirs(d)
            for f in ("key", "key.pub"):
                shutil.copy(os.path.join(self.root, "net", "keys", k, f), os.path.join(d, f))
            self.pubs.append(open(os.path.join(d, "key.pub")).read().strip().replace("0x", ""))

    def start(self, i):
        d = os.path.join(self.root, f"node{i}")
        boot = f"enode://{self.pubs[0]}@127.0.0.1:{self.p2p_port(0)}"
        cmd = self.besu + [f"--data-path={d}", f"--genesis-file={os.path.join(self.root, 'net', 'genesis.json')}",
                           "--p2p-host=127.0.0.1", f"--p2p-port={self.p2p_port(i)}",
                           "--rpc-http-enabled", "--rpc-http-host=127.0.0.1", f"--rpc-http-port={self.rpc_port(i)}",
                           "--rpc-http-api=ETH,NET,QBFT,TXPOOL", "--host-allowlist=*", "--min-gas-price=0",
                           "--logging=INFO", "--metrics-enabled=false"]
        if i > 0:
            cmd.append(f"--bootnodes={boot}")
        log = open(os.path.join(d, "besu.log"), "w")
        env = dict(os.environ, BESU_OPTS=os.environ.get("BESU_OPTS", "-Xmx1g"))
        self.procs[i] = subprocess.Popen(cmd, stdout=log, stderr=subprocess.STDOUT, env=env, start_new_session=True)

    def stop(self, i):
        p = self.procs.pop(i, None)
        if p and p.poll() is None:
            os.killpg(p.pid, signal.SIGTERM)
            try:
                p.wait(20)
            except subprocess.TimeoutExpired:
                os.killpg(p.pid, signal.SIGKILL)

    def stop_all(self):
        for i in list(self.procs):
            self.stop(i)

    def wait_ready(self, timeout=300):
        t0 = time.time()
        while time.time() - t0 < timeout:
            if any(p.poll() is not None for p in self.procs.values()):
                return False
            try:
                peers = [int(rpc(self.rpc_port(i), "net_peerCount"), 16) for i in self.procs]
                b1 = int(rpc(self.rpc_port(0), "eth_blockNumber"), 16)
                if min(peers) >= len(self.procs) - 1 and b1 >= 2:
                    return True
            except Exception:
                pass
            time.sleep(2)
        return False


class BlockWatcher(threading.Thread):
    """Polls new blocks on one node and records when each transaction was first seen committed."""

    def __init__(self, port):
        super().__init__(daemon=True)
        self.port, self.seen, self.blocks, self.stop_flag = port, {}, [], False

    def run(self):
        last = int(rpc(self.port, "eth_blockNumber"), 16)
        while not self.stop_flag:
            try:
                cur = int(rpc(self.port, "eth_blockNumber"), 16)
                for b in range(last + 1, cur + 1):
                    blk = rpc(self.port, "eth_getBlockByNumber", [hex(b), False])
                    now = time.time()
                    self.blocks.append((b, int(blk["timestamp"], 16), len(blk["transactions"]), now))
                    for h in blk["transactions"]:
                        self.seen.setdefault(h.lower(), now)
                last = max(last, cur)
            except Exception:
                pass
            time.sleep(0.05)


def record(i, size):
    base = {"zone": f"Z{i % 5 + 1}", "window": 1519200000 + 60 * i, "verdict": "attack", "model": "gated-llm",
            "evidence_sha256": hashlib.sha256(str(i).encode()).hexdigest()}
    s = json.dumps(base, separators=(",", ":"))
    if size > len(s):
        base["rationale"] = ("flagged share and cross-zone volume agree with a flood; quorum of two zones. " * 20)[:size - len(s) - 16]
        s = json.dumps(base, separators=(",", ":"))
    return s.encode()


def load_run(net, senders, nonces, rate, duration, size, live, out_name, meta):
    from eth_account import Account
    sink = "0x000000000000000000000000000000000000dEaD"
    w = BlockWatcher(net.rpc_port(live[0]))
    w.start()
    sent = {}
    t0 = time.time()
    i = 0
    errors = 0
    while time.time() - t0 < duration:
        target = t0 + i / rate
        dt = target - time.time()
        if dt > 0:
            time.sleep(dt)
        a = senders[i % len(senders)]
        data = record(i, size)
        tx = {"nonce": nonces[a.address], "gasPrice": 0, "gas": 21000 + 16 * len(data) + 2000, "to": sink,
              "value": 0, "data": "0x" + data.hex(), "chainId": CHAIN_ID}
        st = Account.sign_transaction(tx, a.key)
        raw = getattr(st, "raw_transaction", None) or getattr(st, "rawTransaction")
        port = net.rpc_port(live[i % len(live)])
        ts = time.time()
        try:
            h = rpc(port, "eth_sendRawTransaction", ["0x" + bytes(raw).hex()])
            sent[h.lower()] = ts
            nonces[a.address] += 1
        except Exception as e:
            errors += 1
            if errors < 5:
                print("send error:", e, flush=True)
        i += 1
    send_secs = time.time() - t0
    deadline = time.time() + max(60, 10 * net.bp)
    while time.time() < deadline and len([h for h in sent if h in w.seen]) < len(sent):
        time.sleep(0.5)
    w.stop_flag = True
    w.join(5)
    lats = sorted(w.seen[h] - t for h, t in sent.items() if h in w.seen)
    committed = len(lats)
    pct = lambda q: float(lats[min(len(lats) - 1, int(q * len(lats)))]) if lats else None
    bl = [b for b in w.blocks if b[2] > 0] or w.blocks
    periods = [b2[1] - b1[1] for b1, b2 in zip(w.blocks, w.blocks[1:])]
    res = {**meta, "rate_tx_s": rate, "payload_bytes": size, "sent": len(sent), "send_errors": errors,
           "committed": committed, "throughput_tx_s": committed / max(send_secs, 1e-9),
           "lat_p50_s": pct(0.5), "lat_p95_s": pct(0.95), "lat_max_s": pct(1.0),
           "block_period_s": (sum(periods) / len(periods)) if periods else None,
           "tx_per_block_mean": (sum(b[2] for b in bl) / len(bl)) if bl else None}
    json.dump(res, open(out_name, "w"), indent=2)
    print(json.dumps(res), flush=True)
    return res


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--besu", required=True, help="command that runs besu, e.g. 'apptainer exec X.sif /opt/besu/bin/besu'")
    a.add_argument("--out", required=True)
    a.add_argument("--validators", default="4,7,10")
    a.add_argument("--rates", default="5,20,50")
    a.add_argument("--payloads", default="160,640")
    a.add_argument("--duration", type=int, default=60)
    a.add_argument("--block-period", type=int, default=2)
    a.add_argument("--port-base", type=int, default=0)
    a.add_argument("--smoke", action="store_true", help="4 validators, one short run")
    args = a.parse_args()
    os.makedirs(args.out, exist_ok=True)
    ver = subprocess.run(shlex.split(args.besu) + ["--version"], capture_output=True, text=True).stdout.strip()
    print("besu:", ver, flush=True)
    pb = args.port_base or random.Random(os.getpid()).randrange(20000, 50000, 1000)
    vals = [4] if args.smoke else [int(x) for x in args.validators.split(",")]
    rates = [5] if args.smoke else [int(x) for x in args.rates.split(",")]
    sizes = [128] if args.smoke else [int(x) for x in args.payloads.split(",")]
    dur = 20 if args.smoke else args.duration
    senders = accounts(8)
    for n in vals:
        root = os.path.join(args.out, f"net{n}")
        net = Net(args.besu, root, n, pb, args.block_period)
        try:
            net.generate(senders)
            for i in range(n):
                net.start(i)
                time.sleep(1.0)
            if not net.wait_ready():
                print(f"network of {n} validators did not become ready; see {root}/node*/besu.log", flush=True)
                for i in range(min(n, 2)):
                    lp = os.path.join(root, f"node{i}", "besu.log")
                    alive = net.procs.get(i) is not None and net.procs[i].poll() is None
                    print(f"--- node{i} ({'running' if alive else 'exited'}), last log lines:", flush=True)
                    try:
                        lines = open(lp, errors="replace").read().splitlines()
                        keep = [l for l in lines if any(x in l for x in ("ERROR", "WARN", "Exception", "Unknown", "Invalid", "rror"))]
                        print("\n".join((keep or lines)[-15:]), flush=True)
                    except Exception as e:
                        print("  (no log)", e, flush=True)
                    for p_ in (0,):
                        try:
                            print("  peers", rpc(net.rpc_port(i), "net_peerCount"), "block", rpc(net.rpc_port(i), "eth_blockNumber"))
                        except Exception as e:
                            print("  rpc:", type(e).__name__, flush=True)
                continue
            nonces = {s.address: int(rpc(net.rpc_port(0), "eth_getTransactionCount", [s.address, "pending"]), 16)
                      for s in senders}
            live = list(range(n))
            for size in sizes:
                for rate in rates:
                    meta = {"validators": n, "faulty": 0, "besu_version": ver, "block_period_cfg": args.block_period}
                    load_run(net, senders, nonces, rate, dur, size, live,
                             os.path.join(args.out, f"run_n{n}_f0_r{rate}_b{size}.json"), meta)
            f = (n - 1) // 3
            if f and not args.smoke:
                for i in range(n - f, n):
                    net.stop(i)
                live = list(range(n - f))
                time.sleep(3 * args.block_period)
                meta = {"validators": n, "faulty": f, "besu_version": ver, "block_period_cfg": args.block_period}
                load_run(net, senders, nonces, 20, dur, sizes[0], live,
                         os.path.join(args.out, f"run_n{n}_f{f}_r20_b{sizes[0]}.json"), meta)
        finally:
            net.stop_all()
            pb += 1000
    print("LEDGER DONE", flush=True)


if __name__ == "__main__":
    main()
