"""実店舗デモ：demo-lp/2026-11-19/shokudo-yorimichi-x4k8（お手本 genres/teishoku.py から作成）
文章はすべてお店に合わせて書き換えること。お手本の架空店舗の内容を残さない。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "food-teishoku", "定食・食堂・とんかつ・洋食", "飲食店", 110
RESEARCH = ["とん一食堂（伊豆の国）", "まんてん食堂（鳥羽）", "小樽食堂（名古屋）", "角家（名古屋）", "かつ雅 小幡店", "豊岡の駅前の定食屋（創業昭和8年）", "熊本のとんかつ店（Retty）", "京都の大衆食堂（Retty）", "兵庫の定食店（Retty）"]

import json, pathlib
OUT = "demo-lp/2026-11-19/shokudo-yorimichi-x4k8"
TEMPLATE = "teishoku"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="1.5"/></filter>'
 '<linearGradient id="gKatsu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E7B25C"/><stop offset="1" stop-color="#B9772E"/></linearGradient>'
 '<symbol id="obon" viewBox="0 0 300 180"><path d="M10 40h280l-10 130H20z" fill="#7A4A2A" stroke="#2a1a10" stroke-width="2"/><path d="M18 46h264l-8 116H26z" fill="#9A5E36"/></symbol>'
 '<symbol id="gohan" viewBox="0 0 90 80"><path d="M6 30h78q-4 44-39 44T6 30z" fill="#fff" stroke="#2a1a10" stroke-width="2"/><path d="M8 30q37-34 74 0z" fill="#FBFAF4" stroke="#ddd"/><path d="M14 50h62" stroke="#3E6B48" stroke-width="4"/></symbol>'
 '<symbol id="shiru" viewBox="0 0 90 80"><path d="M6 30h78q-4 44-39 44T6 30z" fill="#3A1A10" stroke="#2a1a10" stroke-width="2"/><ellipse cx="45" cy="30" rx="39" ry="9" fill="#B87A3E"/><rect x="30" y="24" width="10" height="8" fill="#F4F0E2"/><path d="M50 28h10" stroke="#5E9A3A" stroke-width="4"/></symbol>'
 '<symbol id="katsu" viewBox="0 0 160 100"><ellipse cx="80" cy="70" rx="76" ry="26" fill="#fff" stroke="#2a1a10" stroke-width="2"/>' + "".join(f'<path d="M{20+i*6} 64q14-30 30-36" stroke="#8DBF4A" stroke-width="3" fill="none"/>' for i in range(6)) +
 "".join(f'<rect x="{54+i*18}" y="34" width="16" height="36" rx="3" fill="url(#gKatsu)" stroke="#8a5420" transform="rotate(-8 {62+i*18} 52)"/>' for i in range(5)) + '<circle cx="146" cy="62" r="6" fill="#F2D24A"/></symbol>'
 '<symbol id="shoga" viewBox="0 0 160 100"><ellipse cx="80" cy="70" rx="76" ry="26" fill="#fff" stroke="#2a1a10" stroke-width="2"/>' + "".join(f'<path d="M20 64q14-30 30-36" stroke="#8DBF4A" stroke-width="3" fill="none" transform="translate({i*6} 0)"/>' for i in range(5)) + "".join(f'<path d="{blob(70+i*16,58-i*4,24,10,9,.2,i+3,-.3)}" fill="#9A5A2E" stroke="#6a3a1a"/>' for i in range(4)) + '</symbol>'
 '<symbol id="fry" viewBox="0 0 160 100"><ellipse cx="80" cy="70" rx="76" ry="26" fill="#fff" stroke="#2a1a10" stroke-width="2"/>' + "".join(f'<path d="M20 64q14-30 30-36" stroke="#8DBF4A" stroke-width="3" fill="none" transform="translate({i*6} 0)"/>' for i in range(5)) + '<path d="M60 70q30-50 70-50l6 8q-40 6-66 46z" fill="url(#gKatsu)" stroke="#8a5420"/><path d="M130 20l10-8 2 12z" fill="#E2683F"/><ellipse cx="80" cy="64" rx="20" ry="13" fill="url(#gKatsu)" stroke="#8a5420"/><path d="M112 70q14-16 30-8q-10 18-30 8z" fill="url(#gKatsu)" stroke="#8a5420"/><circle cx="146" cy="66" r="6" fill="#F2D24A"/></symbol>'
 '<symbol id="kobachi" viewBox="0 0 60 40"><path d="M4 12h52l-6 24H10z" fill="#fff" stroke="#2a1a10" stroke-width="2"/><path d="M14 12q16-10 32 0" fill="#C98A5A"/></symbol>'
)

def teishoku(label, main="katsu"):
    return (f'<svg viewBox="0 0 300 180" role="img" aria-label="{label}のイメージイラスト"><g filter="url(#rough)"><use href="#obon"/><use href="#gohan" x="30" y="96" width="80" height="71"/><use href="#shiru" x="190" y="96" width="80" height="71"/>'
            f'<use href="#{main}" x="70" y="30" width="160" height="100"/><use href="#kobachi" x="30" y="56" width="50" height="33"/></g></svg>')

hero = ('<svg class="hero-ill" viewBox="0 0 360 260" role="img" aria-label="お盆にのったとんかつ定食のイメージイラスト"><rect width="360" height="260" fill="#F2C14E"/>'
        '<rect x="20" y="16" width="320" height="60" fill="#3E6B48"/><text x="180" y="56" text-anchor="middle" font-family="Mochiy Pop One,sans-serif" font-size="21" fill="#FBF7EC" letter-spacing="3">ひるは定食、よるは一杯。</text>'
        '<g transform="translate(20 80)"><g filter="url(#rough)"><use href="#obon" width="320" height="192"/><use href="#gohan" x="32" y="102" width="86" height="76"/><use href="#shiru" x="202" y="102" width="86" height="76"/>'
        '<use href="#katsu" x="74" y="30" width="172" height="108"/><use href="#kobachi" x="30" y="58" width="54" height="36"/></g></g>'
        '<g class="steam" fill="none" stroke="#fff" stroke-width="3"><path d="M70 182q-8-12 0-24t0-24"/><path d="M262 182q-8-12 0-24t0-24"/></g></svg>')

board = sec("higawari", "higawari", h2("ひるは定食、<br>よるは一杯。", "時間によって、お店の顔が変わります。") +
  '<div class="slots"><div class="slot"><span class="tg">ひる</span><b>定食</b><em>11:30〜15:00</em><p>分厚くやわらかい特製ジンジャーポークなど、ごはんがすすむ定食を。</p></div>'
  '<div class="slot yoru"><span class="tg">よる</span><b>一品とお酒</b><em>18:00〜22:00</em><p>土日祝は17:00〜21:00。体にやさしい一品で、仕事帰りに一杯。</p></div></div>'
  '<p class="okawari">定休日　<b>月曜日</b></p><p class="note">営業時間はグルメサイトの掲載をもとにしています。変更になる場合があるため、お出かけ前にお店へご確認ください。</p>')

def U(i, w=900, h=600):
    return f"https://images.unsplash.com/{i}?auto=format&fit=crop&w={w}&h={h}&q=70"
HERO = dict(wide=U("photo-1777018712030-e96a4c9ccab4", 1600, 900), tall=U("photo-1777018712030-e96a4c9ccab4", 900, 1200), alt="焼き魚とおかずが並ぶ和食の定食のイメージ写真")
SORA = dict(eyebrow="YORIMICHI — TEISHOKU & IZAKAYA", tate="ふらっと、ヨリミチ。",
            marquee=["ひるは定食、よるは居酒屋", "分厚いジンジャーポーク", "定休日は月曜日", "南浦和駅から徒歩圏"],
            wm={"scene": "Teishoku", "higawari": "Hiru & Yoru", "menu": "Menu", "access": "Welcome"}, dark="#2a2118", dark_sections=["higawari"])

C = dict(main="#3E6B48", main2="#4B7C55", paper="#FBF7EC", wood="#F6E7BE", acc="#C8442E", ink="#2a2118", gold="#F2C14E", line="#e6d8b4", on="#FBF7EC", sub="#62574a")
G = dict(
 place=place, title_genre="定食・居酒屋", description="さいたま市南区・南浦和の「食堂ヨリミチ」。ひるは定食、よるは居酒屋。分厚くやわらかい特製ジンジャーポークが看板。",
 fonts_href="https://fonts.googleapis.com/css2?family=Mochiy+Pop+One&family=Zen+Maru+Gothic:wght@400;500;700&display=swap",
 font_head='"Mochiy Pop One",sans-serif', font_body='"Zen Maru Gothic",sans-serif', name_weight=400, colors=C, radius="10px",
 tex=dict(paper=dots("#3E6B48", .05, 20, 1.4), wood=stripes("#C8442E", .05, 10), main=noise(1,1,1,.05,".8",4), alt=dots("#3E6B48", .05, 20, 1.4)),
 defs=defs, ticker=["ひるは定食、よるは居酒屋です", "定休日は月曜日です（お出かけ前にご確認ください）"],
 area_line="南浦和　定食と居酒屋", name_small="定食と居酒屋", name_big="食堂ヨリミチ",
 catch="ひるは、ごはんがすすむ定食。<br>よるは、体にやさしい一品で一杯。<br>ふらっと、ヨリミチしませんか。", hero=hero, hero_img=HERO, btn2=("#higawari", "ひる・よる"), fixed2=("#reserve", "予約"),
 nav=[("#higawari", "ひる・よる", "cal"), ("#menu", "メニュー", "menu"), ("#reserve", "ご予約", "seat"), ("#access", "営業時間", "pin")],
 share_title="食堂ヨリミチ（南浦和の定食・居酒屋）", schema="Restaurant",
 sections=[
  scene("今日は、<br>どう寄りますか。", "お昼のごはんにも、仕事帰りの一杯にも。", [("おひるに", "定食で<br>しっかり", "#higawari", ICONS["first"]), ("看板を", "ジンジャー<br>ポーク", "#menu", ICONS["menu"]), ("仕事帰りに", "一品と<br>お酒", "#higawari", ICONS["cal"]), ("みんなで", "お席の<br>ご予約", "#reserve", ICONS["seat"])], style="tile"),
  board,
  menu_cards("看板メニュー", "グルメサイトなどで紹介されている、お店の名物です。", [
    ("厚すぎるジンジャーポーク", "", "看板", "分厚いのにやわらかい、特製のジンジャーポーク。限定数での提供という紹介があります", photo(U("photo-1794825908413-d1bdbd20f564"), "豚肉と野菜にご飯と味噌汁が添えられた定食のイメージ写真", 900, 600)),
    ("鰹節醤油麹の唐揚げ", "", "評判", "口コミで好評という紹介のある一品", photo(U("photo-1706513045864-e122d45f2f1d"), "木のテーブルに置かれた揚げ物のイメージ写真", 900, 600))],
    None, note="価格・提供数は変わることがあります。実際のメニューは、店頭・お電話でご確認ください。", dark=False, cols=2),
  work("ごはんと、<br>一品と。", photo(U("photo-1794380725220-f103fd6830a6"), "天ぷらにご飯と味噌汁が添えられた定食のイメージ写真", 900, 600), [("看板", "分厚くやわらかい特製ジンジャーポーク。限定数のため、早めのご来店が安心です。"), ("一品", "体にやさしい一品料理が揃うと紹介されています。"), ("昼夜", "ひるは定食、よるは居酒屋として、使い分けられます。")], "内容は、お店の実際のやり方に合わせて書き直します。"),
  greeting("ごあいさつ", ["ひるは定食、よるは一杯。", "仕事のついでにも、家族とでも、", "ふらっとヨリミチしていただける", "お店でありたいと思っています。"], "店主", "ヨリミチ", None, vertical=False),
  reserve("お席のご予約", "日にち・人数・時間を選ぶだけのイメージです。実際のご予約方法は、お店のご方針に合わせます。", line_text="今日のおすすめや、臨時休業をお知らせ。"),
  news([("12月01日", "年末年始の営業日をお知らせします。"), ("11月20日", "今週の限定メニューをお知らせします。"), ("11月01日", "営業時間の変更は、ここでお知らせします。")], "店休日（毎週月曜）"),
  faq([("定休日はいつですか？", "月曜日と掲載されています。祝日の営業は、お電話でご確認ください。"), ("営業時間を教えてください", "ひるは11:30〜15:00、よるは18:00〜22:00です（土日祝のよるは17:00〜21:00）。グルメサイトの掲載をもとにしています。"),
       ("お座敷はありますか？", "お座敷があり、ランチタイムのお座敷のご予約はお電話で承るという掲載があります。詳しくはお問い合わせください。"), ("支払い方法は？", "クレジットカード・交通系電子マネー・QRコード決済に対応との掲載があります（要確認）。"),
       ("ひとりでも入れますか？", None), ("駐車場はありますか？", None), ("持ち帰りはできますか？", None)]),
  access(place, "JR南浦和駅から歩いて約10分（グルメサイトの掲載より）", "%E5%9F%BC%E7%8E%89%E7%9C%8C%E3%81%95%E3%81%84%E3%81%9F%E3%81%BE%E5%B8%82%E5%8D%97%E5%8C%BA%E5%8D%97%E6%B5%A6%E5%92%8C%EF%BC%93%E4%B8%81%E7%9B%AE%EF%BC%91%EF%BC%90%E2%88%92%EF%BC%92"),
 ],
 css="""
