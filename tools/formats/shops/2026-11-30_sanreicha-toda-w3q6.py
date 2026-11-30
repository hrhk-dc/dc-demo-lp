"""実店舗デモ：demo-lp/2026-11-30/sanreicha-toda-w3q6（お手本 genres/chuka.py から作成）
文章はすべてお店に合わせて書き換えること。お手本の架空店舗の内容を残さない。
トップ画像：Geminiで作った画像を OUT/img/hero-wide.webp（16:9）・hero-tall.webp（縦長）に置くと自動で使う。
ほかの写真：photo("https://images.unsplash.com/…", "説明") を svg の代わりに渡す（出典は place.json の images）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "food-chuka", "中華・餃子", "飲食店", 100
RESEARCH = ["とん珍亭（町中華・冷凍餃子の自販機）", "中華屋 龍（冷凍餃子の通販）", "老舗中華屋の冷凍生餃子（ふるさと納税）", "町中華 縁（石巻）", "中華れすとらん とらの子（石巻）",
            "札幌の町中華（Retty）", "町中華の餃子（東洋経済）", "散歩の達人 町中華"]

import json, pathlib
OUT = "demo-lp/2026-11-30/sanreicha-toda-w3q6"
TEMPLATE = "chuka"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

GY = '<path d="M6 30q34-34 68 0q-34 14-68 0z" fill="#F6E7C6" stroke="#8a6a3e" stroke-width="1.5"/><path d="M6 30q34 10 68 0l-2 6q-32 8-64 0z" fill="#C98A3E"/>' + "".join(f'<path d="M{18+i*10} {20-abs(i-2)*2}q3 4 0 8" stroke="#c9b48a" stroke-width="1.5" fill="none"/>' for i in range(5))
defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="5"/><feDisplacementMap in="SourceGraphic" scale="1.5"/></filter>'
 f'<symbol id="gyoza" viewBox="0 0 80 40">{GY}</symbol>'
 '<symbol id="sara" viewBox="0 0 200 100"><ellipse cx="100" cy="62" rx="94" ry="32" fill="#fff" stroke="#1d1d1d" stroke-width="2"/><ellipse cx="100" cy="60" rx="80" ry="24" fill="none" stroke="#C8322B" stroke-width="3" stroke-dasharray="6 4"/></symbol>'
 '<symbol id="chahan" viewBox="0 0 200 100"><use href="#sara"/><path d="M40 62q60-70 120 0z" fill="#EBC56A"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="{c}"/>' for x, y, c in [(70,46,"#7FA34B"),(90,36,"#E5536A"),(110,40,"#7FA34B"),(128,48,"#F2D27A"),(100,52,"#E5536A"),(80,56,"#7FA34B"),(118,56,"#7FA34B")]) + '</symbol>'
 '<symbol id="mabo" viewBox="0 0 200 100"><ellipse cx="100" cy="66" rx="80" ry="28" fill="#1d1d1d"/><ellipse cx="100" cy="58" rx="80" ry="26" fill="#fff" stroke="#1d1d1d" stroke-width="2"/><ellipse cx="100" cy="58" rx="66" ry="18" fill="#B8301E"/>' + "".join(f'<rect x="{x}" y="{y}" width="14" height="10" rx="2" fill="#FBF3E2"/>' for x, y in [(60,50),(84,56),(106,48),(124,58),(96,62)]) + '<path d="M70 46h4M120 50h4" stroke="#7FA34B" stroke-width="4"/></symbol>'
 '<symbol id="renge" viewBox="0 0 80 40"><path d="M4 18q20-14 44-6l26-6-2 8-24 6q-22 16-44-2z" fill="#fff" stroke="#1d1d1d" stroke-width="1.5"/><path d="M60 8l4 6" stroke="#C8322B" stroke-width="2"/></symbol>'
)

def gyo_plate(label, n=6):
    u = "".join(f'<use href="#gyoza" x="{34+i*22}" y="{36+(i%2)*4}" width="60" height="30" transform="rotate(-20 {60+i*22} 50)"/>' for i in range(n))
    return f'<svg viewBox="0 0 200 100" role="img" aria-label="{label}のイメージイラスト"><g filter="url(#rough)"><use href="#sara"/>{u}</g></svg>'
def dish(label, sym):
    return f'<svg viewBox="0 0 200 100" role="img" aria-label="{label}のイメージイラスト"><g filter="url(#rough)"><use href="#{sym}"/></g></svg>'

hero = ('<svg class="hero-ill" viewBox="0 0 360 270" role="img" aria-label="赤いテーブルに並んだ餃子とチャーハンと麻婆豆腐のイメージイラスト"><rect width="360" height="270" fill="#FFF7E8"/>'
        '<path d="M0 0h360v40H0z" fill="#C8322B"/><path d="M8 54h352" stroke="#C8322B" stroke-width="30" stroke-dasharray="26 20"/>' +
        '<g filter="url(#rough)"><rect x="0" y="170" width="360" height="100" fill="#C8322B"/><path d="M0 170h360" stroke="#1d1d1d" stroke-width="3"/>'
        '<use href="#chahan" x="10" y="110" width="170" height="85"/><use href="#mabo" x="180" y="100" width="170" height="85"/>'
        '<use href="#sara" x="60" y="180" width="240" height="120"/>' + "".join(f'<use href="#gyoza" x="{90+i*34}" y="208" width="70" height="35"/>' for i in range(5)) +
        '<use href="#renge" x="290" y="200" width="70" height="35"/></g><text x="180" y="30" text-anchor="middle" font-family="Dela Gothic One,sans-serif" font-size="22" fill="#FFF7E8" letter-spacing="10">中華料理　常来吃</text>'
        '<g class="steam" fill="none" stroke="#fff" stroke-width="3" stroke-opacity=".8"><path d="M100 110q-8-12 0-24t0-24"/><path d="M260 100q-8-12 0-24t0-24"/></g></svg>')

C = dict(main="#C8322B", main2="#A82822", paper="#FFF7E8", wood="#F7E3C0", acc="#1d1d1d", ink="#1d1d1d", gold="#E8B931", line="#ecd9b5", on="#FFF7E8", sub="#5f5246")
G = dict(
 place=place, title_genre="中華料理", description="戸田市本町の中華料理店「サンレイチャ（常来吃）」。住所・電話・日曜の営業時間を掲載した営業用サンプルページです。",
 fonts_href="https://fonts.googleapis.com/css2?family=Dela+Gothic+One&family=Zen+Kaku+Gothic+New:wght@400;500;700;900&display=swap",
 font_head='"Zen Kaku Gothic New",sans-serif', font_body='"Zen Kaku Gothic New",sans-serif', name_weight=900, colors=C, radius="6px",
 tex=dict(paper="none", wood=grid("#C8322B", .07, 18), main=noise(1,1,1,.05,".8",3), alt=grid("#C8322B", .06, 18)),
 defs=defs, ticker=["日曜は11時から15時、17時から22時30分まで営業", "ほかの曜日の営業時間はお店にご確認ください"],
 area_line="戸田・本町　中華料理", name_small="常来吃", name_big="サンレイチャ",
 catch="戸田・本町の、<br>中華料理のお店です。<br>ふらっと寄れる一軒を。", hero=hero, btn2=("#menu", "メニュー（表示例）"), fixed2=("#access", "営業時間"),
 nav=[("#menu", "メニュー", "menu"), ("#reserve", "ご予約", "seat"), ("#faq", "ご質問", "talk"), ("#access", "営業時間", "pin")],
 share_title="サンレイチャ（戸田・本町の中華料理）", schema="Restaurant",
 sections=[
  scene("今日は、<br>なにを食べに。", "ランチにも、夜のごはんにも。", [("メニュー", "表示例を<br>ご覧ください", "#menu", ICONS["menu"]), ("ご予約", "日にち・人数<br>を選ぶだけ", "#reserve", ICONS["seat"]), ("ご質問", "お店に確認<br>して記入", "#faq", ICONS["talk"]), ("営業時間", "日曜の時間<br>を掲載", "#access", ICONS["pin"])], style="tile"),
  menu_cards("メニュー（表示例）", "実際のメニュー・価格はお店に確認して記入します。ここは載せ方のイメージです。", [
    ("餃子", "お店に確認して記入します", "表示例", "メニュー名・価格は確認後に差し替えます", gyo_plate("餃子")),
    ("炒飯", "お店に確認して記入します", "表示例", "メニュー名・価格は確認後に差し替えます", dish("炒飯", "chahan")),
    ("麻婆豆腐", "お店に確認して記入します", "表示例", "メニュー名・価格は確認後に差し替えます", dish("麻婆豆腐", "mabo"))],
    None, note="これは表示例です。実際のメニューは、お店に確認のうえ書き換えます。"),
  work("おすすめの、<br>載せ方。", gyo_plate("料理のイメージ", 6),
       [("料理", "看板の一品や人気メニューを、写真やイラストつきで紹介できます。"), ("こだわり", "お店のこだわりを伺って、ここに記入します。"), ("お知らせ", "日替わりや臨時休業を、スマホから更新できます。")], "これは載せ方の例です。内容は、お店の実際のやり方に合わせて書き直します。"),
  greeting("ごあいさつ", ["（ごあいさつの例です）", "お店の想いを伺って、", "ここにオーナー様の言葉を載せます。"], "店主", "サンレイチャ", None, vertical=False),
  reserve("ご予約・ご来店", "日にち・人数・時間を選ぶだけのイメージです。実際のご予約方法はお店に確認します。", line_text="今日のおすすめや、臨時休業をお知らせ。"),
  news([("表示例", "お知らせの載せ方のイメージです。"), ("表示例", "臨時休業や営業時間の変更は、ここでお知らせします。")], "店休日（お店に確認）"),
  faq([("営業時間を教えてください", "日曜は11:00〜15:00と17:00〜22:30です。ほかの曜日はお店に確認して記入します。"), ("定休日はいつですか？", None), ("駐車場はありますか？", None),
       ("お持ち帰りはできますか？", None), ("支払い方法は？", None), ("ご予約はできますか？", None)]),
  access(place, "最寄り駅からの徒歩分数は、お店に確認して記入します", "%E5%9F%BC%E7%8E%89%E7%9C%8C%E6%88%B8%E7%94%B0%E5%B8%82%E6%9C%AC%E7%94%BA%EF%BC%95%E4%B8%81%E7%9B%AE%EF%BC%91%EF%BC%93%E2%88%92%EF%BC%91%EF%BC%98"),
 ],
 css="""
