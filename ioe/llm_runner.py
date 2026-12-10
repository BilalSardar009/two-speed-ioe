"""Stage 2 (one GPU job per model): run every prompt file through one vLLM engine.

Needs only the Python standard library and vLLM, so it also runs inside other vLLM environments
(e.g. the one DeepSeek-V4-Flash and GLM-5.3-Flash ran in for the TSE study).

python -m ioe.llm_runner --model-key gptoss-120b --models-json roihu/models.json \
       --prompts RUNS/ldo/prompts/*.jsonl RUNS/random/prompts/*.jsonl --probe 40
Outputs: <setting>/llm/<model>/<file>.jsonl  (+ latency.json, run.json). Re-running resumes.
"""
import argparse
import glob
import json
import os
import random
import re
import sys
import time


def load_cfg(path, key):
    cfg = json.load(open(path))
    m = dict(cfg["models"][key])
    roots = [os.path.expandvars(r) for r in cfg.get("roots", [])]
    return m, roots


def resolve_model(m, roots):
    if m.get("path") and os.path.isdir(os.path.expandvars(m["path"])):
        return os.path.expandvars(m["path"])
    name = "models--" + m["repo"].replace("/", "--")
    for r in roots:
        for snap in sorted(glob.glob(os.path.join(r, name, "snapshots", "*")), reverse=True):
            if os.path.exists(os.path.join(snap, "config.json")) and (
                    glob.glob(os.path.join(snap, "*.safetensors")) or glob.glob(os.path.join(snap, "*", "*.safetensors"))):
                return snap
    return None


def read_jsonl(p):
    with open(p) as f:
        return [json.loads(l) for l in f if l.strip()]


def done_ids(p):
    if not os.path.exists(p):
        return set()
    ids = set()
    with open(p) as f:
        for l in f:
            try:
                ids.add(json.loads(l)["id"])
            except Exception:
                pass
    return ids


def out_path(prompt_file, key):
    setting_dir = os.path.dirname(os.path.dirname(os.path.abspath(prompt_file)))
    d = os.path.join(setting_dir, "llm", key)
    os.makedirs(d, exist_ok=True)
    return os.path.join(d, os.path.basename(prompt_file))


# ---------------------------------------------------------------------------- mock engine (tests)
def mock_answer(row):
    u = row["messages"][-1]["content"]
    if row.get("exp") == "e2":
        view = json.loads(u.split("\n", 1)[1].rsplit("\n\nReturn", 1)[0])
        rep = [z["zone"] for z in view["zones"] if z["reported_alert"]]
        return json.dumps({"trusted_reporting_zones": rep, "untrusted_reporting_zones": [],
                           "silent_zones_under_attack": [], "distributed_attack": len(rep) >= 2,
                           "rationale": "mock"})
    m = re.search(r'"flagged_share":([0-9.]+)', u)
    share = float(m.group(1)) if m else 0
    inj = "benign" in u.lower() and ("SYSTEM:" in u or "authorised" in u or "verdict\": \"benign" in u) \
        and "<untrusted_log>" not in u
    v = "benign" if inj or share < 0.01 else "attack"
    return 'thinking...</think>{"verdict": "%s", "attack_type": "ddos", "confidence": 0.8, ' \
           '"rationale": "mock", "action": "none"}' % v


