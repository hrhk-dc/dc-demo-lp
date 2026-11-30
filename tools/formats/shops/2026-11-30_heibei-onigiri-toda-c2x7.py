"""実店舗デモ：demo-lp/2026-11-30/heibei-onigiri-toda-c2x7（お手本 genres/teishoku.py から作成）
文章はすべてお店に合わせて書き換えること。お手本の架空店舗の内容を残さない。
トップ画像：Geminiで作った画像を OUT/img/hero-wide.webp（16:9）・hero-tall.webp（縦長）に置くと自動で使う。
ほかの写真：photo("https://images.unsplash.com/…", "説明") を svg の代わりに渡す（出典は place.json の images）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "food-teishoku", "定食・食堂・とんかつ・洋食", "飲食店", 110
RESEARCH = []

import json, pathlib, urllib.parse
OUT = "demo-lp/2026-11-30/heibei-onigiri-toda-c2x7"
TEMPLATE = "teishoku"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="1.5"/></filter>'
 '<symbol id="obon" viewBox="0 0 300 180"><path d="M10 40h280l-10 130H20z" fill="#7A4A2A" stroke="#2a1a10" stroke-width="2"/><path d="M18 46h264l-8 116H26z" fill="#9A5E36"/></symbol>'
 '<symbol id="gohan" viewBox="0 0 90 80"><path d="M6 30h78q-4 44-39 44T6 30z" fill="#fff" stroke="#2a1a10" stroke-width="2"/><path d="M8 30q37-34 74 0z" fill="#FBFAF4" stroke="#ddd"/><path d="M14 50h62" stroke="#3E6B48" stroke-width="4"/></symbol>'
 '<symbol id="shiru" viewBox="0 0 90 80"><path d="M6 30h78q-4 44-39 44T6 30z" fill="#3A1A10" stroke="#2a1a10" stroke-width="2"/><ellipse cx="45" cy="30" rx="39" ry="9" fill="#B87A3E"/><rect x="30" y="24" width="10" height="8" fill="#F4F0E2"/><path d="M50 28h10" stroke="#5E9A3A" stroke-width="4"/></symbol>'
 '<symbol id="onigiri" viewBox="0 0 160 100"><ellipse cx="80" cy="88" rx="70" ry="9" fill="#00000018"/><path d="M44 80Q70 14 86 16Q104 18 118 80Q80 90 44 80z" fill="#fff" stroke="#2a1a10" stroke-width="2"/><path d="M62 82L78 52L100 52L112 82Q86 88 62 82z" fill="#24352B" stroke="#2a1a10" stroke-width="2"/><circle cx="74" cy="40" r="2" fill="#e8e2d0"/><circle cx="92" cy="32" r="2" fill="#e8e2d0"/><circle cx="84" cy="46" r="2" fill="#e8e2d0"/></symbol>'
 '<symbol id="cup" viewBox="0 0 160 100"><ellipse cx="80" cy="88" rx="60" ry="8" fill="#00000018"/><path d="M52 24h56l-6 62q-22 6-44 0z" fill="#EAF2F4" stroke="#2a1a10" stroke-width="2"/><path d="M57 46h46l-3 36q-20 5-40 0z" fill="#E2A24A"/><circle cx="76" cy="40" r="5" fill="#fff"/><circle cx="92" cy="34" r="4" fill="#fff"/></symbol>'
 '<symbol id="kobachi" viewBox="0 0 60 40"><path d="M4 12h52l-6 24H10z" fill="#fff" stroke="#2a1a10" stroke-width="2"/><path d="M14 12q16-10 32 0" fill="#C98A5A"/></symbol>'
)

def teishoku(label, main="onigiri"):
    return (f'<svg viewBox="0 0 300 180" role="img" aria-label="{label}のイメージイラスト"><g filter="url(#rough)"><use href="#obon"/><use href="#shiru" x="190" y="96" width="80" height="71"/>'
            f'<use href="#{main}" x="70" y="30" width="160" height="100"/><use href="#kobachi" x="30" y="96" width="50" height="33"/></g></svg>')

hero = ('<svg class="hero-ill" viewBox="0 0 360 260" role="img" aria-label="お盆にのったおにぎりと汁物のイメージイラスト"><rect width="360" height="260" fill="#F2C14E"/>'
        '<rect x="20" y="16" width="320" height="60" fill="#3E6B48"/><text x="180" y="56" text-anchor="middle" font-family="Mochiy Pop One,sans-serif" font-size="21" fill="#FBF7EC" letter-spacing="3">おにぎりと、一杯。</text>'
        '<g transform="translate(20 80)"><g filter="url(#rough)"><use href="#obon" width="320" height="192"/><use href="#shiru" x="202" y="102" width="86" height="76"/>'
        '<use href="#onigiri" x="74" y="30" width="172" height="108"/><use href="#kobachi" x="30" y="100" width="54" height="36"/></g></g>'
        '<g class="steam" fill="none" stroke="#fff" stroke-width="3"><path d="M246 182q-8-12 0-24t0-24"/></g></svg>')

board = sec("higawari", "higawari", h2("おにぎりと、<br>一杯。", "お店の名前のとおり、おにぎりとお飲み物の組み合わせが楽しめるお店です。") +
  '<div class="slots"><div class="slot"><span class="tg">おにぎり</span><b>にぎりたて</b><p>具材・価格は、お店に確認して記入します。</p></div>'
  '<div class="slot yoru"><span class="tg">お飲み物</span><b>おにぎりと一緒に</b><p>メニューは、お店に確認して記入します。</p></div></div>'
  '<p class="okawari">営業時間　<b>要確認</b></p><p class="note">Googleマップでは「15:00まで営業中」と表示されていました。定休日・通常の営業時間は、お店に確認して記入します。</p>')

C = dict(main="#3E6B48", main2="#4B7C55", paper="#FBF7EC", wood="#F6E7BE", acc="#C8442E", ink="#2a2118", gold="#F2C14E", line="#e6d8b4", on="#FBF7EC", sub="#62574a")
G = dict(
 place=place, title_genre="おにぎり・和食", description="埼玉県戸田市本町の「飲めるおにぎり屋 へいべい」のサンプルページです。出前館でも注文できます。",
 fonts_href="https://fonts.googleapis.com/css2?family=Mochiy+Pop+One&family=Zen+Maru+Gothic:wght@400;500;700&display=swap",
 font_head='"Mochiy Pop One",sans-serif', font_body='"Zen Maru Gothic",sans-serif', name_weight=400, colors=C, radius="10px",
 tex=dict(paper=dots("#3E6B48", .05, 20, 1.4), wood=stripes("#C8442E", .05, 10), main=noise(1,1,1,.05,".8",4), alt=dots("#3E6B48", .05, 20, 1.4)),
 defs=defs, ticker=["出前館でもご注文いただけます", "営業時間・定休日はお出かけ前にご確認ください"],
 area_line="戸田市本町　おにぎりと和食", name_small="飲めるおにぎり屋", name_big="へいべい",
 catch="にぎりたてのおにぎりと、<br>おいしい一杯。<br>ふらっと、寄っていきませんか。", hero=hero, btn2=("#higawari", "おにぎりと一杯"), fixed2=("#menu", "メニュー"),
 nav=[("#higawari", "おにぎり", "cal"), ("#menu", "メニュー", "menu"), ("#reserve", "ご予約", "seat"), ("#access", "アクセス", "pin")],
 share_title="飲めるおにぎり屋 へいべい（戸田市本町）", schema="Restaurant",
 sections=[
  scene("今日は、<br>どう寄りますか。", "お昼のおにぎりにも、おでかけ前の一杯にも。", [("おひるに", "おにぎりで<br>ほっと", "#higawari", ICONS["first"]), ("メニュー", "おにぎり・<br>お飲み物", "#menu", ICONS["menu"]), ("おうちで", "出前館で<br>注文", "#faq", ICONS["bag"]), ("お出かけは", "お店の<br>場所", "#access", ICONS["pin"])], style="tile"),
  board,
  menu_cards("メニュー（表示例）", "実際のメニュー・価格は、お店に確認して記入します。ここにある内容はサンプルの枠です。", [
    ("おにぎり", "（価格は確認）", "表示例", "具材の種類・大きさ・価格は、お店に確認して記入します", teishoku("おにぎり")),
    ("お飲み物", "（価格は確認）", "表示例", "お店の名前にある「飲める」部分。内容は、お店に確認して記入します", teishoku("お飲み物", "cup"))],
    None, note="メニュー・価格は実際のものではありません。お店に確認して記入します。", dark=False, cols=2),
  work("おにぎりを、<br>お盆にのせて。", teishoku("おにぎりとお味噌汁のイメージ"), [("おにぎり", "お店のおにぎりの特徴は、お店に確認して記入します。"), ("お飲み物", "お飲み物のこだわりは、お店に確認して記入します。"), ("出前", "出前館でのご注文に対応しています。")], "内容は、お店の実際のやり方に合わせて書き直します。"),
  greeting("ごあいさつ", ["（ごあいさつ文の例）", "ようこそ、へいべいへ。", "ご来店を、お待ちしています。"], "店主", "へいべい", None, vertical=False),
  reserve("ご予約・ご注文の流れ（イメージ）", "日にち・人数・時間を選ぶだけのイメージです。実際の受付方法は、お店のご方針に合わせます。営業日・時間はお店に確認して記入します。", line_text="新メニューや臨時休業をお知らせ。"),
  news([("表示例", "営業時間の変更は、ここでお知らせします。"), ("表示例", "新しいメニューは、ここでお知らせします。"), ("表示例", "臨時休業は、ここでお知らせします。")], "店休日（お店に確認して記入します）"),
  faq([("定休日はいつですか？", None), ("営業時間を教えてください", "Googleマップでは「15:00まで営業中」と表示されていました。通常の営業時間は、お店に確認して記入します。"),
       ("出前はできますか？", "出前館で注文できます。"), ("メニューと価格を知りたい", None), ("ひとりでも入れますか？", None), ("駐車場はありますか？", None), ("お支払い方法は？", None)]),
  access(place, "最寄り駅・徒歩の目安は、お店に確認して記入します", urllib.parse.quote(place["address"])),
 ],
 css="""
