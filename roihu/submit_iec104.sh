#!/bin/bash
# IEC 60870-5-104 case study: one prep job (zones = the 8 testbed entities), then the same model jobs.
# Model jobs only run the new IEC prompts; the CSE-CIC-IDS2018 answers already on disk are skipped.
set -eo pipefail
cd "$(dirname "$0")/.."
source roihu/env.sh
MODELS=${MODELS:-$(python3 -c "import json;print(' '.join(json.load(open('roihu/models.json'))['default']))")}
jid=$(sbatch --parsable --account=$PROJECT --job-name=ioe-prep-iec \
      --export=ALL,PREP_ARGS="--dataset iec104 --raw $DATA/iec104/raw" roihu/prep.sbatch)
echo "prep (IEC 104)    job $jid"
AFTER=$jid SKIP_PREP=1 MODELS="$MODELS" bash roihu/submit_all.sh | grep -v "^billing"
echo "billing: $PROJECT"
