#!/usr/bin/env python3
"""実在のお店のデモを、ジャンル別お手本から作る。

  python3 tools/formats/make_shop.py list
      → 使えるジャンル（お手本）の一覧
  python3 tools/formats/make_shop.py new <ジャンル名> <訪問日 YYYY-MM-DD> <slug>
      → tools/formats/shops/<訪問日>_<slug>.py を作る（お手本の設定をコピーし、
        place は demo-lp/<訪問日>/<slug>/place.json を読むように差し替える）
  python3 tools/formats/make_shop.py build <shopファイル>
      → demo-lp/<訪問日>/<slug>/index.html を作る。お手本の架空店舗の名前・電話・住所が
        残っていたら止まる（差し替え忘れ防止）

shop ファイルの中の文章（キャッチ・あいさつ・メニュー・料金・FAQ・お知らせ・駅からの道など）は
お手本の架空店舗のものなので、必ずお店の情報に書き換える。分からない情報は載せない（FAQは None にする）。
"""
import sys, re, json, importlib.util, pathlib
HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))


def load(path):
    spec = importlib.util.spec_from_file_location(pathlib.Path(path).stem.replace("-", "_"), path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


def cmd_list():
    rows = []
    for p in sorted((HERE / "genres").glob("*.py")):
        if p.stem.startswith("_"): continue
        m = load(p); rows.append((m.GROUP, m.ORDER, p.stem, m.LABEL, m.SLUG))
    for g, o, n, l, s in sorted(rows):
        print(f"{g}\t{n}\t{l}\t（お手本 https://dc-demo-sites.pages.dev/templates/{s}/）")


def cmd_new(genre, date, slug):
    src = (HERE / "genres" / f"{genre}.py").read_text(encoding="utf-8")
    a = src.index("\nplace = {"); b = src.index("\n}\n", a) + 3
    out_dir = f"demo-lp/{date}/{slug}"
    head = (f'"""実店舗デモ：{out_dir}（お手本 genres/{genre}.py から作成）\n'
            '文章はすべてお店に合わせて書き換えること。お手本の架空店舗の内容を残さない。\n'
            'トップ画像：その店の業態に似たフリー素材の画像を OUT/img/hero-wide.webp（16:9）・hero-tall.webp（縦長）に置くと自動で使う。実店舗の写真・生成画像は使わない。\n'
            'ほかの写真：photo("https://images.unsplash.com/…", "説明") を svg の代わりに渡す（出典は place.json の images）。\n'
            'SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""\n')
    body = src[src.index("from engine import *"):a]
    body += (f'\nimport json, pathlib\nOUT = "{out_dir}"\nTEMPLATE = "{genre}"\n'
             'place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))\n')
    body += src[b:]
    dst = HERE / "shops" / f"{date}_{slug}.py"
    dst.parent.mkdir(exist_ok=True)
    if dst.exists(): sys.exit(f"もうあります: {dst}")
    dst.write_text(head + body, encoding="utf-8")
    if not (ROOT / out_dir / "place.json").exists():
        print(f"注意: {out_dir}/place.json がまだありません。先に作ってください。")
    print(dst)


def cmd_build(path):
    m = load(path)
    tplm = load(HERE / "genres" / f"{m.TEMPLATE}.py")
    tpl = tplm.place
    out = ROOT / m.OUT
    if not m.G.get("hero_img") and (out / "img" / "hero-wide.webp").exists():
        tall = (out / "img" / "hero-tall.webp").exists()
        m.G["hero_img"] = {"wide": "img/hero-wide.webp", "tall": "img/hero-tall.webp" if tall else None,
                           "alt": f'{m.place["name"]}のイメージ写真'}
    if m.place.get("sns") and not m.G.get("sns"):
        m.G["sns"] = m.place["sns"]
    html = __import__("engine").page(m.G)
    html = __import__("kata").inject(html, m.G)  # 人気店サイトから学んだ型（G["kata"] に書いたものだけ）
    html, _ = __import__("sections").apply(html, getattr(tplm, "SLUG", ""))  # 項目を10〜12個に絞る（お知らせ・新着は外す）
    if getattr(m, "SORA", None):  # 参考デモ（Cafe Sora）のデザイン層
        html = __import__("sora").apply(html, m.G, m.SORA)
    html = __import__("engine").finalize(html, m.G)  # 共通UI：ハンバーガー・固定バーの出入り・横スクロール・マーキー
    html = __import__("backdrop").apply(html, getattr(m, "BACKDROP", None) or getattr(tplm, "BACKDROP", None), m.G)  # ジャンルの背景デザイン
    left = [v for v in (tpl["name"], tpl["phone"], tpl["address"].split("（")[0], "テスト用の架空店舗", "お手本用の架空店舗") if v and v in html]
    if left:
        sys.exit("NG お手本の架空店舗の情報が残っています: " + " / ".join(left))
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(html, encoding="utf-8")
    print(f"built {m.OUT}/index.html ({len(html)//1024}KB)  お手本: {m.TEMPLATE}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] == "list": cmd_list()
    elif a[0] == "new" and len(a) == 4: cmd_new(*a[1:])
    elif a[0] == "build" and len(a) == 2: cmd_build(a[1])
    else: sys.exit(__doc__)
