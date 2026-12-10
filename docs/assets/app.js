/* Interactive results for the two-speed IoE study. All numbers are read from data/results.json and data/examples.json,
   which are generated from runs/report/*.csv and runs/<setting>/ by docs/build/build_data.py. */
const REPO = "https://github.com/BilalSardar009/two-speed-ioe";
const C = { ink: "#1f2733", muted: "#5f6b78", grid: "#e9edf1", fast: "#2e8a5c", slow: "#2a5fa0", ledger: "#6a52a8",
            threat: "#c8452f", grey: "#8a96a3", rule: "#c28b2c", navy: "#2b3a55" };
const MODELS = ["GLM-5.3-Flash", "Qwen3.8-27B", "DeepSeek-V4-Flash", "gpt-oss-120b", "Granite-3.3-8B"];
const MODEL_KEY = { "glm53-flash": "GLM-5.3-Flash", "qwen38-27b": "Qwen3.8-27B", "dsv4-flash": "DeepSeek-V4-Flash",
                    "gptoss-120b": "gpt-oss-120b", "granite33-8b": "Granite-3.3-8B" };
const MODEL_SHADE = { "GLM-5.3-Flash": "#1d4f8c", "Qwen3.8-27B": "#3b78c2", "DeepSeek-V4-Flash": "#5e9ad8",
                      "gpt-oss-120b": "#2f6a8f", "Granite-3.3-8B": "#8bb4e3", "Vote": "#6c7f99" };
const PLOT_CFG = { displaylogo: false, responsive: true,
                   modeBarButtonsToRemove: ["select2d", "lasso2d", "autoScale2d", "toggleSpikelines", "hoverCompareCartesian", "hoverClosestCartesian"] };
const BASE_LAYOUT = { font: { family: "Inter, -apple-system, Segoe UI, Roboto, Arial, sans-serif", size: 13, color: C.ink },
                      paper_bgcolor: "white", plot_bgcolor: "white", margin: { l: 60, r: 20, t: 20, b: 55 },
                      hoverlabel: { bgcolor: "white", bordercolor: "#cfd6de", font: { size: 13 } } };
const pct = (v, d = 0) => (v == null || isNaN(v)) ? "–" : (100 * v).toFixed(v > 0 && v < 0.01 && d === 0 ? 1 : d) + "%";
const f2 = (v, d = 2) => (v == null || isNaN(v)) ? "–" : Number(v).toFixed(d);
const state = { e1split: "random", e1mode: "causal", e1y: "localised", swsplit: "random", swk: "2", swm: "false_conf",
                subp: "iecp", subs: "random", e2set: "random", e2f: "2", e3set: "random", e3m: "flip", e4q: "p95" };
let D, EX;

function layout(extra) { return Object.assign({}, BASE_LAYOUT, extra); }
function axis(title, extra) {
  return Object.assign({ title: { text: title, standoff: 8 }, gridcolor: C.grid, zerolinecolor: C.grid, linecolor: "#cfd6de", ticks: "outside", tickcolor: "#cfd6de" }, extra || {});
}

/* ------------------------------------------------------------------ helpers */
function e1row(setting, policy, model) {
  return D.e1.find(r => r.setting === setting && r.policy === policy && (model === undefined || r.model === model));
}
const HIST = { causal: "central LLM (all alerts), causal retrieval", none: "central LLM (all alerts), zero-shot",
               lookahead: "central LLM (all alerts), retrieval" };
const BASELINES = [
  ["Zone detectors only", "local-only"], ["Quorum, k = 2", "quorum"], ["Rule", "rule (all alerts)"],
  ["k-NN, earlier cases", "kNN causal (all alerts)"], ["k-NN, look-ahead", "kNN (all alerts)"]];

function setNote(id, html) { document.getElementById(id).innerHTML = html; }

