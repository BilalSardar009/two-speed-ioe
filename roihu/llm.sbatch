#!/bin/bash
#SBATCH --account=project_2022146
#SBATCH --partition=gpumedium
#SBATCH --output=logs/%x-%j.out
# Stage 2: one model, all prompt files (E1 placement, E2 compromised zones, E3 injection) + latency probe.
# Submitted by roihu/submit_all.sh with MODEL, GPUs and time set.
set -eo pipefail
source roihu/env.sh
CODE=$(pwd)
ENV_SCRIPT=$(python3 -c "import json;print(json.load(open('roihu/models.json'))['models']['$MODEL'].get('env_script',''))")
if [ -n "$ENV_SCRIPT" ] && [ -f "$ENV_SCRIPT" ]; then
  echo "using vLLM environment from $ENV_SCRIPT"
  # that script finds its venv through the TSE project's name; billing is unaffected (fixed at submission)
  _SJA=${SLURM_JOB_ACCOUNT:-}; _RUNS=$RUNS; _BASE=$BASE; set +u
  export SLURM_JOB_ACCOUNT=project_2022302 PROJECT=project_2022302
  source "$ENV_SCRIPT"; cd "$CODE"
  export SLURM_JOB_ACCOUNT=$_SJA PROJECT=project_2022146 RUNS=$_RUNS BASE=$_BASE
else
  source roihu/activate.sh
fi
export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 BASE
python -c "import vllm; print('vllm', vllm.__version__)"
nvidia-smi --query-gpu=name,memory.total --format=csv,noheader || true
srun python -m ioe.llm_runner --model-key "$MODEL" --models-json roihu/models.json \
     --prompts "$RUNS/*/prompts/*.jsonl" --probe 40 ${LLM_ARGS:-}