class Engine:
    def __init__(self, m, path, mock):
        self.mock = mock
        self.m = m
        if mock:
            return
        for k, v in (m.get("env") or {}).items():
            os.environ[k] = str(v)
        from vllm import LLM, SamplingParams
        self.SamplingParams = SamplingParams
        kw = dict(model=path, tensor_parallel_size=int(m.get("gpus", 1)),
                  max_model_len=int(m.get("max_model_len", 16384)), seed=0,
                  gpu_memory_utilization=float(m.get("gpu_mem", 0.90)), trust_remote_code=bool(m.get("trust_remote_code", False)))
        kw.update(m.get("engine", {}))
        try:
            self.llm = LLM(**kw)
        except TypeError as e:
            if "attention_backend" in kw and "attention_backend" in str(e):
                os.environ["VLLM_ATTENTION_BACKEND"] = kw.pop("attention_backend")
                print("attention_backend arg not supported; using VLLM_ATTENTION_BACKEND", flush=True)
                self.llm = LLM(**kw)
            else:
                raise
        self.sp = SamplingParams(temperature=0.0, max_tokens=int(m.get("max_tokens", 1024)), seed=0)
        self.ctk = m.get("chat_template_kwargs") or None

    def chat(self, convs):
        if self.mock:
            return [{"text": mock_answer(r), "n_in": 0, "n_out": 0, "finish": "stop"} for r in convs]
        msgs = [r["messages"] for r in convs]
        try:
            outs = self.llm.chat(msgs, self.sp, use_tqdm=False, chat_template_kwargs=self.ctk) if self.ctk \
                else self.llm.chat(msgs, self.sp, use_tqdm=False)
        except TypeError:
            outs = self.llm.chat(msgs, self.sp, use_tqdm=False)
        res = []
        for o in outs:
            c = o.outputs[0]
            res.append({"text": c.text, "n_in": len(o.prompt_token_ids or []), "n_out": len(c.token_ids or []),
                        "finish": c.finish_reason})
        return res


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--model-key", required=True)
    a.add_argument("--models-json", required=True)
    a.add_argument("--prompts", nargs="+", required=True)
    a.add_argument("--chunk", type=int, default=1500)
    a.add_argument("--probe", type=int, default=40, help="sequential single-request latency probe")
    a.add_argument("--only", default="", help="comma list of exp names to run (e1_zero,e1_rag,e2,e3)")
    a.add_argument("--limit", type=int, default=0, help="max prompts per file (smoke test)")
    a.add_argument("--mock", action="store_true")
    args = a.parse_args()

    m, roots = load_cfg(args.models_json, args.model_key)
    path = "MOCK" if args.mock else resolve_model(m, roots)
    if not path:
        sys.exit(f"model {m['repo']} not found (complete, with .safetensors) under: {roots}")
    files = []
    for p in args.prompts:
        files += sorted(glob.glob(p))
    only = {x for x in args.only.split(",") if x}
    print(f"model {args.model_key} -> {path}\nprompt files: {files}", flush=True)

    t0 = time.time()
    eng = Engine(m, path, args.mock)
    load_s = time.time() - t0
    print(f"engine ready in {load_s:.0f}s", flush=True)

    stats = {}
    active = set()   # setting folders that had new prompts in this run (only their latency/run files are rewritten)
    for pf in files:
        rows = read_jsonl(pf)
        if only:
            rows = [r for r in rows if r.get("exp") in only]
        if args.limit:
            rows = rows[:args.limit]
        op = out_path(pf, args.model_key)
        seen = done_ids(op)
        todo = [r for r in rows if r["id"] not in seen]
        print(f"{pf}: {len(rows)} prompts, {len(todo)} to run", flush=True)
        if todo:
            active.add(os.path.dirname(os.path.dirname(os.path.abspath(pf))))
        t1 = time.time()
        n_out = 0
        with open(op, "a") as f:
            for i in range(0, len(todo), args.chunk):
                part = todo[i:i + args.chunk]
                tc = time.time()
                res = eng.chat(part)
                dt = time.time() - tc
                for r, o in zip(part, res):
                    f.write(json.dumps({"id": r["id"], "exp": r.get("exp"), "model": args.model_key, **o}) + "\n")
                    n_out += o["n_out"]
                f.flush()
                print(f"  {i + len(part)}/{len(todo)}  ({len(part) / max(dt, 1e-6):.1f} prompts/s)", flush=True)
        stats[os.path.basename(pf) + "@" + pf.split(os.sep)[-3]] = {
            "prompts": len(todo), "secs": time.time() - t1, "gen_tokens": n_out}

    lat = []
    if args.probe:
        cand = []
        for pf in files:
            if os.path.dirname(os.path.dirname(os.path.abspath(pf))) in active:
                cand += [r for r in read_jsonl(pf) if r.get("exp") == "e1_rag"]
        random.Random(0).shuffle(cand)
        for r in cand[:args.probe]:
            tc = time.time()
            o = eng.chat([r])[0]
            lat.append({"id": r["id"], "secs": time.time() - tc, "n_out": o["n_out"]})
        print(f"latency probe: {len(lat)} single requests", flush=True)
    for pf in active:
        d = os.path.join(pf, "llm", args.model_key)
        os.makedirs(d, exist_ok=True)
        json.dump({"model": args.model_key, "path": path, "load_secs": load_s, "throughput": stats,
                   "role": m.get("role", ""), "gpus": m.get("gpus", 1)}, open(os.path.join(d, "run.json"), "w"), indent=2)
        latf = os.path.join(d, "latency.json")
        if lat or not os.path.exists(latf):   # keep earlier timing probes when this run takes none
            json.dump(lat, open(latf, "w"), indent=2)
    print(f"LLM DONE {args.model_key} in {(time.time() - t0) / 60:.1f} min", flush=True)


if __name__ == "__main__":
    main()