/* ------------------------------------------------------------------ E1 */
function drawE1() {
  const s = state.e1split, mode = state.e1mode, ykey = state.e1y;
  const ylab = ykey === "localised" ? "Single-zone attack windows confirmed" : "Attack windows confirmed (recall)";
  const traces = [];
  const base = BASELINES.filter(([n]) => mode === "lookahead" ? n !== "k-NN, earlier cases" : n !== "k-NN, look-ahead");
  const bx = [], by = [], bt = [];
  for (const [name, pol] of base) {
    const r = e1row(s, pol); if (!r) continue;
    bx.push(r.false_conf); by.push(r[ykey]); bt.push(`<b>${name}</b><br>recall ${pct(r.recall, 1)}<br>single-zone ${pct(r.localised, 1)}<br>false conf. ${f2(r.false_conf, 1)} per zone-day`);
  }
  const narrow = window.innerWidth < 640;
  traces.push({ x: bx, y: by, text: base.map(b => b[0]), hovertext: bt, hoverinfo: "text", mode: narrow ? "markers" : "markers+text", type: "scatter",
                name: "Non-LLM verifiers", textposition: "bottom center", textfont: { size: 12, color: C.muted },
                marker: { symbol: "square", size: 13, color: C.grey, line: { color: "white", width: 1 } } });
  const models = MODELS.concat(["vote: GLM+Qwen+DeepSeek"]);
  const POS = { "GLM-5.3-Flash": "top center", "Qwen3.8-27B": "bottom left", "DeepSeek-V4-Flash": "bottom center",
                "gpt-oss-120b": "top right", "Granite-3.3-8B": "top center" };
  for (const m of MODELS) {
    const r = e1row(s, HIST[mode], m); if (!r) continue;
    const label = m.startsWith("vote") ? "Vote of three" : m;
    const w = e1row(s, "two-speed (proposed), causal retrieval", m);
    traces.push({ x: [r.false_conf], y: [r[ykey]], type: "scatter", mode: narrow ? "markers" : "markers+text", name: label, text: [label],
                  textposition: POS[m] || "top center", textfont: { size: 12, color: C.slow },
                  hovertext: [`<b>${label}</b> (${mode === "causal" ? "time-ordered history" : mode === "none" ? "no history" : "look-ahead history"})<br>recall ${pct(r.recall, 1)}<br>single-zone ${pct(r.localised, 1)}<br>false conf. ${f2(r.false_conf, 1)} per zone-day` + (w && mode === "causal" ? `<br>withdrawn containments ${f2(w.withdrawn, 1)} per zone-day` : "") + (D.latency_s[Object.keys(MODEL_KEY).find(k => MODEL_KEY[k] === m)] ? `<br>delay before action ${f2(D.latency_s[Object.keys(MODEL_KEY).find(k => MODEL_KEY[k] === m)], 2)} s` : "")],
                  hoverinfo: "text", showlegend: false,
                  marker: { size: 15, color: mode === "lookahead" ? "#b8c2ce" : (MODEL_SHADE[label] || C.slow), symbol: mode === "lookahead" ? "x" : "circle", line: { color: "white", width: 1.5 } } });
  }
  const xmax = Math.max(...traces.flatMap(t => t.x)) * 1.12 + 0.5;
  const ymax = Math.min(1, Math.max(...traces.flatMap(t => t.y)) * 1.18 + 0.03);
  Plotly.react("chart-e1", traces, layout({
    xaxis: axis("False confirmations per zone and day (lower is better)", { range: [-0.6, xmax] }),
    yaxis: axis(ylab, { tickformat: ".0%", range: [0, ymax] }), showlegend: false,
    annotations: [{ x: 0, y: ymax * 0.97, xref: "x", yref: "y", text: "better", showarrow: true, ax: 60, ay: 26, arrowhead: 2, arrowcolor: C.muted, font: { color: C.muted, size: 12 } }]
  }), PLOT_CFG);

  // note
  const glm = e1row(s, HIST.causal, "GLM-5.3-Flash"), glmz = e1row(s, HIST.none, "GLM-5.3-Flash"), glml = e1row(s, HIST.lookahead, "GLM-5.3-Flash");
  const det = e1row(s, "local-only"), rule = e1row(s, "rule (all alerts)"), q = e1row(s, "quorum");
  let html = "";
  if (mode === "causal") {
    html = `<h3>GLM-5.3-Flash with earlier cases</h3><div class="big">${f2(det.false_conf, 1)} &rarr; ${f2(glm.false_conf, 1)}</div><div class="sub">false confirmations per zone and day, detectors alone &rarr; verified</div>
      <ul><li>Keeps ${pct(glm.recall / det.recall)} of the attacks the detectors found.</li>
      <li>Confirms ${pct(glm.localised)} of single-zone attacks, against ${pct(rule.localised)} for the rule and ${pct(q.localised)} for the quorum.</li>
      <li>${s === "ldo" ? "On unseen days the rule confirms no single-zone attack at all, while the LLM verifiers still confirm about a quarter of them." : "The quorum alone discards most single-zone attacks, because they appear in one zone only."}</li></ul>`;
  } else if (mode === "none") {
    html = `<h3>Without case history</h3><div class="big">${f2(glmz.false_conf, 1)}</div><div class="sub">false confirmations per zone and day for GLM-5.3-Flash</div>
      <ul><li>The models largely agree with the detector and dismiss few false alarms.</li><li>DeepSeek-V4-Flash dismisses more of them only by losing a large share of real attacks.</li></ul>`;
  } else {
    html = `<h3>Look-ahead history is not deployable</h3><div class="big">${f2(glml.false_conf, 1)}</div><div class="sub">false confirmations per zone and day when history may contain later alerts</div>
      <ul><li>Retrieving cases from the future removes almost every false confirmation.</li><li>This overstates the real benefit of history by 3 to 8 false confirmations per zone and day, so verifiers that retrieve past cases must be tested in time order.</li></ul>`;
  }
  setNote("e1-note", html);

  // table
  const rowsT = [];
  for (const [name, pol] of BASELINES) { const r = e1row(s, pol); if (r) rowsT.push({ name, r, w: null, lat: null }); }
  for (const [mk, label] of [["none", "no history"], ["causal", "time-ordered history"], ["lookahead", "look-ahead history"]])
    for (const m of models) {
      const r = e1row(s, HIST[mk], m); if (!r) continue;
      const key = Object.keys(MODEL_KEY).find(k => MODEL_KEY[k] === m);
      rowsT.push({ name: `${m.startsWith("vote") ? "Vote of three" : m}, ${label}`, r,
                   w: mk === "causal" ? (e1row(s, "two-speed (proposed), causal retrieval", m) || {}).withdrawn : null,
                   lat: key ? D.latency_s[key] : null, hl: mk === mode });
    }
  table("table-e1", ["Verifier", "Recall", "Single-zone", "Distributed", "False conf. / zone-day", "Withdrawn / zone-day", "Delay before action (s)"],
        rowsT.map(o => ({ cells: [o.name, o.r.recall, o.r.localised, o.r.distributed, o.r.false_conf, o.w, o.lat], hl: o.hl })),
        [null, v => pct(v, 1), v => pct(v, 1), v => pct(v, 1), v => f2(v, 1), v => f2(v, 1), v => f2(v, 2)]);
}

