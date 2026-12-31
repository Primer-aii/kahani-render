#!/bin/bash
# native 1440x2560 / 60 fps in 160-frame parts; finished parts are kept, so a rerun resumes
P=${1:-parts}; PY=${2:-python}; mkdir -p "$P"; N=$($PY -W ignore -c "import json;print(len(json.load(open('../scene/camera.json'))))")
for ((a=0;a<N;a+=160)); do f=$(printf "%s/p%05d.mkv" "$P" $a); [ -f "$f" ] || { $PY -W ignore render.py frames $a $((a+160)) "$f.tmp.mkv" && mv "$f.tmp.mkv" "$f"; }; done
echo ALLDONE
