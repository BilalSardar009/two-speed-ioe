# GPU side (aarch64): CSC's vLLM module + this project's venv (pandas, pyarrow, matplotlib, CUTLASS fix)
set +u
module load python-vllm >/dev/null 2>&1 || module load python-vllm
source "$VENV/bin/activate"
