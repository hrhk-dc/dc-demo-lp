"""実店舗デモ：demo-lp/2026-11-30/salt-moon-toda-r5j3（お手本 genres/bakery.py から作成）
文章はすべてお店に合わせて書き換えること。お手本の架空店舗の内容を残さない。
トップ画像：Geminiで作った画像を OUT/img/hero-wide.webp（16:9）・hero-tall.webp（縦長）に置くと自動で使う。
ほかの写真：photo("https://images.unsplash.com/…", "説明") を svg の代わりに渡す（出典は place.json の images）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "food-bakery", "パン・洋菓子・和菓子", "飲食店", 80
RESEARCH = ["パン アンコール（静岡新聞）", "スマイリングベーカリー にこにこ（取り置き予約）", "静岡の町のパン屋（静岡新聞）", "Wixのカフェ・ベーカリーテンプレート", "カフェ・焼き菓子の調査（food-cafe と共通）"]

import json, pathlib
OUT = "demo-lp/2026-11-30/salt-moon-toda-r5j3"
TEMPLATE = "bakery"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="8"/><feDisplacementMap in="SourceGraphic" scale="1.5"/></filter>'
 '<linearGradient id="gCrust" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#D8913E"/><stop offset="1" stop-color="#A55F22"/></linearGradient>'
 '<linearGradient id="gCroi" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E7A54C"/><stop offset="1" stop-color="#B66A26"/></linearGradient>'
 '<symbol id="shoku" viewBox="0 0 160 120"><path d="M20 110V54q0-40 30-40h60q30 0 30 40v56z" fill="url(#gCrust)" stroke="#4A2E1E" stroke-width="3"/><path d="M36 50q0-24 22-24M76 50q0-24 22-24" stroke="#F2C98A" stroke-width="4" fill="none" opacity=".6"/><path d="M20 110h120" stroke="#4A2E1E" stroke-width="3"/></symbol>'
 '<symbol id="croi" viewBox="0 0 160 100"><path d="M10 70Q40 20 80 20t70 50q-20 10-30 0-10-30-40-30t-40 30q-10 10-30 0z" fill="url(#gCroi)" stroke="#4A2E1E" stroke-width="3"/>' + "".join(f'<path d="M{x} {y}q6 14 0 30" stroke="#8A4A1A" stroke-width="2" fill="none"/>' for x, y in [(50,34),(66,26),(82,24),(98,26),(114,34)]) + '</symbol>'
 '<symbol id="shio" viewBox="0 0 160 100"><path d="' + blob(80, 56, 64, 30, 12, .05, 3) + '" fill="url(#gCroi)" stroke="#4A2E1E" stroke-width="3"/>' + "".join(f'<path d="M{40+i*20} 36q10 20 4 40" stroke="#8A4A1A" stroke-width="2" fill="none"/>' for i in range(5)) + "".join(f'<rect x="{x}" y="{y}" width="3" height="3" fill="#fff"/>' for x, y in [(60,40),(84,36),(104,44),(74,52),(96,30)]) + '</symbol>'
 '<symbol id="anpan" viewBox="0 0 160 100"><ellipse cx="80" cy="62" rx="62" ry="32" fill="url(#gCrust)" stroke="#4A2E1E" stroke-width="3"/><ellipse cx="66" cy="48" rx="18" ry="6" fill="#fff" opacity=".25"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="1.6" fill="#2a1a10"/>' for x, y in [(76,40),(82,38),(88,42),(80,44),(86,36)]) + '</symbol>'
 '<symbol id="kago" viewBox="0 0 300 140"><path d="M10 50h280l-24 84H34z" fill="#C9A06A" stroke="#4A2E1E" stroke-width="3"/>' + "".join(f'<path d="M{20+i*20} 54l{(-1)**i*8} 76" stroke="#8A6A3E" stroke-width="2"/>' for i in range(14)) + '<path d="M10 50h280" stroke="#4A2E1E" stroke-width="5"/></symbol>'
 '<symbol id="oven" viewBox="0 0 200 160"><rect x="10" y="10" width="180" height="140" rx="10" fill="#3A3A3A" stroke="#1d1d1d" stroke-width="3"/><rect x="26" y="36" width="148" height="70" rx="6" fill="#F2A34A"/><rect x="26" y="36" width="148" height="70" rx="6" fill="none" stroke="#1d1d1d" stroke-width="3"/>'
 '<path d="M30 92h140" stroke="#8A4A1A" stroke-width="3"/><rect x="40" y="16" width="16" height="10" rx="3" fill="#bbb"/><rect x="64" y="16" width="16" height="10" rx="3" fill="#bbb"/><rect x="26" y="118" width="148" height="10" rx="5" fill="#bbb"/></symbol>'
)

def ill(label, sym, vb="0 0 160 100"):
    return f'<svg viewBox="{vb}" role="img" aria-label="{label}のイメージイラスト"><g filter="url(#rough)"><use href="#{sym}"/></g></svg>'

hero = ('<svg class="hero-ill" viewBox="0 0 360 270" role="img" aria-label="かごに入った焼きたての食パン・クロワッサン・塩パンのイメージイラスト"><circle cx="180" cy="120" r="112" fill="#F7D07A"/>'
        + "".join(f'<path d="M180 120L{180+150*__import__("math").cos(a*0.5236):.0f} {120+150*__import__("math").sin(a*0.5236):.0f}" stroke="#fff" stroke-width="10" opacity=".25"/>' for a in range(12)) +
        '<g filter="url(#rough)"><use href="#shoku" x="90" y="40" width="150" height="112"/><use href="#croi" x="20" y="110" width="150" height="94"/><use href="#shio" x="190" y="110" width="140" height="88"/><use href="#anpan" x="110" y="130" width="130" height="81"/>'
        '<use href="#kago" x="20" y="150" width="320" height="120"/></g><g class="steam" fill="none" stroke="#fff" stroke-width="3"><path d="M150 40q-8-12 0-24t0-24"/><path d="M180 36q-8-12 0-24t0-24"/></g></svg>')

C = dict(main="#4A2E1E", main2="#5E3C28", paper="#FBF6EC", wood="#F1E4C8", acc="#C2542D", ink="#3A2418", gold="#F7D07A", line="#e3d4b5", on="#FBF6EC", sub="#6e5b4a")
G = dict(
 place=place, title_genre="ベーカリー", description="埼玉県戸田市新曽の「salt moon」のデモページ（サンプル）。日曜定休のベーカリーです。",
 fonts_href="https://fonts.googleapis.com/css2?family=Kiwi+Maru:wght@500&family=Zen+Maru+Gothic:wght@400;500;700;900&display=swap",
 font_head='"Zen Maru Gothic",sans-serif', font_body='"Zen Maru Gothic",sans-serif', font_name='"Kiwi Maru",serif', name_weight=500, colors=C, radius="18px", rv_menu=True,
 tex=dict(paper=dots("#C2542D", .05, 22, 1.4), wood=noise(.5,.4,.25,.08,".7",3), main=dots("#fff", .06, 20, 1.4), alt=stripes("#C2542D", .04, 14)),
 defs=defs, ticker=["日曜日は定休日です", "営業時間・パンの種類は、お店に確認して記入します"],
 area_line="戸田市・新曽　ベーカリー", name_small="ベーカリー", name_big="salt moon",
 catch="戸田・新曽の、<br>ベーカリーです。", hero=hero, btn2=("#menu", "パンを見る"), fixed2=("#access", "営業時間"),
 nav=[("#menu", "パン", "menu"), ("#reserve", "取り置き", "bag"), ("#access", "営業時間", "pin")],
 share_title="salt moon（戸田市のベーカリー）", schema="Bakery",
 sections=[
  scene("どんなパンを<br>さがしてますか。", "パンの種類は、お店に確認して書き込みます。", [("パンを見る", "パンの<br>ご案内", "#menu", ICONS["first"]), ("行く前に", "営業時間を<br>見る", "#access", ICONS["pin"]), ("電話で", "お店に<br>問い合わせ", "#access", ICONS["talk"])], style="tile"),
  menu_cards("パンのご案内（表示例）", "パンの名前・価格は、お店に確認して記入します。下の内容は、並び方のイメージを見ていただくための表示例です。", [
    ("食事パン（表示例）", "価格はお店に確認して記入します", "表示例", "パンの名前と説明は、お店に確認して記入します", ill("食事パン", "shoku", "0 0 160 120")),
    ("焼き菓子・菓子パン（表示例）", "価格はお店に確認して記入します", "表示例", "種類は、お店に確認して記入します", ill("菓子パン", "anpan")),
    ("ペストリー（表示例）", "価格はお店に確認して記入します", "表示例", "種類は、お店に確認して記入します", ill("ペストリー", "croi"))],
    None, dark=False),
  reserve("パンの取り置き（イメージ）", "受け取りの日・パン・時間を選ぶだけのイメージです。実際の取り置き可否・方法は、お店のご方針に合わせます。", mode="menu", menus=["食事パン（表示例）", "菓子パン（表示例）"], line_text="臨時休業や営業時間の変更をお知らせ。"),
  faq([("営業時間を教えてください", "日曜日は定休日です。ほかの曜日の営業時間は、お店に確認して記入します。"), ("定休日はいつですか？", "日曜日です。祝日などの営業は、お店に確認して記入します。"),
       ("取り置きはできますか？", None), ("イートインはありますか？", None), ("駐車場はありますか？", None), ("支払い方法は？", None)]),
  access(place, "最寄り駅からのご案内は、お店に確認して記入します", "%E5%9F%BC%E7%8E%89%E7%9C%8C%E6%88%B8%E7%94%B0%E5%B8%82%E6%96%B0%E6%9B%BD81-1"),
 ],
 css="""