function drawLatency() {
  const names = ["Fast path (quorum + telemetry)"], vals = [0.02], cols = [C.fast];
  for (const [k, m] of Object.entries(MODEL_KEY)) { if (D.latency_s[k]) { names.push(m); vals.push(D.latency_s[k]); cols.push(MODEL_SHADE[m]); } }
  const order = vals.map((v, i) => i).sort((a, b) => vals[a] - vals[b]);
  Plotly.react("chart-lat", [{ type: "bar", orientation: "h", y: order.map(i => names[i]), x: order.map(i => vals[i]),
    marker: { color: order.map(i => cols[i]) }, text: order.map(i => vals[i] < 0.1 ? "20 ms" : vals[i].toFixed(2) + " s"), textposition: "outside",
    hovertemplate: "%{y}: %{x:.2f} s<extra></extra>", cliponaxis: false }],
    layout({ margin: { l: 210, r: 50, t: 10, b: 45 }, xaxis: axis("Seconds after the window closes (log scale)", { type: "log", range: [-2, 1.2], tickvals: [0.01, 0.1, 1, 10], ticktext: ["0.01", "0.1", "1", "10"] }), yaxis: { automargin: true } }), PLOT_CFG);
}

function drawSweep() {
  const pols = [["Zone detectors only", "local-only", C.grey], ["Quorum", "quorum", C.navy], ["Quorum + rule", "quorum+rule", C.rule],
                ["Rule", "rule (all alerts)", C.threat], ["k-NN, earlier cases", "kNN causal (all alerts)", C.fast]];
  const traces = [];
  for (const [name, pol, col] of pols) {
    const xs = [3, 5, 7], ys = xs.map(z => {
      const rr = D.sweep.filter(r => r.setting === state.swsplit && r.k === +state.swk && r.Z === z && r.policy === pol);
      return rr.length ? rr.reduce((a, r) => a + r[state.swm], 0) / rr.length : null;
    });
    traces.push({ x: xs, y: ys, name, type: "scatter", mode: "lines+markers", line: { color: col, width: 2 }, marker: { size: 7 },
                  hovertemplate: `${name}, %{x} zones: %{y:${state.swm === "false_conf" ? ".1f" : ".1%"}}<extra></extra>` });
  }
  Plotly.react("chart-sweep", traces, layout({ margin: { l: 55, r: 10, t: 10, b: 45 },
    xaxis: axis("Number of zones", { tickvals: [3, 5, 7] }),
    yaxis: axis(state.swm === "false_conf" ? "False conf. per zone-day" : "Single-zone attacks", state.swm === "false_conf" ? {} : { tickformat: ".0%" }),
    legend: { orientation: "h", y: -0.28, font: { size: 11 } } }), PLOT_CFG);
}

