#!/bin/sh
# 使い方: sh tools/formats/qa.sh <slug>   → 機械チェック＋スクショ（/tmp/qa/<slug>/ に分割画像）
D=/home/claude/dc-demo-lp/templates/$1
python3 /home/claude/dc-demo-lp/tools/formats/check_demo.py $D | grep -E "NG|OK$|/"
python3 /home/claude/dc-demo-lp/tools/formats/screenshot.py $D >/dev/null 2>&1
mkdir -p /tmp/qa/$1 && rm -f /tmp/qa/$1/*
python3 - "$D" "$1" <<'PY'
import sys
from PIL import Image
d,s=sys.argv[1],sys.argv[2]
im=Image.open(d+"/_shots/index_mobile.png");w,h=im.size
for i,y in enumerate(range(0,h,4000)):
    c=im.crop((0,y,w,min(h,y+4000)));c.resize((w//2,c.size[1]//2)).save(f"/tmp/qa/{s}/m{i}.png")
dk=Image.open(d+"/_shots/index_desktop.png");H=min(dk.size[1],4200)
dk.crop((0,0,1440,H)).resize((720,H//2)).save(f"/tmp/qa/{s}/d0.png")
print("shots",h//4000+1)
PY
rm -rf $D/_shots
