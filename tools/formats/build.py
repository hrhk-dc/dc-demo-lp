#!/usr/bin/env python3
"""ジャンル別お手本デモを作る。
  python3 tools/formats/build.py sushi        → templates/<slug>/index.html, place.json
  python3 tools/formats/build.py all
各ジャンルは genres/<名前>.py に G（設定）と SLUG・LABEL・GROUP・ORDER を持つ。
写真を使うお手本は templates/<slug>/img/ に画像を置き（tools/fetch_photo.py）、出典を IMAGES に書く。
"""
import sys, json, importlib, pathlib
HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
import engine

def __cd(cd):
    """マーキー用の定休日の文。「なし（…）」は「定休日なし（…）」、不定休はそのまま"""
    if cd.startswith("なし"):
        return "定休日なし" + cd[2:]
    if "不定休" in cd:
        return cd
    return cd and f"{cd}は定休日"

def build(name):
    m = importlib.import_module(f"genres.{name}")
    out = ROOT / "templates" / m.SLUG
    # トップ画像（img/hero-wide.webp・hero-tall.webp）があれば自動で使う
    if not m.G.get("hero_img") and (out / "img" / "hero-wide.webp").exists():
        m.G["hero_img"] = {"wide": "img/hero-wide.webp",
                           "tall": "img/hero-tall.webp" if (out / "img" / "hero-tall.webp").exists() else None,
                           "alt": m.G.get("hero_alt") or f'{m.G["place"]["name"]}のイメージ写真'}
    html = engine.page(m.G)
    import kata
    html = kata.inject(html, m.G)  # 人気店サイトから学んだ型（G["kata"] に書いたものだけ）
    import sections
    html, _gone = sections.apply(html, m.SLUG)  # 項目を10〜12個に絞る（お知らせ・新着は外す）
    if getattr(m, "SORA", None):  # 参考デモ（Cafe Sora）のデザイン層
        import sora
        html = sora.apply(html, m.G, m.SORA)
    if not m.G.get("mq"):  # マーキー（お店の特徴）：エリア・キャッチ・定休日から作る
        import re as __re
        P = m.G["place"]; cp = __re.sub(r"<[^>]+>", "", (m.G.get("catch") or "").replace("<br>", "")).strip()
        m.G["mq"] = [x for x in (__re.sub(r"[　 ]+", "　", m.G.get("area_line", "")), cp, __cd(P.get("closed_days") or "")) if x]
    html = engine.finalize(html, m.G)  # 共通UI：ハンバーガー・固定バーの出入り・スクロール連動・マーキー・横スワイプ
    import backdrop
    html = backdrop.apply(html, getattr(m, "BACKDROP", None), m.G)  # ジャンルごとの背景デザイン（質感・模様・光）
    if m.G.get("kanji_num"):  # 時間・電話番号以外の数字を漢数字にする
        import kanji_num
        html = kanji_num.convert(html)
    # 流れるお知らせ（ティッカー）は載せない
    import re as _re
    html = _re.sub(r'<div class="ticker".*?</div></div>', "", html, flags=_re.S)
    html = html.replace("円・", "円・<wbr>")
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(html, encoding="utf-8")
    meta = dict(m.G["place"])
    if getattr(m, "IMAGES", None): meta["images"] = m.IMAGES  # 写真の出典
    if m.G.get("kata"): meta["images"] = list(meta.get("images") or []) + kata.credits(m.G, meta.get("images") or [])
    meta["template"] = {"genre": m.LABEL, "group": m.GROUP, "order": m.ORDER, "research": getattr(m, "RESEARCH", [])}
    (out / "place.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"built {m.SLUG} ({len(html)//1024}KB)")
    return out

if __name__ == "__main__":
    names = sys.argv[1:]
    if names == ["all"]:
        names = sorted(p.stem for p in (HERE / "genres").glob("*.py") if not p.stem.startswith("_"))
    for n in names: build(n)
