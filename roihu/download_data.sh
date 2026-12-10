#!/bin/bash
# CSE-CIC-IDS2018 processed flow CSVs (10 files, 6.9 GB) from the dataset's public AWS bucket.
# Run on a login node:  nohup bash roihu/download_data.sh > logs/download.log 2>&1 &
set -o pipefail
cd "$(dirname "$0")/.."
source roihu/env.sh
mkdir -p "$DATA/raw"; cd "$DATA/raw"
URL="https://cse-cic-ids2018.s3.ca-central-1.amazonaws.com/Processed%20Traffic%20Data%20for%20ML%20Algorithms"
declare -A SIZE=(
 [Friday-02-03-2018_TrafficForML_CICFlowMeter.csv]=352368373
 [Friday-16-02-2018_TrafficForML_CICFlowMeter.csv]=333723605
 [Friday-23-02-2018_TrafficForML_CICFlowMeter.csv]=382840456
 [Thuesday-20-02-2018_TrafficForML_CICFlowMeter.csv]=4054925350
 [Thursday-01-03-2018_TrafficForML_CICFlowMeter.csv]=107842858
 [Thursday-15-02-2018_TrafficForML_CICFlowMeter.csv]=375945899
 [Thursday-22-02-2018_TrafficForML_CICFlowMeter.csv]=382636202
 [Wednesday-14-02-2018_TrafficForML_CICFlowMeter.csv]=358223333
 [Wednesday-21-02-2018_TrafficForML_CICFlowMeter.csv]=328893673
 [Wednesday-28-02-2018_TrafficForML_CICFlowMeter.csv]=209249758
)
ok=0
for f in "${!SIZE[@]}"; do
  have=$(stat -c %s "$f" 2>/dev/null || echo 0)
  if [ "$have" != "${SIZE[$f]}" ]; then
    echo "downloading $f"
    curl -fL --retry 8 --retry-delay 5 -C - -o "$f" "$URL/$f" || echo "FAILED $f"
  fi
  [ "$(stat -c %s "$f" 2>/dev/null)" = "${SIZE[$f]}" ] && ok=$((ok+1)) || echo "INCOMPLETE $f"
done
echo "DOWNLOAD: $ok of 10 files complete in $DATA/raw"
