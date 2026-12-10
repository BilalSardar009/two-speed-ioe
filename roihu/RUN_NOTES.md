# ioe-net: experiments for the IEEE Network article

**Billing:** every job is submitted with `--account=project_2022146`, and each `.sbatch` file also has that account in its header.

**Model weights** are read from the folders of earlier projects, so nothing is downloaded and no billing units are used:
- `/scratch/project_2022302/spd/hf`
- `/scratch/project_2022746/oracle/hf`

## What runs

| Exp | What it measures | Where |
|---|---|---|
| E1 placement | Compares four ways of deciding on alerts: centralised IDS, local detectors only, local detectors plus a central LLM that checks every alert, and the **proposed** gated design. In the gated design a cross-zone quorum confirms distributed attacks and the LLM checks only alerts the quorum cannot confirm. Each is scored on recall (distributed and localised attacks), false confirmations per zone-day, LLM calls per hour, kB per hour sent over the network, and decision latency. Non-LLM baselines are quorum + confidence rule and quorum + kNN over past cases. A sweep varies the number of zones (3/5/7) and the quorum size (k = 2/3) over 3 seeds. | GPU |
| E2 compromised zones | 0 to 2 zones fabricate alerts (naive forger, and a forger who knows the router counts) or stay silent during a real distributed attack. Defences compared: quorum only, quorum + telemetry rule, and quorum + LLM coordinator. | GPU |
| E3 prompt injection | Five injection payloads are placed in attacker-controlled log fields. Prompt variants: naive, hardened (text marked as untrusted), and structured (the parser passes counts only). Reported: attack recall, flip rate and benign false confirmations. | GPU |
| E4 decision ledger | Hyperledger Besu QBFT with 4/7/10 validators, writing decision records of 160 B and 640 B at 5/20/50 tx/s. A second run stops ⌊(n−1)/3⌋ validators. Reported: commit latency p50/p95 and throughput. | CPU |

**Data:** CSE-CIC-IDS2018 processed flows, downloaded from the dataset's public AWS bucket. There are two settings:
- **ldo** (main): the detector never sees 21 Feb, 23 Feb or 1 Mar, which are replayed as the deployment period.
- **random**: 20% of the 10-minute blocks across all days are held out as an in-distribution reference.

**Models** (in `roihu/models.json`):

| Model | Size / GPUs | Notes |
|---|---|---|
| IBM Granite-3.3-8B | edge, 1 GPU | |
| Qwen3.8-27B | 1 GPU | Uses the CUTLASS fix and Triton attention |
| OpenAI gpt-oss-120b | 1 GPU | |
| DeepSeek-V4-Flash | 4 GPUs | Loaded in the TSE vLLM environment, where it ran before |
| GLM-5.3-Flash | 4 GPUs | Loaded in the TSE vLLM environment, where it ran before |

Qwen3.8-Flash-Next and Nemotron-3.5 are listed as optional.

## Commands (copy-paste, one at a time)

Upload `ioe-net.zip` to `/scratch/project_2022146/agrawala/` with the web interface, then open a shell on the **GPU login node** (roihu-gpu-login1/2):

```bash
cd /scratch/project_2022146/agrawala && unzip -o ioe-net.zip && cd ioe-net
bash roihu/setup_gpu.sh                                      # once, a few minutes; ends with "OK python ..."
nohup bash roihu/download_data.sh > logs/download.log 2>&1 &  # 6.9 GB, ~10-30 min
tail -1 logs/download.log                                     # wait for "DOWNLOAD: 10 of 10 files complete"
bash roihu/preflight.sh                                       # must end with PREFLIGHT PASSED
bash roihu/smoke.sh                                           # 2 x 15-min gputest jobs on a data slice
```

When both smoke jobs have left `squeue --me`:

```bash
source roihu/env.sh && source roihu/activate.sh && python -m ioe.analyze --work $BASE/runs_smoke | head -30
```

If the tables print, submit the full run. This is 1 prep job, then 5 model jobs that start automatically when prep finishes:

```bash
bash roihu/submit_all.sh
bash roihu/status.sh             # progress at any time
```

E4 runs on the **CPU login node** (roihu-cpu, x86):

```bash
cd /scratch/project_2022146/agrawala/ioe-net
bash roihu/setup_cpu.sh                                                     # once; ends with CPU SETUP DONE
sbatch --partition=test --time=00:15:00 --export=ALL,LEDGER_ARGS=--smoke roihu/ledger.sbatch   # 4 validators, 20 s
sbatch roihu/ledger.sbatch                                                  # full E4, ~1.5 h
```

When everything has finished, run this on the GPU login node:

```bash
cd /scratch/project_2022146/agrawala/ioe-net && source roihu/env.sh && source roihu/activate.sh
python -m ioe.analyze --work $RUNS --ledger $RUNS/ledger
```

The results land in `runs/report/`:
- `summary.md`: every table in one file
- `*.csv` and `*.tex`
- `fig_e1_*`, `fig_sweep_*`, `fig_e2_*` as PNG and PDF

## Re-running and options
- **Re-running a model job resumes it.** Prompts that already have answers are skipped. Example: `SKIP_PREP=1 MODELS="glm53-flash" bash roihu/submit_all.sh`.
- **Extra models:** `MODELS="qwen38-flash-next nemotron35-30b" SKIP_PREP=1 bash roihu/submit_all.sh`.
- **Prep options** go through `PREP_ARGS`, e.g. `--W 60 --Z 5 --s-dist 3 --target-fpr 0.02 --epochs 4`. See `python -m ioe.prep -h`.
- **Offline check without GPUs:** `python tests/make_synth.py /tmp/syn/raw`, then run `ioe.prep` on it with `--bs 256 --epochs 1`, then `ioe.llm_runner --mock`, then `ioe.analyze`.

## Honest-reporting notes for the paper
- **Zones are emulated** by replaying labelled flows. Benign flows are spread uniformly over the zones. Each attack campaign is replayed into 3 zones if it is distributed (DDoS, botnet) and into 1 zone otherwise.
- **Windows with 1 to 4 attack flows are not scored**, neither as attacks nor as false alarms.
- **Router telemetry in E2** is the true volume with 15% log-normal noise, standing in for sampled flow export.
- **E3 gateway logs are synthetic** and carry no attack signatures, so the injection effect is isolated.
- **E4 runs all validators on one node** over localhost, so it measures consensus and processing cost, not WAN delay.
- **Latency in E1** uses the measured single-request LLM latency plus assumed network round-trip times: 20 ms to the regional coordinator and 60 ms to the central cloud.
- **Unparseable LLM answers fail safe.** They count as "confirm", and the parse rate is reported.
