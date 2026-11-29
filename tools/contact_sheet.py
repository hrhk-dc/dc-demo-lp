#!/usr/bin/env python3
"""Pexels の候補ID（番号つき）を1枚の一覧画像にする。選ぶ時に目で見るため。
  python3 tools/contact_sheet.py /tmp/sheet.png 1234567 2345678 ..."""
import io, sys, urllib.request
from PIL import Image, ImageDraw
ids = sys.argv[2:]; T = 260; cols = 5
rows = (len(ids) + cols - 1) // cols
sheet = Image.new("RGB", (cols * T, rows * T), "white"); d = ImageDraw.Draw(sheet)
for n, pid in enumerate(ids):
    try:
        u = f"https://images.pexels.com/photos/{pid}/pexels-photo-{pid}.jpeg?auto=compress&cs=tinysrgb&w=400"
        im = Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=40).read())).convert("RGB"); im.thumbnail((T - 4, T - 4))
        x, y = (n % cols) * T, (n // cols) * T; sheet.paste(im, (x + 2, y + 2))
        d.rectangle((x + 2, y + 2, x + 120, y + 18), fill="black"); d.text((x + 6, y + 4), f"{n+1}:{pid}", fill="white")
    except Exception as e: print("skip", pid, e)
sheet.save(sys.argv[1]); print(sys.argv[1], len(ids))
