# Where Should the LLM Sit? Two-speed agentic security for the Internet of Energy

Code, prompts, model outputs, logs and results for the article
"Where Should the LLM Sit? A Two-Speed Approach to Agentic Security for the Distributed Cloud-Enabled Internet of Energy"
by Bilal Sardar, Prabhat Kumar, Ankit Agrawal and A.K.M. Najmul Islam (LUT University), under review at IEEE Network.

**Interactive results:** https://bilalsardar009.github.io/two-speed-ioe/

## The approach in one paragraph

Each cloud zone runs a flow detector and sends only alerts and router counts to a regional coordinator. A fast path
(a quorum of two zones and a telemetry check against the router counts) contains an attack about 20 ms after the
detection window closes. A slow path sends every alert to an LLM verifier that sees parsed counts and the five most
similar earlier alerts with their confirmed outcomes, and cancels the containment if the alert is benign. Actions and
verdicts are written to a QBFT decision ledger.

## Experiments

| Experiment | Question | Code |
|---|---|---|
| E1 placement and verification | Which verifier should confirm zone alerts (quorum, rule, k-nearest neighbours, LLM with or without case history), and where should it run? | `ioe/prep.py`, `ioe/causal.py`, `ioe/llm_runner.py`, `ioe/analyze.py` |
| E2 compromised zones | Can a quorum, a telemetry rule or an LLM coordinator resist zones that fabricate or hide alerts? | `ioe/agents.py` |
| E3 prompt injection | Do instructions in attacker-controlled log fields flip LLM verdicts, and do hardened or parsed inputs help? | `ioe/agents.py` |
| E4 decision ledger | What does a QBFT ledger (Hyperledger Besu) cost, and how does it compare with a signed, hash-chained central log? | `ioe/ledger_bench.py`, `ioe/ledger_baseline.py` |

The zone detector is a feature-token Transformer (`ioe/detector.py`: 32-dimensional tokens, three layers, four heads).
Case history is built from earlier alerts only (`ioe/causal.py`); the look-ahead variant is kept for comparison.
All prompts are defined in `ioe/agents.py`, and every prompt sent to a model is stored in `runs/<setting>/prompts/`.

## Repository layout

```
ioe/        detector, replay into zones, prompts, verifiers, ledger benchmarks, analysis
roihu/      Slurm scripts for CSC Roihu (NVIDIA GH200 GPUs, x86 CPUs); a template for other clusters
tests/      synthetic data generators for an end-to-end run without GPUs
runs/
  random, ldo            CSE-CIC-IDS2018: in-distribution split and held-out days
  iecp-random, iecp-ldo  IEC 60870-5-104: in-distribution split and later days
  dnp3-random, dnp3-ldo  DNP3: in-distribution split and later days
    meta.json, calibration.json, detector_metrics.json
    prompts/*.jsonl      every prompt sent to a model
    llm/<model>/*.jsonl  every model answer, with run.json and latency.json
  ledger/                QBFT runs (one JSON per configuration)
  ledger_baseline/       signed central log runs and the tamper test
  report/                summary.md, CSV and LaTeX tables, figures, significance tests
  report/archive/        earlier analysis that holds the LLM timing probes used for Table I
logs/       Slurm output of every job
docs/       project page (GitHub Pages) and the scripts that build its data
```

## Data

| Data set | Source | Licence | Script |
|---|---|---|---|
| CSE-CIC-IDS2018 (processed flows) | Canadian Institute for Cybersecurity | see source | `roihu/download_data.sh` |
| IEC 60870-5-104 Intrusion Detection Dataset | Zenodo 7108614 | CC BY 4.0 | `roihu/download_iec104.sh` |
| DNP3 Intrusion Detection Dataset | Zenodo 7348493 | CC BY 4.0 | `roihu/download_dnp3.sh` |

The raw data sets and the processed parquet files are not stored in this repository; the scripts download them.

## Models

IBM Granite-3.3-8B, Qwen3.8-27B, OpenAI gpt-oss-120b, GLM-5.3-Flash and DeepSeek-V4-Flash, served locally with vLLM
and greedy decoding, with the same prompts for all. Edit the `roots` entry in `roihu/models.json` to point at your own
Hugging Face cache.

## Reproducing

```bash
bash roihu/setup_gpu.sh
bash roihu/download_data.sh && bash roihu/download_iec104.sh && bash roihu/download_dnp3.sh
bash roihu/submit_all.sh            # detector, replay, prompts, then one job per model
bash roihu/submit_causal.sh         # time-ordered case history
bash roihu/setup_cpu.sh && sbatch roihu/ledger.sbatch && sbatch roihu/ledger_baseline.sbatch
python -m ioe.analyze --work runs --ledger runs/ledger
```

Set your own Slurm account in `roihu/env.sh` and in the `#SBATCH --account` lines. Without a GPU,
`python -m ioe.llm_runner --mock` with the generators in `tests/` runs the whole chain on synthetic data.
Paired comparisons use exact McNemar tests, a bootstrap 95% interval and Holm correction within each experiment.

To rebuild the project page data after a new analysis: `python docs/build/build_data.py && python docs/build/extract_examples.py`.

**Note on Table I delays.** The time-ordered LLM runs did not repeat the timing probe, and an earlier version of
`ioe/llm_runner.py` overwrote `latency.json` with an empty list. The median delays reported in the article come from
`runs/report/archive/summary_with_llm_latency.md`, produced by the same models on the same hardware and alerts. The
runner now keeps earlier timing probes.

## Citation

See `CITATION.cff`, or:

```
@misc{sardar2026twospeed,
  title  = {Where Should the {LLM} Sit? A Two-Speed Approach to Agentic Security for the
            Distributed Cloud-Enabled Internet of Energy},
  author = {Sardar, Bilal and Kumar, Prabhat and Agrawal, Ankit and Islam, A.K.M. Najmul},
  year   = {2026},
  note   = {Under review at IEEE Network}
}
```

## Licence

Code: MIT (see `LICENSE`). The data sets keep their own licences.
