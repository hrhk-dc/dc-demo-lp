#!/usr/bin/env python3
"""Unsplash の写真を取ってきて、WebP（300KB以下）で <フォルダ>/img/ に保存する。

使い方:
  python3 tools/fetch_photo.py <フォルダ> <名前> <Unsplashの photo-… ID> <横幅> [縦横比 例 16:9]
  例) python3 tools/fetch_photo.py templates/food-sushi hero-wide 1562707786-7d2b807961c4 1600 16:9
      python3 tools/fetch_photo.py templates/food-sushi hero-tall 1562707786-7d2b807961c4 900 9:16
      python3 tools/fetch_photo.py templates/food-sushi work 1711991022613-63df8929f311 900 3:2
縦横比を指定すると中央で切り抜く（--focus 0.3 で左右・上下の寄せ位置を変えられる。0〜1、既定0.5）。
使ってよいのは Unsplash License（無料）の写真だけ。Unsplash+（plus.unsplash.com）は使わない。
出典は place.json の images（お手本は genres/<名前>.py の IMAGES）に残すこと。
"""
import io, sys, urllib.request
from pathlib import Path
from PIL import Image


def main():
    a = sys.argv[1:]
    focus = 0.5
    if "--focus" in a:
        i = a.index("--focus"); focus = float(a[i + 1]); del a[i:i + 2]
    if len(a) < 4: sys.exit(__doc__)
    out, name, pid, width = Path(a[0]), a[1], a[2], int(a[3])
    ratio = a[4] if len(a) > 4 else None
    url = f"https://images.unsplash.com/photo-{pid}?w={max(width * 2, 1800)}&q=85&fm=jpg"
    with urllib.request.urlopen(url, timeout=60) as r:
        im = Image.open(io.BytesIO(r.read())).convert("RGB")
    if ratio:
        rw, rh = map(float, ratio.split(":"))
        W, H = im.size
        if W / H > rw / rh:  # 横が余る
            nw = round(H * rw / rh); x = round((W - nw) * focus); im = im.crop((x, 0, x + nw, H))
        else:
            nh = round(W * rh / rw); y = round((H - nh) * focus); im = im.crop((0, y, W, y + nh))
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    (out / "img").mkdir(parents=True, exist_ok=True)
    for q in (80, 74, 68, 60, 52, 45):
        buf = io.BytesIO(); im.save(buf, "WEBP", quality=q, method=6)
        if buf.tell() <= 300_000: break
    dst = out / "img" / f"{name}.webp"
    dst.write_bytes(buf.getvalue())
    print(f"saved {dst} {im.width}x{im.height} {buf.tell() // 1024}KB")


if __name__ == "__main__":
    main()
