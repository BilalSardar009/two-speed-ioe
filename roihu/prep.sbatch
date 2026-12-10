#!/bin/bash
#SBATCH --account=project_2022146
#SBATCH --job-name=ioe-prep
#SBATCH --partition=gpumedium
#SBATCH --gres=gpu:gh200:1
#SBATCH --cpus-per-task=72
#SBATCH --time=03:00:00
#SBATCH --output=logs/%x-%j.out
# Stage 1: CSV -> parquet, Transformer zone detector, zone replays, alerts, all LLM prompt files.
set -eo pipefail
source roihu/env.sh
source roihu/activate.sh
nvidia-smi --query-gpu=name,memory.total --format=csv,noheader || true
srun python -m ioe.prep --raw "$DATA/raw" --work "$RUNS" ${PREP_ARGS:-}
