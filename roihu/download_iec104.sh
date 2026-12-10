#!/bin/bash
# IEC 60870-5-104 Intrusion Detection Dataset (Zenodo 7108614, CC BY 4.0): 12 attack captures, 1.1 GB.
# Run on a login node:  nohup bash roihu/download_iec104.sh > logs/iec104.log 2>&1 &
set -o pipefail
cd "$(dirname "$0")/.."
source roihu/env.sh
D=$DATA/iec104; mkdir -p "$D/7z" "$D/raw"; cd "$D/7z"
URL="https://zenodo.org/records/7108614/files"
FILES="20200425_UOWM_IEC104_Dataset_m_sp_na_1_DoS 20200426_UOWM_IEC104_Dataset_c_ci_na_1
20200426_UOWM_IEC104_Dataset_c_ci_na_1_DoS 20200427_UOWM_IEC104_Dataset_c_se_na_1
20200428_UOWM_IEC104_Dataset_c_sc_na_1 20200428_UOWM_IEC104_Dataset_c_se_na_1_DoS
20200429_UOWM_IEC104_Dataset_c_sc_na_1_DoS 20200605_UOWM_IEC104_Dataset_c_rd_na_1
20200605_UOWM_IEC104_Dataset_c_rd_na_1_DoS 20200606_UOWM_IEC104_Dataset_c_rp_na_1
20200606_UOWM_IEC104_Dataset_c_rp_na_1_DoS 20200608_UOWM_IEC104_Dataset_mitm_drop"
for f in $FILES; do
  [ -s "$f.7z" ] || curl -fL --retry 8 --retry-delay 5 -C - -o "$f.7z" "$URL/$f.7z?download=1" || echo "FAILED $f"
done
curl -fsL -o ReadMe.pdf "$URL/ReadMe.pdf?download=1" || true
# extract: 7z/7za if present, otherwise py7zr in the GPU venv
if command -v 7z >/dev/null; then X="7z x -y -o"; elif command -v 7za >/dev/null; then X="7za x -y -o"; else X=""; fi
for f in $FILES; do
  [ -d "$D/raw/$f" ] && continue
  if [ -n "$X" ]; then $X"$D/raw/$f" "$f.7z" >/dev/null; else
    "$VENV/bin/python" -c "import py7zr" 2>/dev/null || "$VENV/bin/pip" install -q py7zr
    "$VENV/bin/python" -c "import py7zr,sys; py7zr.SevenZipFile(sys.argv[1]).extractall(sys.argv[2])" "$f.7z" "$D/raw/$f"
  fi && echo "extracted $f"
done
echo "IEC104 DOWNLOAD DONE: $(ls -d $D/raw/*/ | wc -l) of 12 captures in $D/raw"
