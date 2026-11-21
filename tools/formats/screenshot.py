#!/usr/bin/env python3
"""デモをスマホ幅とPC幅でスクリーンショットする（Playwright MCP が無い時用）。

使い方: python3 screenshot.py out/<slug>
  → out/<slug>/_shots/ に index_mobile.png, index_desktop.png
準備: pip install playwright && python3 -m playwright install chromium
      （Chrome が入っていれば CHROME_PATH=/path/to/chrome でも可）
"""
import os
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

SHOTS = [
    ("index.html", "index_mobile.png", {"width": 390, "height": 844}, True),
    ("index.html", "index_desktop.png", {"width": 1440, "height": 900}, False),
]


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    d = Path(sys.argv[1]).resolve()
    outdir = d / "_shots"
    outdir.mkdir(exist_ok=True)
    with sync_playwright() as p:
        kw = {}
        if os.environ.get("CHROME_PATH"):
            kw["executable_path"] = os.environ["CHROME_PATH"]
        browser = p.chromium.launch(**kw)
        for src, name, vp, mobile in SHOTS:
            f = d / src
            if not f.exists():
                continue
            ctx = browser.new_context(viewport=vp, device_scale_factor=2 if mobile else 1,
                                      is_mobile=mobile, has_touch=mobile)
            page = ctx.new_page()
            page.goto(f.as_uri(), wait_until="networkidle")
            page.wait_for_timeout(1500)  # Webフォントと読み込み演出を待つ
            # loading="lazy" の写真を読み込ませるため、下まで一度スクロールしてから戻る
            page.evaluate("""async()=>{for(let y=0;y<document.body.scrollHeight;y+=600){window.scrollTo(0,y);await new Promise(r=>setTimeout(r,60))}window.scrollTo(0,0);
              for(const i of document.images){i.loading="eager";try{await i.decode()}catch(e){}}}""")
            page.wait_for_load_state("networkidle")
            page.wait_for_timeout(800)
            page.screenshot(path=str(outdir / name), full_page=True)
            ctx.close()
            print("saved", outdir / name)
        browser.close()


if __name__ == "__main__":
    main()
