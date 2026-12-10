#!/bin/bash
# E4 only. Run once on the CPU login node (roihu-cpu, x86): Python env for signing + Besu container.
set -eo pipefail
cd "$(dirname "$0")/.."
source roihu/env.sh
[ "$(uname -m)" = "x86_64" ] || { echo "Run this on the CPU login node (x86_64), not $(uname -m)"; exit 1; }
PY=$(command -v python3.12 || command -v python3.11 || command -v python3)
echo "python: $PY ($($PY --version))"
[ -d "$VENV_CPU" ] || $PY -m venv "$VENV_CPU"
source "$VENV_CPU/bin/activate"
pip install -q --upgrade pip
pip install -q eth-account requests
python -c "import eth_account, requests; print('OK eth-account', eth_account.__version__)"
export APPTAINER_CACHEDIR=$BASE/.apptainer_cache APPTAINER_TMPDIR=${TMPDIR:-/tmp}
if [ ! -f "$SIF" ]; then
  apptainer pull "$SIF" docker://hyperledger/besu:latest
fi
apptainer exec --bind "$BASE" "$SIF" /opt/besu/bin/besu --version
echo "CPU SETUP DONE"
