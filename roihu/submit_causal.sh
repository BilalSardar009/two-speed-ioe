#!/bin/bash
# Time-ordered case history: build prompts/e1c.jsonl (seconds, login node), then one LLM job per model
# that answers only those prompts (everything already answered is skipped; latency files untouched).
set -eo pipefail
cd "$(dirname "$0")/.."
source roihu/env.sh
source roihu/activate.sh
python -m ioe.causal --work "$RUNS"
MODELS=${MODELS:-$(python3 -c "import json;print(' '.join(json.load(open('roihu/models.json'))['default']))")}
for M in $MODELS; do
  read G H < <(python3 -c "import json;m=json.load(open('roihu/models.json'))['models']['$M'];print(m['gpus'],m.get('hours',4))")
  j=$(sbatch --parsable --account=$PROJECT ${AFTER:+--dependency=afterok:$AFTER} --job-name=ioe-e1c-$M \
        --gres=gpu:gh200:$G --cpus-per-task=$((72*G)) --time=$(printf "%02d:00:00" $H) \
        --export=ALL,MODEL=$M,LLM_ARGS="--only e1_causal --probe 0" roihu/llm.sbatch)
  echo "e1c $M ($G GPU)   job $j"
done
echo "billing: $PROJECT"