.rv{}
.fv h1 .nm{font-size:clamp(38px,12vw,96px);color:#F2C14E;letter-spacing:.02em;white-space:nowrap}
h2{font-weight:400}
.tile a{border:2px solid #2a2118;border-radius:12px;box-shadow:3px 3px 0 #F2C14E}
.tile b{font-family:"Mochiy Pop One",sans-serif;font-weight:400}
.higawari{background:#3E6B48;color:#FBF7EC}
.slots{display:grid;gap:12px;margin-top:20px}.slot{background:rgba(255,255,255,.1);border:2px solid rgba(255,255,255,.28);border-radius:12px;padding:14px 16px}.slot.yoru{background:#2a2118;border-color:#F2C14E}.slot .tg{display:inline-block;background:#F2C14E;color:#2a2118;border-radius:999px;padding:2px 12px;font-weight:700;font-size:13px}.slot b{display:block;font-family:"Mochiy Pop One",sans-serif;font-weight:400;font-size:24px;margin-top:6px}.slot em{font-style:normal;font-size:18px;color:#F2C14E}.slot p{font-size:14px;margin-top:6px}
.week{list-style:none;margin-top:20px;display:grid;gap:8px}
.week li{display:grid;grid-template-columns:48px 1fr auto;gap:12px;align-items:center;background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.25);border-radius:10px;padding:10px 12px}
.week .d{font-family:"Mochiy Pop One",sans-serif;font-size:22px;width:44px;height:44px;display:grid;place-items:center;border-radius:50%;background:#FBF7EC;color:#3E6B48}
.week b{font-size:18px}
.week li.today{background:#F2C14E;color:#2a2118;border-color:#F2C14E}
.week li.today em{font-style:normal;font-weight:700;background:#C8442E;color:#fff;border-radius:999px;padding:2px 10px;font-size:13px}
.okawari{margin-top:16px;font-size:18px}.okawari b{font-family:"Mochiy Pop One",sans-serif;font-weight:400;color:#F2C14E;font-size:24px}
.higawari .note{color:#e3eadf;font-size:13px;margin-top:6px}
.mcard{border:2px solid #2a2118}
.job b{font-family:"Mochiy Pop One",sans-serif;font-weight:400}
.aisatsu{background:#2a2118!important}
@media(min-width:760px){.week{grid-template-columns:1fr 1fr}}
""",
 js="",
)
