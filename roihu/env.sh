# Settings for every script. Billing: every job is submitted with --account=$PROJECT.
export PROJECT=project_2022146
export BASE=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)   # the unzipped folder (default /scratch/project_2022146/agrawala/ioe-net)
export DATA=$BASE/data
export RUNS=${RUNS:-$BASE/runs}
export VENV=$BASE/venv
export VENV_CPU=$BASE/venv-cpu
export SIF=$BASE/besu.sif
export HF_HOME=$BASE/hf
export PYTHONUNBUFFERED=1
mkdir -p "$BASE/logs" "$DATA" "$RUNS"
