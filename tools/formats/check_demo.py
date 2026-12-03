#!/usr/bin/env python3
"""デモサイトの必須項目・禁止表現をチェックする。

使い方: python3 check_demo.py out/<slug>
  out/<slug>/index.html, place.json を読む（提案シートは作らない）。
  NG が1つでもあれば終了コード1。
"""
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

BANNED = [
    "必ず", "確実に", "保証します", "売上アップ", "売上が上が", "集客アップ", "お客様が増え",
    "客数が増え", "効果があります", "治ります", "改善します", "完治",
    "極上", "至福", "こだわり抜いた",
]
AI_FONTS = ["Inter", "Roboto", "Arial", "Space Grotesk", "Poppins", "Montserrat"]


class TextOf(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self.skip += 1

    def handle_endtag(self, tag):
        if tag in ("script", "style") and self.skip:
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)


def visible_text(html: str) -> str:
    p = TextOf()
    p.feed(html)
    return re.sub(r"\s+", "", "".join(p.parts))


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    d = Path(sys.argv[1])
    results = []

    def check(ok, label, detail=""):
        results.append((bool(ok), label, detail))

    idx, pj = d / "index.html", d / "place.json"
    check(idx.exists(), "index.html がある")
    check(pj.exists(), "place.json がある")
    if not idx.exists():
        report(results)
    place = json.loads(pj.read_text(encoding="utf-8")) if pj.exists() else {}
    html = idx.read_text(encoding="utf-8")
    text = visible_text(html)
    norm = lambda s: re.sub(r"\s+", "", s or "")

    # 基本
    check('name="viewport"' in html, "viewport の指定")
    check(re.search(r'<html[^>]*lang="ja"', html), 'lang="ja"')
    check("<title>" in html and place.get("name") and place["name"] in html.split("</title>")[0], "title に店名")
    check(place.get("name") and norm(place["name"]) in text, "本文に店名", place.get("name") or "")

    # 電話
    digits = place.get("phone_digits")
    if digits:
        check(f'href="tel:{digits}"' in html, "電話のタップ発信リンク", f"tel:{digits}")
        check(place.get("phone") and norm(place["phone"]) in text, "電話番号の表示", place.get("phone") or "")
    else:
        # 電話が未掲載の店は、電話ボタンを出さずGoogleマップへ誘導する（架空の番号は載せない）
        check("tel:None" not in html and "tel:null" not in html, "電話番号が未掲載の店：壊れた tel: リンクがない")

    # 地図・営業時間・住所
    check(re.search(r'href="https://(www\.)?(maps\.google\.|google\.[a-z.]+/maps|maps\.app\.goo\.gl)', html), "Googleマップへのリンク")
    if place.get("address"):
        addr_core = norm(place["address"])[:8]
        check(addr_core in text, "住所の表示", addr_core + "…")
    if place.get("hours"):
        first = next((h["text"] for h in place["hours"] if h.get("text") and "定休" not in h["text"]), None)
        if first:
            check(norm(first) in text, "営業時間の表示", first)
    else:
        check("お店にご確認ください" in text or "営業時間" in text, "営業時間（不明時の案内文）")

    # 社内ルール
    check("サンプル" in text, "『サンプル』の表記")
    check("株式会社DC" in text, "『株式会社DC』の表記")
    imgs = re.findall(r"<img\b[^>]*>", html, re.I)
    is_shop = "demo-lp" in d.resolve().parts  # 実店舗デモ（お手本 templates/ は写真なしでよい）
    hero = re.search(r'<picture class="fv-bg">[\s\S]*?<img[^>]*fetchpriority="high"', html)
    if is_shop:
        check(hero, "トップ画像（img/hero-* を picture＋fetchpriority=high で表示）")
    bad_attr = [i for i in imgs if not (re.search(r'\balt="[^"]+"', i) and "width=" in i and "height=" in i)]
    check(not bad_attr, "全画像に alt・width・height", f"{len(bad_attr)}個不足" if bad_attr else "")
    nolazy = [i for i in imgs if 'fetchpriority="high"' not in i and 'loading="lazy"' not in i]
    check(not nolazy, "トップ以外の画像は loading=lazy", f"{len(nolazy)}個" if nolazy else "")
    srcs = re.findall(r'(?:src|srcset)="([^"]+)"', html) + re.findall(r"url\((?!['\"]?data:)(?!#)['\"]?([^)'\"]+)", html)
    ALLOWED = ("images.unsplash.com", "images.pexels.com", "pixabay.com")
    ext = [u for u in srcs if u.startswith("http") and re.search(r"\.(jpe?g|png|webp|gif|avif)|unsplash|pexels|pixabay|googleusercontent|ggpht", u, re.I) and not any(x in u for x in ALLOWED)]
    check(not ext, "画像の出どころが許可リスト内（自前 img/・Unsplash・Pexels・Pixabay）", ", ".join(ext[:3]))
    check(not re.search(r"googleusercontent\.com|ggpht\.com", html), "Googleの写真を使っていない")
    big_files = [f.name for f in (d / "img").glob("*") if f.stat().st_size > 300_000] if (d / "img").exists() else []
    check(not big_files, "画像ファイル1枚300KB以下", "、".join(big_files))
    check(not imgs or place.get("images"), "place.json の images に写真の出典")
    hit = [w for w in BANNED if w in text]
    check(not hit, "禁止表現なし（index）", "、".join(hit))
    fonts = [f for f in AI_FONTS if re.search(rf"family={f.replace(' ', '[+ ]')}\b|font-family:[^;]*\b{f}\b", html)]
    check(not fonts, "AIっぽい定番フォントを使っていない", "、".join(fonts))
    check("position:fixed" in html.replace(" ", "") and ("tel:" in html or not digits), "固定の電話ボタン（電話未掲載の店は固定バーのみ）")
    check("prefers-reduced-motion" in html, "reduced-motion への配慮")
    check("application/ld+json" in html, "構造化データ(JSON-LD)")

    # 魅せる機能（features.md）
    illus = re.findall(r'<svg[^>]*role="img"[^>]*aria-label="[^"]*イメージ', html)
    check(not imgs or "写真はイメージです" in text or "イラストはイメージです" in text or "お店の外観の写真をもとにしています" in text, "『写真はイメージです』の注記")
    check(not illus or "イラストはイメージです" in text or "お店の外観の写真をもとにしています" in text, "『イラストはイメージです』の注記（SVGを残した時）")
    if place.get("hours"):
        check('id="status"' in html and "Asia/Tokyo" in html, "営業中バッジ（日本時間で判定）")
    check("output=embed" in html, "地図の埋め込み")
    if is_shop:  # 実店舗デモは、プラン名のタグを出さない（2026-12 方針）
        check("万円プラン" not in text, "実店舗デモにプラン名のタグがない")
    else:
        check("5万円プランの機能イメージ" in text or "五万円プランの機能イメージ" in text or "data-noreserve" in html, "予約イメージ（5万円プランのタグ）")
        check("3万円プランの機能イメージ" in text or "三万円プランの機能イメージ" in text, "LINEイメージ（3万円プランのタグ）")
    check(html.count("<details") >= 4, "よくある質問（4問以上）", f"{html.count('<details')}問")
    check("navigator.share" in html, "友だちに送るボタン")
    sns = re.findall(r'class="sns-i"[^>]*aria-label="([^"（]+)', html)
    check(len(sns) >= 5 and "Instagram" in sns and "LINE" in sns and "連携イメージ" in text, "フッターのSNSロゴ（5種以上）と『連携イメージ』", "、".join(sns))
    check(re.search(r'<meta[^>]*name="robots"[^>]*noindex', html), "noindex の指定")
    check('property="og:title"' in html and (not hero or 'property="og:image"' in html), "OGP（og:title、トップ画像があれば og:image）")
    big = [m for m in re.findall(r'<svg[^>]*role="img"[^>]*>[\s\S]*?</svg>', html) if "イメージ" in m and len(m) > 1500]
    check(not big, "残したSVGイラストがシンプル（1枚1500文字以内）", f"{len(big)}枚が大きい")


    # ---- 品質ゲート：土台にしたお手本（templates/<slug>/）と比べて骨組みになっていないか ----
    if is_shop:
        template_gate(d, html, text, place, check)

    report(results)


