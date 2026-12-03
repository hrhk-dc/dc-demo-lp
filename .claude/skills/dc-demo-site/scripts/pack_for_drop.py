#!/usr/bin/env python3
"""Netlify にブラウザ経由で上げるためのzipを作り、転記用に分割する。

使い方: python3 pack_for_drop.py out/<slug> [--chunk 4600]
出力:   out/<slug>/_drop/site.zip       … 公開するzip（index.html, robots.txt, _headers）
        out/<slug>/_drop/c0.txt, c1.txt … base64を分割したもの
        画面に各片と全体の SHA-256（先頭16桁）を表示

ブラウザ側では、各片を window.__d[i] に入れて片ごとのハッシュを照合し、
最後に全体のハッシュが一致した時だけ input[type=file] にセットする（SKILL.md の手順8）。
"""
import argparse
import base64
import hashlib
import io
import sys
import zipfile
from pathlib import Path

ROBOTS = "User-agent: *\nDisallow: /\n"
HEADERS = "/*\n  X-Robots-Tag: noindex\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dir")
    ap.add_argument("--chunk", type=int, default=4600)
    a = ap.parse_args()
    d = Path(a.dir)
    for f in ("index.html",):
        if not (d / f).exists():
            sys.exit(f"{d / f} がありません")
    out = d / "_drop"
    out.mkdir(exist_ok=True)
    for old in out.glob("c*.txt"):
        old.unlink()
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        z.write(d / "index.html", "index.html")
        z.writestr("robots.txt", ROBOTS)
        z.writestr("_headers", HEADERS)
    data = buf.getvalue()
    (out / "site.zip").write_bytes(data)
    b64 = base64.b64encode(data).decode()
    chunks = [b64[i:i + a.chunk] for i in range(0, len(b64), a.chunk)]
    for i, c in enumerate(chunks):
        (out / f"c{i}.txt").write_text(c)
        print(f"c{i}.txt  sha256={hashlib.sha256(c.encode()).hexdigest()[:16]}")
    print(f"zip {len(data)} bytes / {len(chunks)} chunks / sha256={hashlib.sha256(data).hexdigest()[:16]}")


if __name__ == "__main__":
    main()
