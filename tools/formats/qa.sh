#!/bin/sh
# 使い方: sh tools/formats/qa.sh <slug>          → お手本 templates/<slug> をチェック
#        sh tools/formats/qa.sh demo-lp/<日付>/<slug> → 実店舗デモをチェック
# 機械チェック＋スクショ（/tmp/qa/<最後の名前>/ に sheet.png など）
case "$1" in */*) D=/home/claude/dc-demo-lp/$1;; *) D=/home/claude/dc-demo-lp/templates/$1;; esac
set -- "$(basename $1)"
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
W=300;r=W/w;full=im.resize((W,int(h*r)));H=1900;cols=(full.size[1]+H-1)//H
sheet=Image.new("RGB",(W*cols+10*(cols-1),H),"white")
for i in range(cols): sheet.paste(full.crop((0,i*H,W,min(full.size[1],(i+1)*H))),(i*(W+10),0))
sheet.save(f"/tmp/qa/{s}/sheet.png");print("shots",h//4000+1,"cols",cols)
PY
rm -rf $D/_shots
