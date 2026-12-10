#!/bin/bash
# Checks everything before any GPU time is booked. Run on the GPU login node.
cd "$(dirname "$0")/.."
source roihu/env.sh
MODELS=${MODELS:-$(python3 -c "import json;print(' '.join(json.load(open('roihu/models.json'))['default']))")}
fail=0
ok()  { echo "  ok    $*"; }
bad() { echo "  FAIL  $*"; fail=1; }
echo "preflight: billing project $PROJECT, folder $BASE"
[ "$(uname -m)" = "aarch64" ] && ok "GPU login node (aarch64)" || bad "not on the GPU login node ($(uname -m))"
touch "$BASE/.w" 2>/dev/null && rm -f "$BASE/.w" && ok "folder writable" || bad "cannot write to $BASE (set BASE=/scratch/$PROJECT/\$USER/ioe-net and unzip there)"
[ -x "$VENV/bin/python" ] && ok "venv $VENV" || bad "venv missing: bash roihu/setup_gpu.sh"
source roihu/activate.sh 2>/dev/null
python -c "import vllm, torch, pandas, pyarrow, matplotlib" 2>/dev/null && ok "imports (vllm, torch, pandas, pyarrow, matplotlib)" || bad "imports failed: bash roihu/setup_gpu.sh"
n=$(ls "$DATA"/raw/*_TrafficForML_CICFlowMeter.csv 2>/dev/null | wc -l)
grep -q "DOWNLOAD: 10 of 10" "$BASE/logs/download.log" 2>/dev/null && ok "dataset: 10 of 10 files complete" || \
  { [ -d "$RUNS/parquet" ] && [ "$(ls $RUNS/parquet/*.parquet 2>/dev/null | wc -l)" = 10 ] && ok "dataset already converted" || bad "dataset: $n files, download not finished (tail logs/download.log)"; }
for M in $MODELS; do
  out=$(python - "$M" <<'PY'
import sys, json, os
sys.path.insert(0, ".")
from ioe.llm_runner import load_cfg, resolve_model
m, roots = load_cfg("roihu/models.json", sys.argv[1])
p = resolve_model(m, roots)
es = m.get("env_script")
print(("OK " + p) if p else "MISSING " + m["repo"], "| env:", (es if es and os.path.exists(es) else ("MISSING " + es) if es else "python-vllm module"))
PY
)
  case "$out" in OK*MISSING*|MISSING*) bad "$M: $out";; *) ok "$M: $out";; esac
done
sbatch --test-only --account=$PROJECT --partition=gpumedium --gres=gpu:gh200:1 --time=01:00:00 --wrap "true" >/dev/null 2>&1 \
  && ok "Slurm accepts GPU jobs on account $PROJECT" || bad "Slurm rejected --account=$PROJECT on gpumedium (check: csc-projects)"
[ $fail = 0 ] && echo "PREFLIGHT PASSED" || echo "PREFLIGHT FAILED: fix the lines above"
