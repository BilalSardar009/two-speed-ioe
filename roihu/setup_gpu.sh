#!/bin/bash
# Run once on the GPU login node (roihu-gpu-login1/2). A few minutes.
set -eo pipefail
cd "$(dirname "$0")/.."
source roihu/env.sh
[ "$(uname -m)" = "aarch64" ] || { echo "Run this on the GPU login node (aarch64), not $(uname -m)"; exit 1; }
module load python-vllm
[ -d "$VENV" ] || python3 -m venv --system-site-packages "$VENV"
source "$VENV/bin/activate"
python -c "import pandas, pyarrow, matplotlib, sklearn" 2>/dev/null || pip install -q pandas pyarrow matplotlib scikit-learn
python roihu/fix_cutlass.py "$VENV"
python - <<'PY'
import vllm, torch, pandas, pyarrow, matplotlib
print("OK  python", __import__("sys").version.split()[0], "| vllm", vllm.__version__, "| torch", torch.__version__,
      "| pandas", pandas.__version__, "| pyarrow", pyarrow.__version__)
PY
