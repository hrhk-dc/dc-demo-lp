#!/usr/bin/env python3
"""Pexels の写真を取ってきて WebP（300KB以下）で <フォルダ>/img/ に保存する（商用利用可・クレジット不要）。
  python3 tools/fetch_pexels.py <フォルダ> <名前> <PexelsのID> <横幅> [縦横比 例 16:9] [--focus 0.3]
出典は place.json の images（お手本は genres/<名前>.py の IMAGES）に残す。"""
import io, sys, urllib.request
from pathlib import Path
from PIL import Image

def main():
    a = sys.argv[1:]; focus = 0.5
    if "--focus" in a:
        i = a.index("--focus"); focus = float(a[i + 1]); del a[i:i + 2]
    if len(a) < 4: sys.exit(__doc__)
    out, name, pid, width = Path(a[0]), a[1], a[2], int(a[3]); ratio = a[4] if len(a) > 4 else None
    url = f"https://images.pexels.com/photos/{pid}/pexels-photo-{pid}.jpeg?auto=compress&cs=tinysrgb&w={max(width*2,1800)}"
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=60) as r:
        im = Image.open(io.BytesIO(r.read())).convert("RGB")
    if ratio:
        rw, rh = map(float, ratio.split(":")); W, H = im.size
        if W / H > rw / rh: nw = round(H * rw / rh); x = round((W - nw) * focus); im = im.crop((x, 0, x + nw, H))
        else: nh = round(W * rh / rw); y = round((H - nh) * focus); im = im.crop((0, y, W, y + nh))
    if im.width > width: im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    (out / "img").mkdir(parents=True, exist_ok=True)
    for q in (80, 74, 68, 60, 52, 45):
        buf = io.BytesIO(); im.save(buf, "WEBP", quality=q, method=6)
        if buf.tell() <= 300_000: break
    (out / "img" / f"{name}.webp").write_bytes(buf.getvalue())
    print(f"{out}/img/{name}.webp {im.size} {buf.tell()//1024}KB")

if __name__ == "__main__": main()