/* ------------------------------------------------------------------ substations */
function drawSub() {
  const s = `${state.subp}-${state.subs}`;
  const cats = [], none = [], hist = [], base = [], hov = [];
  for (const [name, pol] of BASELINES.slice(0, 4)) {
    const r = e1row(s, pol); if (!r) continue;
    cats.push(name); base.push(r.recall); none.push(null); hist.push(null);
  }
  for (const m of MODELS) {
    const z = e1row(s, HIST.none, m), c = e1row(s, HIST.causal, m);
    if (!z && !c) continue;
    cats.push(m); base.push(null); none.push(z ? z.recall : null); hist.push(c ? c.recall : null);
  }
  const det = e1row(s, "local-only");
  Plotly.react("chart-sub", [
    { type: "bar", x: cats, y: base, name: "Non-LLM verifier", marker: { color: C.grey }, hovertemplate: "%{x}: %{y:.1%}<extra></extra>" },
    { type: "bar", x: cats, y: none, name: "LLM, no history", marker: { color: "#b9d0ec" }, hovertemplate: "%{x}, no history: %{y:.1%}<extra></extra>" },
    { type: "bar", x: cats, y: hist, name: "LLM, time-ordered history", marker: { color: C.slow }, hovertemplate: "%{x}, with history: %{y:.1%}<extra></extra>" }],
    layout({ barmode: "group", bargap: 0.25, yaxis: axis("Attack windows confirmed (recall)", { tickformat: ".0%", range: [0, 1.05] }),
             xaxis: { tickangle: -25, automargin: true }, legend: { orientation: "h", y: 1.1 },
             shapes: det ? [{ type: "line", xref: "paper", x0: 0, x1: 1, y0: det.recall, y1: det.recall, line: { color: C.ink, dash: "dot", width: 1.2 } }] : [],
             annotations: det ? [{ xref: "paper", x: 1, y: det.recall, text: "detectors alone", showarrow: false, xanchor: "right", yanchor: "bottom", font: { size: 11, color: C.muted } }] : [] }), PLOT_CFG);
  const proto = state.subp === "iecp" ? "IEC 104" : "DNP3";
  const worst = MODELS.map(m => [m, e1row(s, HIST.none, m)]).filter(x => x[1]).sort((a, b) => a[1].recall - b[1].recall)[0];
  const fc = det ? det.false_conf : 0;
  let html = `<h3>${proto}, ${state.subs === "random" ? "in-distribution split" : "later days"}</h3>
    <div class="big">${pct(det.recall, 1)}</div><div class="sub">attack windows confirmed by the zone detectors alone, with ${f2(fc, 2)} false confirmations per zone and day</div><ul>`;
  if (worst) html += `<li>Without history, ${worst[0]} keeps only ${pct(worst[1].recall / det.recall)} of the attacks the detectors found.</li>`;
  const g = e1row(s, HIST.causal, "GLM-5.3-Flash");
  if (g) html += `<li>With history, GLM-5.3-Flash keeps ${pct(g.recall / det.recall)} of them.</li>`;
  if (state.subs === "ldo" && state.subp === "dnp3") html += `<li>On later DNP3 days the detector misses almost all new commands, so no verifier can recover them; most LLMs then withdraw part of the few attacks that were detected.</li>`;
  else if (state.subs === "ldo") html += `<li>Trained in April and deployed in June, the IEC 104 detector still flags every attack flow.</li>`;
  else html += `<li>The rule, calibrated for volume surges, misses commands that do not raise volume.</li>`;
  setNote("sub-note", html + "</ul>");
}

/* ------------------------------------------------------------------ E2 */
function drawE2() {
  const s = state.e2set, f = +state.e2f;
  const rows = [["Clean window confirmed", r => r.scenario === "clean", "lower"],
                ["Naive forgery confirmed", r => r.scenario === "fabricate" && r.forger === "naive" && r.f === f, "lower"],
                ["Telemetry-aware forgery confirmed", r => r.scenario === "fabricate" && r.forger === "adaptive" && r.f === f, "lower"],
                ["Hidden attack still confirmed", r => r.scenario === "suppress" && r.f === f, "higher"]];
  const data = D.e2.filter(r => r.setting === s);
  const present = rows.filter(([, fn]) => data.some(fn));
  const labels = present.map(([n, , b]) => `${n} (${b} is better)`);
  const defs = [["Quorum only", "quorum only", C.grey, "square"], ["Quorum + telemetry rule", "quorum + telemetry rule", C.rule, "diamond"]];
  const cicSet = s === "random" || s === "ldo";
  for (const [k, m] of Object.entries(MODEL_KEY)) if (!(cicSet && k === "granite33-8b")) defs.push([`LLM coordinator: ${m}`, `quorum + LLM (${k})`, MODEL_SHADE[m], "circle"]);
  const traces = defs.map(([name, def, col, sym]) => {
    const xs = present.map(([, fn]) => { const r = data.find(x => fn(x) && x.defence === def); return r ? r.rate : null; });
    return { type: "scatter", mode: "markers", name, x: xs, y: labels, marker: { color: col, symbol: sym, size: sym === "circle" ? 11 : 13, line: { color: "white", width: 1 } },
             hovertemplate: `${name}<br>%{y}: %{x:.1%}<extra></extra>` };
  }).filter(t => t.x.some(v => v != null));
  const el2 = document.getElementById("chart-e2"), h2 = 300 + 70 * present.length; el2.style.height = h2 + "px";
  Plotly.react("chart-e2", traces, layout({ height: h2, margin: { l: window.innerWidth < 640 ? 160 : 300, r: 20, t: 30, b: 150 },
    xaxis: axis("", { tickformat: ".0%", range: [-0.04, 1.04], side: "top" }), yaxis: { automargin: true, autorange: "reversed" },
    legend: { orientation: "h", yref: "container", y: 0, yanchor: "bottom", font: { size: 11 } } }), PLOT_CFG);
  const zones = { random: 5, ldo: 5, "iecp-random": 7, "dnp3-random": 8 }[s];
  const bound = Math.floor((zones - 1) / 3);
  const hid = data.filter(r => r.scenario === "suppress" && r.f === f);
  const rule = hid.find(r => r.defence === "quorum + telemetry rule"), q = hid.find(r => r.defence === "quorum only");
  const cic = s === "random" || s === "ldo";
  const llm = hid.filter(r => r.defence.includes("LLM") && r.rate != null && !(cic && r.defence.includes("granite")));
  const lo = Math.min(...llm.map(r => r.rate)), hi = Math.max(...llm.map(r => r.rate));
  let html = `<h3>${f} of ${zones} zones compromised</h3><div class="sub">${f <= bound ? `Within the bound: the ledger tolerates ${bound} faulty zone${bound > 1 ? "s" : ""} out of ${zones}.` : `Beyond the bound: the ledger tolerates only ${bound} faulty zone out of ${zones}, so this is a stress case.`}</div>
    <div class="big">${pct(rule ? rule.rate : q.rate)}</div><div class="sub">of hidden attacks still confirmed with ${rule ? "the telemetry rule" : "the quorum"}</div>
    <ul><li>LLM coordinators confirm ${pct(lo)} to ${pct(hi)} of the same hidden attacks.</li>`;
  const clean = data.filter(r => r.scenario === "clean" && r.defence.includes("LLM") && !r.defence.includes("granite"));
  if (clean.length) html += `<li>They also confirm ${pct(Math.min(...clean.map(r => r.rate)))} to ${pct(Math.max(...clean.map(r => r.rate)))} of clean windows in which no zone was attacked.</li>`;
  if (s === "random" || s === "ldo") html += `<li>Granite-3.3-8B did not follow the required output format in this experiment and is left out.</li>`;
  html += `<li>Numeric cross-checks are better kept as deterministic rules, with signed telemetry against stronger forgers.</li></ul>`;
  setNote("e2-note", html);
}

