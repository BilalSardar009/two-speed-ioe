#!/bin/bash
#SBATCH --account=project_2022146
#SBATCH --job-name=ioe-ledger-base
#SBATCH --partition=small
#SBATCH --cpus-per-task=8
#SBATCH --mem=8G
#SBATCH --time=00:30:00
#SBATCH --output=logs/%x-%j.out
# E4 baseline: signed, hash-chained central log (latency, 20 s outage, dishonest coordinator).
set -eo pipefail
source roihu/env.sh
source "$VENV_CPU/bin/activate"
srun python -m ioe.ledger_baseline --out "$RUNS/ledger_baseline" ${LEDGER_ARGS:-}
