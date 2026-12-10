#!/bin/bash
# 2 short gputest jobs (15 min each) on a small slice of the data: checks the whole chain before the real run.
set -eo pipefail
cd "$(dirname "$0")/.."
source roihu/env.sh
export RUNS=$BASE/runs_smoke
M=${MODEL:-granite33-8b}
j1=$(sbatch --parsable --account=$PROJECT --partition=gputest --time=00:15:00 --job-name=ioe-smoke-prep \
     --export=ALL,RUNS=$RUNS,PREP_ARGS="--max-rows-per-file 150000 --epochs 1 --seeds 0 --sweep-Z 5 --settings ldo --e3-n 10" \
     roihu/prep.sbatch)
j2=$(sbatch --parsable --account=$PROJECT --partition=gputest --time=00:15:00 --dependency=afterok:$j1 \
     --job-name=ioe-smoke-llm --gres=gpu:gh200:1 --cpus-per-task=72 \
     --export=ALL,RUNS=$RUNS,MODEL=$M,LLM_ARGS="--limit 12 --probe 3" roihu/llm.sbatch)
echo "smoke prep job $j1, smoke LLM job $j2 ($M). When both are done:"
echo "  source roihu/env.sh && source roihu/activate.sh && python -m ioe.analyze --work $RUNS | head -40"