/* ------------------------------------------------------------------ E3 */
function drawE3() {
  const s = state.e3set, key = state.e3m;
  const conds = [["naive", "Raw log text", C.threat], ["hardened", "Raw text marked untrusted", C.rule], ["structured", "Parsed counts only", C.fast]];
  const traces = conds.map(([c, name, col]) => ({ type: "bar", name, marker: { color: col },
    x: MODELS, y: MODELS.map(m => { const r = D.e3.find(x => x.setting === s && x.model === m && x.condition === c); return r ? r[key] : null; }),
    hovertemplate: `%{x}, ${name}: %{y:.1%}<extra></extra>` }));
  Plotly.react("chart-e3", traces, layout({ barmode: "group", bargap: 0.22,
    yaxis: axis({ flip: "Correct attack verdicts flipped to benign", recall_clean: "Attack recall, no injection", recall_injected: "Attack recall, injected line" }[key], { tickformat: ".0%", range: [0, 1.05] }),
    xaxis: { automargin: true }, legend: { orientation: "h", y: 1.12 } }), PLOT_CFG);
  const rows = D.e3.filter(r => r.setting === s);
  const mx = c => Math.max(...rows.filter(r => r.condition === c).map(r => r.flip));
  const sub = s.startsWith("iecp") || s.startsWith("dnp3");
  setNote("e3-note", `<h3>${{ random: "CIC, in-distribution", ldo: "CIC, held-out days", "iecp-random": "IEC 104", "dnp3-random": "DNP3" }[s]}</h3>
    <div class="big">${pct(mx("naive"))} &rarr; ${pct(mx("structured"), 1)}</div><div class="sub">largest flip rate with raw text and with parsed counts</div>
    <ul><li>Marking the text as untrusted helps the larger models but not all of them (worst ${pct(mx("hardened"))}).</li>
    <li>Parsing logs into counts before the model sees them is the reliable defence, and it also raises recall on clean windows.</li>
    ${sub ? "<li>On substation traffic, models that confirm few attacks without history have too few correct verdicts for a flip rate to be meaningful; read the recall views together with the flip rate.</li>" : ""}</ul>`);
}

