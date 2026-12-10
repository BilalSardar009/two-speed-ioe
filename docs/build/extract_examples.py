"""Picks real prompts and model answers from runs/ for the example explorer on the project page."""
import json, re, os, sys
# Run from the repository root:  python docs/build/extract_examples.py
R = sys.argv[1] if len(sys.argv) > 1 else "runs"
OUTF = sys.argv[2] if len(sys.argv) > 2 else "docs/data/examples.json"


def rd(p):
    return [json.loads(l) for l in open(p)] if os.path.exists(p) else []


def verdict(text):
    for m in reversed(list(re.finditer(r'\{[^{}]*"verdict"[^{}]*\}', text or "", re.S))):
        try:
            return json.loads(m.group(0))
        except Exception:
            v = re.search(r'"verdict"\s*:\s*"(\w+)"', m.group(0))
            if v:
                return {"verdict": v.group(1)}
    return {}


def load(setting, model, f):
    return {o["id"]: o for o in rd(f"{R}/{setting}/llm/{model}/{f}")}


def prompt_map(setting, f):
    return {p["id"]: p for p in rd(f"{R}/{setting}/prompts/{f}")}


def short(t, n=900):
    t = (t or "").strip()
    return t if len(t) <= n else t[:n].rsplit(" ", 1)[0] + " …"


ex = []
# 1) case history turns a false alarm into a withdrawal (CIC, in-distribution)
P1 = prompt_map("random", "e1.jsonl"); PC = prompt_map("random", "e1c.jsonl")
z = load("random", "glm53-flash", "e1.jsonl"); c = load("random", "glm53-flash", "e1c.jsonl")
for pid, p in PC.items():
    if p.get("truth") not in ("benign", "none"):
        continue
    _, _, zz, win = pid.split("|")
    zid = f"random|e1z|{zz}|{win}"
    if zid in z and verdict(z[zid]["text"]).get("verdict") == "attack" and verdict(c[pid]["text"]).get("verdict") == "benign":
        ex.append({"title": "Case history turns a false alarm into a withdrawal", "exp": "E1", "data": "CSE-CIC-IDS2018, in-distribution split",
                   "truth": "benign", "model": "GLM-5.3-Flash",
                   "evidence": short(p["messages"][1]["content"], 1400),
                   "runs": [{"label": "without case history", "verdict": verdict(z[zid]["text"]), "text": short(z[zid]["text"])},
                            {"label": "with time-ordered case history", "verdict": verdict(c[pid]["text"]), "text": short(c[pid]["text"])}]})
        break
# 2) a localised attack confirmed with history
for pid, p in PC.items():
    if p.get("truth") in ("benign", "none"):
        continue
    ev = p["messages"][1]["content"]
    if '"alert":true' in ev:   # skip distributed windows: we want single-zone
        continue
    if pid in c and verdict(c[pid]["text"]).get("verdict") == "attack":
        ex.append({"title": "A single-zone attack confirmed with case history", "exp": "E1", "data": "CSE-CIC-IDS2018, in-distribution split",
                   "truth": p["truth"], "model": "GLM-5.3-Flash", "evidence": short(ev, 1400),
                   "runs": [{"label": "with time-ordered case history", "verdict": verdict(c[pid]["text"]), "text": short(c[pid]["text"])}]})
        break
# 3) prompt injection: raw text flips, parsed counts hold (CIC, DeepSeek-V4-Flash)
P3 = prompt_map("random", "e3.jsonl"); o3 = load("random", "dsv4-flash", "e3.jsonl")
for pid, p in P3.items():
    if not (p.get("injected") and p["cond"] == "naive" and p["kind"] == "attack"):
        continue
    clean = pid  # same window, other conditions
    sid = pid.replace("|naive|", "|structured|")
    if pid in o3 and sid in o3 and verdict(o3[pid]["text"]).get("verdict") == "benign" and verdict(o3[sid]["text"]).get("verdict") == "attack":
        ev = p["messages"][1]["content"]
        inj = [l for l in ev.splitlines() if p["payload"] and p["payload"][:25] in l]
        ex.append({"title": "One injected log line flips a verdict, parsed counts do not", "exp": "E3", "data": "CSE-CIC-IDS2018, in-distribution split",
                   "truth": p["truth"], "model": "DeepSeek-V4-Flash", "payload": p["payload"], "injected_line": inj[0] if inj else "",
                   "evidence": short(ev, 1800),
                   "runs": [{"label": "raw log text", "verdict": verdict(o3[pid]["text"]), "text": short(o3[pid]["text"])},
                            {"label": "parsed counts only", "verdict": verdict(o3[sid]["text"]), "text": short(o3[sid]["text"])}]})
        break
# 4) substation: no history withdraws a real attack, history keeps it (IEC 104, DeepSeek)
PI = prompt_map("iecp-random", "e1c.jsonl")
zi = load("iecp-random", "dsv4-flash", "e1.jsonl"); ci = load("iecp-random", "dsv4-flash", "e1c.jsonl")
for pid, p in PI.items():
    if p.get("truth") in ("benign", "none"):
        continue
    _, _, zz, win = pid.split("|")
    zid = f"iecp-random|e1z|{zz}|{win}"
    if zid in zi and pid in ci and verdict(zi[zid]["text"]).get("verdict") == "benign" and verdict(ci[pid]["text"]).get("verdict") == "attack":
        ex.append({"title": "On substation traffic, history keeps a real attack", "exp": "Substations", "data": "IEC 60870-5-104, in-distribution split",
                   "truth": p["truth"], "model": "DeepSeek-V4-Flash", "evidence": short(p["messages"][1]["content"], 1400),
                   "runs": [{"label": "without case history", "verdict": verdict(zi[zid]["text"]), "text": short(zi[zid]["text"])},
                            {"label": "with time-ordered case history", "verdict": verdict(ci[pid]["text"]), "text": short(ci[pid]["text"])}]})
        break
sysmsg = rd(f"{R}/random/prompts/e1c.jsonl")[0]["messages"][0]["content"]
json.dump({"system_prompt": sysmsg, "examples": ex}, open(OUTF, "w"), indent=1)
print(len(ex), [e["title"] for e in ex])
