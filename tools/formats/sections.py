"""お手本の項目（セクション）を10〜12個に絞る。

DROP にお手本（SLUG）ごとに外す項目の id を書く。毎日の更新が要るお知らせ・新着（k-updates・k-arrivals）は全お手本で外す。
外した項目へのリンクは FALLBACK の項目へつなぎ替え、つなぎ先が無いリンクとハンバーガーの項目は消す。
"""
import re

ALWAYS = ["k-updates", "k-arrivals"]
DROP = {
    "build-koumuten": ["work", "area"], "build-tosou": ["seats", "work"], "build-gaikou": ["seats", "work"],
    "beauty-hair": ["k-slider", "k-people", "work", "seats", "first"],
    "beauty-nail": ["first"], "beauty-esthe": ["first"],
    "apparel-select": ["first"], "apparel-furugi": ["first"], "apparel-kutsu": ["first"], "apparel-gofuku": ["seats"],
    "food-bakery": ["work"], "food-bistro": ["work"], "food-chuka": ["work"], "food-soba": ["work"],
    "food-cafe": ["work", "seats"], "food-izakaya": ["work", "seats"], "food-sushi": ["work", "seats"],
    "food-teishoku": ["work", "seats"], "food-yakiniku": ["work", "seats"], "food-yakitori": ["work", "seats"],
    "food-ramen": ["work", "first"], "food-snack": ["first"],
    "seitai-relax": ["work", "first"], "seitai-seikotsu": ["work", "first"],
    "fudosan-chintai": ["seats", "first", "work"], "fudosan-baibai": ["seats", "first", "work"],
    "seitai-seitai": ["first"], "seitai-shinkyu": ["first"],
    "build-setsubi": ["work", "strengths", "seats"], "build-kaitai": ["work", "strengths", "seats", "first"],
    "school-juku": ["seats", "work", "strengths"], "other-hanyou": ["seats", "work"],
}
FALLBACK = {"seats": "k-anshin", "first": "k-anshin", "work": "strengths", "k-people": "staff",
            "k-slider": "k-kanban", "k-arrivals": "menu"}


def _cut(html, sid):
    m = re.search(r'<section class="[^"]*" id="%s">' % re.escape(sid), html)
    if not m:
        return html, False
    i, depth = m.end(), 1
    for t in re.finditer(r"<(/?)section\b", html[i:]):
        depth += -1 if t.group(1) else 1
        if depth == 0:
            end = i + t.start() + len("</section>")
            return html[:m.start()] + html[end:].lstrip(), True
    return html, False


def apply(html, slug):
    drop = ALWAYS + DROP.get(slug, [])
    gone = []
    for sid in drop:
        html, ok = _cut(html, sid)
        if ok:
            gone.append(sid)
    ids = set(re.findall(r'<section class="[^"]*" id="([^"]+)"', html))
    for sid in gone:
        fb = FALLBACK.get(sid)
        if fb and fb in ids:
            # ページ内ナビ（タブ）の項目は消し、本文のリンクはつなぎ替える
            html = re.sub(r'<li><a href="#%s">.*?</a></li>' % re.escape(sid), "", html, flags=re.S)
            html = html.replace(f'href="#{sid}"', f'href="#{fb}"')
        else:
            html = re.sub(r'<li><a href="#%s">.*?</a></li>' % re.escape(sid), "", html, flags=re.S)
            html = html.replace(f'href="#{sid}"', 'href="#reserve"')
    return html, gone