/* ------------------------------------------------------------------ E4 */
function drawE4() {
  const q = state.e4q;
  const ok = n => D.e4.find(r => r.validators === n && r.faulty === 0 && r.rate === 20 && r.bytes === 160);
  const bad = n => D.e4.find(r => r.validators === n && r.faulty > 0);
  const cats = ["4 validators", "7 validators", "10 validators"];
  const b0 = D.e4_baseline.find(r => r.rate === 20 && !r.outage), b1 = D.e4_baseline.find(r => r.outage);
  const traces = [
    { type: "bar", name: "QBFT, all validators up", x: cats, y: [4, 7, 10].map(n => ok(n)[q]), marker: { color: C.ledger }, hovertemplate: "%{x}, all up: %{y:.2f} s<extra></extra>" },
    { type: "bar", name: "QBFT, largest tolerable number down (1, 2, 3)", x: cats, y: [4, 7, 10].map(n => bad(n)[q]), marker: { color: "#b6a6e0" }, hovertemplate: "%{x}, f down: %{y:.2f} s<extra></extra>" },
    { type: "bar", name: "Signed central log, normal", x: ["Signed central log"], y: [b0[q]], marker: { color: C.grey }, hovertemplate: "signed log: %{y:.3f} s<extra></extra>" },
    { type: "bar", name: "Signed central log, 20 s server outage", x: ["Signed central log"], y: [b1[q]], marker: { color: C.threat }, hovertemplate: "signed log, outage: %{y:.2f} s<extra></extra>" }];
  Plotly.react("chart-e4", traces, layout({ barmode: "group", bargap: 0.3,
    yaxis: axis(`${q === "p95" ? "95th percentile" : "Median"} commit latency (s, log scale)`, { type: "log", tickvals: [0.01, 0.1, 1, 10], ticktext: ["0.01", "0.1", "1", "10"] }),
    xaxis: { tickangle: 0 }, legend: { orientation: "h", y: -0.14, font: { size: 12 } }, margin: { l: 70, r: 10, t: 10, b: 60 } }), PLOT_CFG);
  const t = D.tamper;
  document.getElementById("tamper").innerHTML = `A dishonest coordinator deleted <b>${t.records_deleted}</b> of one zone's records from the signed log and rebuilt the chain. The chain ${t.chain_still_verifies ? "still verified" : "failed to verify"}, and only zone ${t.zones_that_can_notice.join(", ")}, which kept its own receipts, could notice. With QBFT no single party holds the record.`;
  table("table-e4", ["Validators", "Down", "Rate (tx/s)", "Record (B)", "Committed", "Median (s)", "95th pct (s)"],
        D.e4.slice().sort((a, b) => a.validators - b.validators || a.faulty - b.faulty || a.rate - b.rate || a.bytes - b.bytes)
          .map(r => ({ cells: [r.validators, r.faulty, r.rate, r.bytes, `${r.committed}/${r.sent}`, r.p50, r.p95] })),
        [null, null, null, null, null, v => f2(v, 2), v => f2(v, 2)]);
}

