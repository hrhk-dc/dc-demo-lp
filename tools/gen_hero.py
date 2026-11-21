#!/usr/bin/env python3
"""Geminiでデモのトップ画像（横長・縦長）を作り、img/hero-wide.webp・hero-tall.webp に保存する。

使い方:
  python3 tools/gen_hero.py demo-lp/<訪問日>/<slug> "プロンプト"
  python3 tools/gen_hero.py demo-lp/<訪問日>/<slug> "プロンプト" --only wide
環境変数 GEMINI_API_KEY が必要（キーはリポジトリに書かない）。GEMINI_IMAGE_MODEL でモデルを変更できる。
保存後 place.json の images に出典（Gemini）を追記する。
"""
import base64, io, json, os, sys, urllib.request, urllib.error
from pathlib import Path
from PIL import Image

MODELS = [os.environ.get("GEMINI_IMAGE_MODEL"), "gemini-2.5-flash-image", "gemini-2.0-flash-preview-image-generation"]
SUFFIX = ("。プロの広告写真のような高品質な写真。浅い被写界深度、自然で温かい光、食欲や来店意欲をそそる質感。"
          "画像の中に文字・ロゴ・看板の文字・透かしを入れない。人物の顔は写さない。")
SIZES = {"wide": ("16:9", 1600, "hero-wide.webp"), "tall": ("9:16", 900, "hero-tall.webp")}


def call(model, prompt, ratio, key):
    body = {"contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"responseModalities": ["TEXT", "IMAGE"], "imageConfig": {"aspectRatio": ratio}}}
    req = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
        data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": key})
    with urllib.request.urlopen(req, timeout=180) as r:
        data = json.load(r)
    for c in data.get("candidates", []):
        for p in c.get("content", {}).get("parts", []):
            if "inlineData" in p:
                return base64.b64decode(p["inlineData"]["data"])
    raise RuntimeError("画像が返ってきませんでした: " + json.dumps(data, ensure_ascii=False)[:400])


def save_webp(raw, width, path, limit=300_000):
    im = Image.open(io.BytesIO(raw)).convert("RGB")
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    for q in (82, 75, 68, 60, 52, 45):
        buf = io.BytesIO(); im.save(buf, "WEBP", quality=q, method=6)
        if buf.tell() <= limit: break
    path.write_bytes(buf.getvalue())
    return im.size, buf.tell()


def main():
    a = sys.argv[1:]
    if len(a) < 2: sys.exit(__doc__)
    out, prompt = Path(a[0]), a[1]
    only = a[a.index("--only") + 1] if "--only" in a else None
    key = os.environ.get("GEMINI_API_KEY") or sys.exit("GEMINI_API_KEY が設定されていません")
    (out / "img").mkdir(parents=True, exist_ok=True)
    made = []
    for name, (ratio, width, fn) in SIZES.items():
        if only and name != only: continue
        last = None
        for model in [m for m in MODELS if m]:
            try:
                raw = call(model, prompt + SUFFIX, ratio, key); break
            except urllib.error.HTTPError as e:
                last = f"{model}: HTTP {e.code} {e.read().decode()[:300]}"
            except Exception as e:
                last = f"{model}: {e}"
        else:
            sys.exit("生成に失敗しました\n" + str(last))
        size, b = save_webp(raw, width, out / "img" / fn)
        print(f"saved img/{fn} {size[0]}x{size[1]} {b//1024}KB ({model})")
        made.append({"use": "トップ", "url": f"img/{fn}", "source": f"Gemini（{model}）で生成", "prompt": prompt})
    pj = out / "place.json"
    if pj.exists():
        place = json.loads(pj.read_text(encoding="utf-8"))
        imgs = [i for i in place.get("images", []) if i.get("url") not in {m["url"] for m in made}]
        place["images"] = made + imgs
        pj.write_text(json.dumps(place, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
