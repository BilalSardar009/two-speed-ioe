#!/bin/bash
# Where things stand: queue, last log lines, finished outputs per model.
cd "$(dirname "$0")/.."
source roihu/env.sh
squeue --me -o "%.10i %.22j %.9T %.10M %.6D %R" 2>/dev/null
for f in $(ls -t logs/ioe-*.out 2>/dev/null | head -8); do echo "== $f"; tail -n 2 "$f"; done
for s in "$RUNS"/*/llm/*; do [ -d "$s" ] && echo "$(basename $(dirname $(dirname $s)))/$(basename $s): $(cat $s/*.jsonl 2>/dev/null | wc -l) answers"; done