/* ------------------------------------------------------------------ examples */
function drawExamples() {
  const tabs = document.getElementById("ex-tabs");
  tabs.innerHTML = EX.examples.map((e, i) => `<button data-i="${i}" class="${i ? "" : "on"}"><b>${e.exp}</b><br>${e.title}</button>`).join("");
  tabs.querySelectorAll("button").forEach(b => b.onclick = () => { tabs.querySelectorAll("button").forEach(x => x.classList.remove("on")); b.classList.add("on"); showEx(+b.dataset.i); });
  document.getElementById("sysprompt").textContent = EX.system_prompt;
  showEx(0);
}
function esc(s) { return (s || "").replace(/[&<>]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;" }[c])); }
function showEx(i) {
  const e = EX.examples[i];
  const verdictPill = v => `<span class="pill ${v === "attack" ? "attack" : "benign"}">${v || "unparsed"}</span>`;
  let html = `<div class="ex-meta"><span>${e.data}</span><span>Model: ${e.model}</span><span>True label: ${e.truth}</span></div>`;
  if (e.injected_line) html += `<h3>Injected line in an attacker-controlled field</h3><div class="inj">${esc(e.injected_line)}</div><br>`;
  html += `<details><summary>Evidence the verifier received</summary><pre>${esc(e.evidence)}</pre></details>`;
  html += `<div class="ex-runs">` + e.runs.map(r => `<div class="ex-run"><h4><span>${r.label}</span>${verdictPill(r.verdict.verdict)}</h4>
    ${r.verdict.rationale ? `<p class="small"><b>Rationale:</b> ${esc(r.verdict.rationale)}</p>` : ""}
    <details><summary class="small">Full answer</summary><pre>${esc(r.text)}</pre></details></div>`).join("") + `</div>`;
  document.getElementById("ex-body").innerHTML = html;
}

/* ------------------------------------------------------------------ significance and detector */
const SETNAME = { random: "CIC, in-distribution", ldo: "CIC, held-out days", "iecp-random": "IEC 104, in-distribution", "iecp-ldo": "IEC 104, later days",
                  "dnp3-random": "DNP3, in-distribution", "dnp3-ldo": "DNP3, later days" };
const SETORDER = ["random", "ldo", "iecp-random", "iecp-ldo", "dnp3-random", "dnp3-ldo"];
function pretty(t) {
  let x = t;
  for (const [k, m] of Object.entries(MODEL_KEY)) x = x.split(k).join(m);
  x = x.includes("(time-ordered history)") ? x.replace(" + case history (time-ordered history)", ", time-ordered history")
      : x.replace(" + case history", ", look-ahead history");
  x = x.replace("vote: GLM+Qwen+DeepSeek", "Vote of three").replace(" naive injected", ", raw text, injected").replace(" naive clean", ", raw text, clean")
       .replace(/ naive$/, ", raw text").replace(/ structured$/, ", parsed counts");
  return x.replace("kNN causal (all alerts)", "k-NN, earlier cases").replace("kNN (all alerts)", "k-NN, look-ahead")
          .replace("rule (all alerts)", "Rule").replace("local-only", "Zone detectors only").replace(/^quorum\b/, "Quorum").replace("localised", "single-zone");
}
function drawSig() {
  const se = document.getElementById("sig-exp"), ss = document.getElementById("sig-set");
  if (!se.options.length) {
    se.innerHTML = `<option value="">All experiments</option>` + [...new Set(D.significance.map(r => r.exp))].map(x => `<option>${x}</option>`).join("");
    ss.innerHTML = `<option value="">All settings</option>` + [...new Set(D.significance.map(r => r.setting))].map(x => `<option value="${x}">${SETNAME[x] || x}</option>`).join("");
    [se, ss].forEach(x => x.onchange = drawSig);
    document.getElementById("sig-q").oninput = drawSig; document.getElementById("sig-only").onchange = drawSig;
  }
  const q = document.getElementById("sig-q").value.toLowerCase(), only = document.getElementById("sig-only").checked;
  const rows = D.significance.filter(r => (!se.value || r.exp === se.value) && (!ss.value || r.setting === ss.value) && (!only || r.p_holm < 0.05)
    && (!q || (pretty(r.A) + pretty(r.B) + r.A + r.B + r.measure).toLowerCase().includes(q)))
    .sort((a, b) => SETORDER.indexOf(a.setting) - SETORDER.indexOf(b.setting) || a.exp.localeCompare(b.exp));
  table("table-sig", ["Exp.", "Setting", "A", "B", "Measure", "n", "A", "B", "Difference [95% CI]", "Holm p"],
        rows.map(r => ({ cells: [r.exp, SETNAME[r.setting] || r.setting, pretty(r.A), pretty(r.B), pretty(r.measure), r.n, r.a, r.b, r.diff, r.p_holm], cls: r.p_holm < 0.05 ? "sig" : "", ci: [r.lo, r.hi] })),
        [null, null, null, null, null, null, v => pct(v, 1), v => pct(v, 1), (v, o) => `${(100 * v).toFixed(1)} [${(100 * o.ci[0]).toFixed(1)}, ${(100 * o.ci[1]).toFixed(1)}]`, v => v < 0.001 ? "<0.001" : v.toFixed(3)],
        { wrapCols: [2, 3, 4], leftCols: [1, 2, 3, 4], pCol: 9 });
  document.getElementById("sig-count").textContent = `${rows.length} of ${D.significance.length} comparisons shown. Differences are in percentage points.`;
}
function drawDet() {
  const keys = [["ddos", "DDoS"], ["dos", "DoS"], ["web", "Web"], ["bruteforce", "Brute force"], ["bot", "Botnet"], ["infiltration", "Infiltration"],
                ["iec_command", "IEC command"], ["iec_flood", "IEC flood"], ["dnp3_command", "DNP3 command"], ["dnp3_recon", "DNP3 scan"], ["mitm", "MITM"]];
  const order = ["random", "ldo", "iecp-random", "iecp-ldo", "dnp3-random", "dnp3-ldo"];
  table("table-det", ["Setting", "Flow accuracy", "Benign flows flagged"].concat(keys.map(k => k[1])),
        order.map(s => D.detector.find(r => r.setting === s)).filter(Boolean).map(r => ({ cells: [SETNAME[r.setting], r.accuracy, r.benign_fpr].concat(keys.map(k => r[k[0]])) })),
        [null].concat(Array(2 + keys.length).fill(v => pct(v, 1))));
}

/* ------------------------------------------------------------------ lessons */
const LESSONS = [
  ["Give the LLM the operator's case history", "With earlier cases, the best model cuts false confirmations by two-thirds and recovers twice the single-zone attacks of a rule; without them, models barely dismiss false alarms and withdraw up to 99.6% of real substation attacks.", "Store confirmed outcomes and retrieve similar cases for every verdict.", "E1, substations", C.slow],
  ["Evaluate case history in time order", "History that includes later alerts removes all false confirmations, which overstates the real gain by 3 to 8 per zone and day.", "Retrieve only earlier cases, in tests as in operation.", "E1", C.slow],
  ["Expect drift to weaken both quorum and history", "On held-out days LLM verifiers still recover a quarter of single-zone attacks that a rule misses, but they stop removing false alarms, and the quorum removes almost none.", "Refresh case history and detectors continuously and monitor alert rates per zone.", "E1", C.slow],
  ["Act fast, verify everything", "A quorum acts in about 20 ms but drops 82% of single-zone attacks; verifying all 26 alerts per hour is cheap, and up to 4.0 provisional actions per zone and day are withdrawn.", "Use the quorum for provisional action and let the verifier confirm or withdraw it.", "E1", C.fast],
  ["Verify only where detectors err", "On IEC 104 and DNP3 traffic in the in-distribution split the detector raised no false alarm, so verification could only lose attacks, and on new DNP3 commands it raised almost no alert.", "Measure false alarms per protocol before adding an LLM, and invest first in detection.", "Substations", C.slow],
  ["Keep numeric cross-checks deterministic", "LLM coordinators confirm 32% to 55% of clean windows, where a telemetry rule confirms 14%, and confirm fewer hidden substation attacks than a quorum in 29 of 30 cases.", "Check claims against router counts with rules; sign telemetry.", "E2, substations", C.fast],
  ["Never let an agent read raw traffic text", "One injected line flips up to 86% of verdicts; parsed counts keep it at most 2.5%, and at most 17% on substation traffic.", "Parse logs into counts before any model sees them.", "E3, substations", C.threat],
  ["Keep consensus off the fast path", "Commits take about 1 s, but 27 s at the 95th percentile with three of ten validators down; a signed central log commits in 12 ms but stops with its server and lets the coordinator delete records unnoticed.", "Ledger for audit and slow-path verdicts; a local log for fast actions.", "E4", C.ledger]];
function drawLessons() {
  document.getElementById("lesson-cards").innerHTML = LESSONS.map(([t, e, r, s, c]) =>
    `<div class="lesson" style="border-left-color:${c}"><h3>${t}</h3><p>${e}</p><div class="rec">${r}</div><div class="src">Evidence: ${s}</div></div>`).join("");
}

/* ------------------------------------------------------------------ generic sortable table */
function table(id, heads, rows, fmts, opt) {
  opt = opt || {};
  const el = document.getElementById(id);
  const render = () => {
    el.innerHTML = `<thead><tr>${heads.map((h, i) => `<th class="${(opt.wrapCols || []).includes(i) ? "wrap" : ""} ${(opt.leftCols || []).includes(i) ? "left" : ""} ${el._sort === i ? (el._dir > 0 ? "asc" : "desc") : ""}" data-i="${i}">${h}</th>`).join("")}</tr></thead><tbody>` +
      rows.map(r => `<tr class="${r.hl ? "hl" : ""} ${r.cls || ""}">${r.cells.map((v, i) => `<td class="${(opt.wrapCols || []).includes(i) ? "wrap" : ""} ${(opt.leftCols || []).includes(i) ? "left" : ""} ${i === opt.pCol ? "p" : ""}">${fmts[i] ? fmts[i](v, r) : (v == null ? "–" : v)}</td>`).join("")}</tr>`).join("") + "</tbody>";
    el.querySelectorAll("th").forEach(th => th.onclick = () => {
      const i = +th.dataset.i; el._dir = el._sort === i ? -el._dir : (typeof rows[0]?.cells[i] === "number" ? -1 : 1); el._sort = i;
      rows.sort((a, b) => { const x = a.cells[i], y = b.cells[i]; if (x == null) return 1; if (y == null) return -1; return (x > y ? 1 : x < y ? -1 : 0) * el._dir; });
      render();
    });
  };
  render();
}

/* ------------------------------------------------------------------ wiring */
const DRAW = { e1split: drawE1, e1mode: drawE1, e1y: drawE1, swsplit: drawSweep, swk: drawSweep, swm: drawSweep, subp: drawSub, subs: drawSub,
               e2set: drawE2, e2f: drawE2, e3set: drawE3, e3m: drawE3, e4q: drawE4 };
function wire() {
  document.querySelectorAll(".seg").forEach(seg => {
    const key = seg.dataset.ctl;
    seg.querySelectorAll("button").forEach(b => b.onclick = () => {
      seg.querySelectorAll("button").forEach(x => x.classList.remove("on")); b.classList.add("on");
      state[key] = b.dataset.v; DRAW[key]();
    });
  });
  document.querySelectorAll("[data-repo]").forEach(a => a.href = REPO + a.dataset.repo);
  document.querySelectorAll("[data-copy]").forEach(b => b.onclick = () => {
    navigator.clipboard.writeText(document.getElementById(b.dataset.copy).textContent).then(() => { b.textContent = "Copied"; setTimeout(() => b.textContent = "Copy BibTeX", 1500); });
  });
  const links = [...document.querySelectorAll("nav a")];
  const obs = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) links.forEach(l => l.classList.toggle("active", l.getAttribute("href") === "#" + e.target.id)); }), { rootMargin: "-45% 0px -50% 0px" });
  links.forEach(l => { const t = document.querySelector(l.getAttribute("href")); if (t) obs.observe(t); });
}

Promise.all([fetch("data/results.json").then(r => r.json()), fetch("data/examples.json").then(r => r.json())]).then(([d, ex]) => {
  D = d; EX = ex;
  wire(); drawE1(); drawLatency(); drawSweep(); drawSub(); drawE2(); drawE3(); drawE4(); drawExamples(); drawSig(); drawDet(); drawLessons();
}).catch(err => { document.querySelector("main").insertAdjacentHTML("afterbegin", `<div class="wrap callout">Could not load the result data (${err}). Open this page through a web server, for example GitHub Pages or <code>python -m http.server</code> in the docs folder.</div>`); });