.fv h1 .nm{font-size:clamp(64px,18vw,140px);color:#F7D07A;white-space:nowrap;letter-spacing:.04em}
.fv{border-radius:0 0 50% 50% / 0 0 24px 24px}
h2{font-weight:900}
.tile a{border-radius:22px;border:2px solid #4A2E1E;box-shadow:4px 4px 0 #F7D07A}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.mcard{border:2px solid #4A2E1E}
""",
 js="",
)

SORA = dict(eyebrow="SALT MOON — BAKERY", tate="戸田の、ベーカリー。", wm={"scene": "Bakery", "menu": "Menu", "access": "Welcome"}, dark="#4A2E1E", card="#FFFDF8")
SORA["css"] = 'body{background:#FBF6EC}'
SORA["dark_sections"] = []
G["mq"] = ["戸田市新曽のベーカリー", "日曜は定休日", "電話 048-229-2208", "食事パン・菓子パン・焼き菓子（表示例）", "取り置きの方法は、お店に確認して記入します"]
G["mq_style"] = {"bg": "#F2E4C9", "fg": "#5A3820", "sep": "☾", "sepc": "#B8892E", "font": "serif", "border": "border-top:1px dashed #B8892E;border-bottom:1px dashed #B8892E"}
G["gallery"] = {"title": "パンとお店のイメージ", "items": [{"src": "img/g1.webp", "cap": "木のケースに並ぶパン（イメージ）", "w": 800, "h": 600}, {"src": "img/g2.webp", "cap": "棚に立てかけたパン（イメージ）", "w": 800, "h": 600}, {"src": "img/g3.webp", "cap": "かごに入ったパン（イメージ）", "w": 800, "h": 600}, {"src": "img/g4.webp", "cap": "パン屋の店先（イメージ）", "w": 800, "h": 600}]}