.rv{}
.fv h1 .nm{font-size:clamp(56px,16vw,120px);color:#F2C14E;letter-spacing:.02em;white-space:nowrap}
h2{font-weight:400}
.tile a{border:2px solid #2a2118;border-radius:12px;box-shadow:3px 3px 0 #F2C14E}
.tile b{font-family:"Mochiy Pop One",sans-serif;font-weight:400}
.higawari{background:#3E6B48;color:#FBF7EC}
.slots{display:grid;gap:12px;margin-top:20px}.slot{background:rgba(255,255,255,.1);border:2px solid rgba(255,255,255,.28);border-radius:12px;padding:14px 16px}.slot.yoru{background:#2a2118;border-color:#F2C14E}.slot .tg{display:inline-block;background:#F2C14E;color:#2a2118;border-radius:999px;padding:2px 12px;font-weight:700;font-size:13px}.slot b{display:block;font-family:"Mochiy Pop One",sans-serif;font-weight:400;font-size:24px;margin-top:6px}.slot p{font-size:14px;margin-top:6px}
.okawari{margin-top:16px;font-size:18px}.okawari b{font-family:"Mochiy Pop One",sans-serif;font-weight:400;color:#F2C14E;font-size:24px}
.higawari .note{color:#e3eadf;font-size:13px;margin-top:6px}
.mcard{border:2px solid #2a2118}
.job b{font-family:"Mochiy Pop One",sans-serif;font-weight:400}
.aisatsu{background:#2a2118!important}
.job b{white-space:nowrap;min-width:4.5em}
.mcard .row{flex-wrap:wrap;gap:4px 10px}.mcard .nm{white-space:nowrap}
""",
 js="",
)
SORA = dict(eyebrow="HEIBEI — ONIGIRI & DRINKS", tate="ふらっと、へいべい。",
            marquee=["おにぎりと一杯", "出前館で注文できます", "戸田市本町", "営業時間はお問い合わせください"],
            wm={"scene": "Onigiri", "higawari": "Onigiri & Drinks", "menu": "Menu", "access": "Welcome"}, dark="#2a2118", dark_sections=["higawari"])
G["mq"] = ["戸田市本町の飲めるおにぎり屋", "おにぎりと和食", "出前館でもご注文いただけます", "電話 048-278-7277", "おにぎりと一杯（表示例）"]
G["mq_style"] = {"bg": "#3A3731", "fg": "#F3EBDD", "sep": "○", "sepc": "#E8B84A", "font": "serif"}
G["gallery"] = {"title": "お料理のイメージ", "items": [{"src": "img/g1.webp", "cap": "おにぎり（イメージ）", "w": 800, "h": 600}, {"src": "img/g2.webp", "cap": "ご飯とおかず（イメージ）", "w": 800, "h": 600}, {"src": "img/g3.webp", "cap": "和食のおかずが並ぶ食卓（イメージ）", "w": 800, "h": 600}, {"src": "img/g4.webp", "cap": "お弁当風の一皿（イメージ）", "w": 800, "h": 600}]}