def metrics(html: str) -> dict:
    """ページの『中身の量』。セクション・画像・本文・仕掛けのJS・質問数など"""
    scripts = "".join(re.findall(r"<script\b[^>]*>([\s\S]*?)</script>", html))
    return {
        "section_ids": re.findall(r'<section\b[^>]*\bid="([^"]+)"', html),
        "imgs": len(re.findall(r"<img\b", html)),
        "text": len(visible_text(html)),
        "faq": html.count("<details"),
        "js": len(scripts),
        "unfilled": visible_text(html).count("確認して記入"),
    }


# 土台より下回ってはいけない割合（これ未満は不合格＝作り直し）
GATE_RATIO = {"imgs": 0.8, "text": 0.8, "js": 0.7, "faq": 0.8}


def template_gate(d, html, text, place, check):
    tslug = place.get("template_slug")
    tdir = Path(__file__).resolve().parents[2] / "templates" / str(tslug)
    check(tslug and (tdir / "index.html").exists(), "品質ゲート：土台のお手本が place.json の template_slug で特定できる",
          str(tslug) + "（make_shop.py で作ること。ゼロから作った簡易版は公開しない）")
    if not (tslug and (tdir / "index.html").exists()):
        return
    base = metrics((tdir / "index.html").read_text(encoding="utf-8"))
    cur = metrics(html)
    missing = [i for i in base["section_ids"] if i not in cur["section_ids"]]
    check(not missing, f"品質ゲート：お手本の全セクションがある（{len(cur['section_ids'])}/{len(base['section_ids'])}）", "足りない: " + "、".join(missing))
    for k, label in (("imgs", "画像枚数"), ("text", "本文量"), ("js", "機能のJS量"), ("faq", "よくある質問の数")):
        need = int(base[k] * GATE_RATIO[k])
        check(cur[k] >= need, f"品質ゲート：{label}がお手本の{int(GATE_RATIO[k]*100)}%以上（{cur[k]}／お手本{base[k]}）",
              f"{need}以上必要。写真・文章をお手本と同じ量まで入れて作り直す")
    allow = base["unfilled"] + 2
    check(cur["unfilled"] <= allow, f"品質ゲート：『お店に確認して記入します』が多すぎない（{cur['unfilled']}箇所／お手本{base['unfilled']}）",
          "空欄で済ませず、ジャンルに合うサンプル内容を『表示例』として入れる")
    check("表示例" in text, "品質ゲート：サンプル内容に『表示例』の注記がある")


def report(results):
    ng = [r for r in results if not r[0]]
    for ok, label, detail in results:
        print(("OK " if ok else "NG ") + label + (f"  ({detail})" if detail else ""))
    print(f"\n{len(results) - len(ng)}/{len(results)} OK")
    sys.exit(1 if ng else 0)


if __name__ == "__main__":
    main()
