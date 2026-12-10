#!/bin/bash
#SBATCH --account=project_2022146
#SBATCH --job-name=ioe-ledger
#SBATCH --partition=small
#SBATCH --cpus-per-task=32
#SBATCH --mem=96G
#SBATCH --time=03:00:00
#SBATCH --output=logs/%x-%j.out
# E4: Besu QBFT decision ledger with 4, 7 and 10 validators (+ a run with floor((n-1)/3) validators stopped).
set -eo pipefail
source roihu/env.sh
source "$VENV_CPU/bin/activate"
export BESU_OPTS="-Xmx2g"
srun python -m ioe.ledger_bench --besu "apptainer exec --bind $BASE $SIF /opt/besu/bin/besu" \
     --out "$RUNS/ledger" ${LEDGER_ARGS:-}
