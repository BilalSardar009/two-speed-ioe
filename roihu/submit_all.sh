#!/bin/bash
# Submit stage 1 (prep) and one LLM job per model that starts when prep has finished.
#   bash roihu/submit_all.sh                      # prep + default models
#   SKIP_PREP=1 MODELS="gptoss-120b" bash roihu/submit_all.sh   # only (re)run some models
#   AFTER=<jobid> ...                             # make LLM jobs wait for another job instead
set -eo pipefail
cd "$(dirname "$0")/.."
source roihu/env.sh
MODELS=${MODELS:-$(python3 -c "import json;print(' '.join(json.load(open('roihu/models.json'))['default']))")}
dep=""
if [ -z "${SKIP_PREP:-}" ]; then
  jid=$(sbatch --parsable --account=$PROJECT roihu/prep.sbatch)
  echo "prep              job $jid"
  dep="--dependency=afterok:$jid"
fi
[ -n "${AFTER:-}" ] && dep="--dependency=afterok:$AFTER"
for M in $MODELS; do
  read G H < <(python3 -c "import json;m=json.load(open('roihu/models.json'))['models']['$M'];print(m['gpus'],m.get('hours',4))")
  j=$(sbatch --parsable --account=$PROJECT $dep --job-name=ioe-llm-$M --gres=gpu:gh200:$G \
        --cpus-per-task=$((72*G)) --time=$(printf "%02d:00:00" $H) --export=ALL,MODEL=$M roihu/llm.sbatch)
  echo "llm $M ($G GPU)   job $j"
done
echo "billing: $PROJECT | progress: squeue --me ; tail -3 logs/ioe-*.out"