.fv h1 .nm{font-size:clamp(96px,30vw,190px);color:#E8B931;letter-spacing:.04em;line-height:1}
h2{font-weight:900}
.fv h1 .nm{text-shadow:4px 4px 0 #1d1d1d}
.tile a{border:2px solid #1d1d1d;border-radius:6px;box-shadow:3px 3px 0 #C8322B}
.mcard{background:#FFF7E8!important;color:#1d1d1d;border:2px solid #1d1d1d}
.job{border-top-color:#C8322B}.job b{color:#C8322B}
.aisatsu{background:#1d1d1d!important}
.rep{background:#A82822!important}
@media(min-width:760px){.gc{grid-template-columns:1fr 1fr}}
""",
 js="",
)


from sora_struct import sora_css
SORA = dict(eyebrow="SANREICHA — CHINESE KITCHEN", tate="ふらっと、中華。",
            marquee=["戸田・本町の中華料理店", "日曜は11時から15時、17時から22時30分", "ほかの曜日はお店にご確認ください"],
            wm={"scene": "Chuka", "menu": "Menu", "access": "Welcome"}, dark=C["main"], card=C["paper"], css=sora_css(C), dark_sections=[])
G["mq"] = ["戸田市本町の中華料理店", "炒飯・餃子・麻婆豆腐（表示例）", "日曜は11:00〜15:00・17:00〜22:30", "電話 048-446-3846", "ランチ・夜のご利用は、お店に確認して記入します（表示例）"]
G["mq_style"] = {"bg": "#8F1D14", "fg": "#F7D154", "sep": "✦", "sepc": "#FFF1C2", "font": "serif"}
G["gallery"] = {"title": "中華料理のイメージ", "items": [{"src": "img/g1.webp", "cap": "焼き餃子（イメージ）", "w": 800, "h": 600}, {"src": "img/g2.webp", "cap": "餃子の盛り合わせ（イメージ）", "w": 800, "h": 600}, {"src": "img/g3.webp", "cap": "もちもちの水餃子（イメージ）", "w": 800, "h": 600}, {"src": "img/g4.webp", "cap": "餃子と一杯（イメージ）", "w": 800, "h": 600}]}
