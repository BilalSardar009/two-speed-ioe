#!/bin/bash
# DNP3 Intrusion Detection Dataset (Zenodo 7348493, CC BY 4.0, Radoglou-Grammatikis et al.): 9 DNP3 attacks, 194 MB 7z.
# Run on a login node:  bash roihu/download_dnp3.sh
set -o pipefail
cd "$(dirname "$0")/.."
source roihu/env.sh
D=$DATA/dnp3; mkdir -p "$D/7z" "$D/raw"; cd "$D/7z"
URL="https://zenodo.org/records/7348493/files"
F=DNP3_Intrusion_Detection_Dataset_Final
[ -s "$F.7z" ] || curl -fL --retry 8 --retry-delay 5 -C - -o "$F.7z" "$URL/$F.7z?download=1" || { echo "DOWNLOAD FAILED"; exit 1; }
curl -fsL -o Readme.pdf "$URL/DNP3_Intrusion_Detection_Dataset_Readme.pdf?download=1" || true
echo "md5 (expected 880a3e13cef99706e671a47f767b224d): $(md5sum $F.7z | cut -d' ' -f1)"
if [ -z "$(ls -A $D/raw)" ]; then
  if command -v 7z >/dev/null; then 7z x -y -o"$D/raw" "$F.7z" >/dev/null
  elif command -v 7za >/dev/null; then 7za x -y -o"$D/raw" "$F.7z" >/dev/null
  else
    "$VENV/bin/python" -c "import py7zr" 2>/dev/null || "$VENV/bin/pip" install -q py7zr
    "$VENV/bin/python" -c "import py7zr,sys; py7zr.SevenZipFile(sys.argv[1]).extractall(sys.argv[2])" "$F.7z" "$D/raw"
  fi
fi
echo "DNP3 DOWNLOAD DONE: $(find $D/raw -name '*.csv' | wc -l) CSV files under $D/raw"
