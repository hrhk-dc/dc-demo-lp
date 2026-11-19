"""実店舗デモ：demo-lp/2026-11-20/taruishi-riyoshitsu-n3j6（お手本 genres/barber.py から作成）
文章はすべてお店に合わせて書き換えること。お手本の架空店舗の内容を残さない。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "beauty-barber", "理容室・バーバー", "美容院", 20
RESEARCH = ["OR BARBER（楽天ビューティ）", "OAZO BARBER（ホットペッパー）", "The BARBER High Grooming（秩父）", "EPAZABU BARBER", "Solis Barber（札幌）", "THE BARBER 渋谷",
            "Men's salon Mr.BABY", "Barber House Lavie 阿佐ヶ谷", "ラフカッターズ 立川"]

import json, pathlib
OUT = "demo-lp/2026-11-20/taruishi-riyoshitsu-n3j6"
TEMPLATE = "barber"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="3"/><feDisplacementMap in="SourceGraphic" scale="1.2"/></filter>'
 '<pattern id="poleP" width="40" height="40" patternUnits="userSpaceOnUse" patternTransform="rotate(30)"><rect width="40" height="40" fill="#fff"/><rect width="13" height="40" fill="#B3262D"/><rect x="20" width="13" height="40" fill="#1F3A68"/></pattern>'
 '<symbol id="pole" viewBox="0 0 60 220"><rect x="20" y="0" width="20" height="12" rx="4" fill="#C9CED3" stroke="#1d1d1d" stroke-width="2"/><rect x="12" y="10" width="36" height="190" rx="18" fill="url(#poleP)" stroke="#1d1d1d" stroke-width="2"/><rect x="20" y="198" width="20" height="16" rx="4" fill="#C9CED3" stroke="#1d1d1d" stroke-width="2"/></symbol>'
 '<symbol id="bchair" viewBox="0 0 200 200"><rect x="50" y="10" width="100" height="90" rx="16" fill="#5A2A1E" stroke="#1d1d1d" stroke-width="3"/><rect x="40" y="96" width="120" height="30" rx="10" fill="#6E3424" stroke="#1d1d1d" stroke-width="3"/>'
 '<rect x="26" y="80" width="18" height="50" rx="8" fill="#C9CED3" stroke="#1d1d1d" stroke-width="2"/><rect x="156" y="80" width="18" height="50" rx="8" fill="#C9CED3" stroke="#1d1d1d" stroke-width="2"/><rect x="90" y="126" width="20" height="44" fill="#C9CED3" stroke="#1d1d1d" stroke-width="2"/><ellipse cx="100" cy="178" rx="56" ry="10" fill="#C9CED3" stroke="#1d1d1d" stroke-width="2"/></symbol>'
 '<symbol id="razor" viewBox="0 0 160 40"><rect x="4" y="12" width="80" height="16" rx="3" fill="#E6EAED" stroke="#1d1d1d" stroke-width="2"/><path d="M84 18l70-6v14l-70-4z" fill="#1d1d1d"/><circle cx="84" cy="20" r="4" fill="#C9A24A"/></symbol>'
 '<symbol id="brush" viewBox="0 0 60 100"><path d="M10 40q20-50 40 0z" fill="#F3EEE4" stroke="#1d1d1d" stroke-width="2"/><rect x="18" y="40" width="24" height="54" rx="8" fill="#5A2A1E" stroke="#1d1d1d" stroke-width="2"/></symbol>'
)

hero = ('<svg class="hero-ill" viewBox="0 0 360 270" role="img" aria-label="サインポールと理容椅子、かみそりとシェービングブラシのイメージイラスト"><rect width="360" height="270" fill="#E9E4DA"/>'
        '<rect x="70" y="20" width="220" height="150" rx="6" fill="#CFD8DC" stroke="#1d1d1d" stroke-width="3"/><path d="M110 40l60 100M150 30l60 110" stroke="#fff" stroke-width="10" opacity=".5"/><g filter="url(#rough)">'
        '<use href="#pole" x="10" y="20" width="60" height="220" class="spin"/><use href="#bchair" x="90" y="80" width="190" height="190"/><use href="#razor" x="250" y="190" width="110" height="28"/><use href="#brush" x="300" y="120" width="50" height="84"/>'
        '<rect x="0" y="250" width="360" height="20" fill="#1d1d1d"/></g></svg>')

OPT = [("cut", "カット（シャンプー込み）", 3800, 40, True), ("shave", "顔そり", 1200, 20, True), ("mayu", "眉カット", 500, 10, False), ("spa", "ヘッドスパ", 1500, 15, False), ("gray", "白髪ぼかし", 2500, 30, False)]
C = dict(main="#1F3A68", main2="#28487A", paper="#F4F1EA", wood="#E9E4DA", acc="#B3262D", ink="#1d1d1d", gold="#C9A24A", line="#d8d2c4", on="#F4F1EA", sub="#5a5a5a")
G = dict(
 place=place, title_genre="理容室", description="埼玉県戸田市喜沢の理容室「たるいし理容室」。電話・住所・アクセスのご案内。",
 fonts_href="https://fonts.googleapis.com/css2?family=Oswald:wght@600&family=Zen+Kaku+Gothic+New:wght@400;500;700;900&display=swap",
 font_head='"Zen Kaku Gothic New",sans-serif', font_body='"Zen Kaku Gothic New",sans-serif', font_name='"Oswald","Zen Kaku Gothic New",sans-serif', name_weight=600, colors=C, radius="3px", rv_menu=True,
 tex=dict(paper="none", wood=stripes("#1F3A68", .04, 12), main=stripes("#fff", .04, 16), alt="none"),
 defs=defs,
 area_line="戸田市・喜沢　理容室", name_html='<small>BARBER</small><span class="nm">たるいし</span>',
 catch="いつもの髪型を、<br>気軽にととのえに。", hero=hero, btn2=("#reserve", "ネットで予約する"), fixed2=("#reserve", "予約"),
 nav=[("#menu", "メニュー", "menu"), ("#first", "流れ", "first"), ("#reserve", "ご予約", "cal"), ("#access", "アクセス", "pin")],
 share_title="たるいし理容室（戸田市の理容室）", schema="BarberShop",
 sections=[
  scene("今日は、<br>どうしますか。", "ご相談内容のイメージです。実際のメニューは、お店に確認して入れます。", [("いつもの", "カット", "#menu", ICONS["seat"]), ("さっぱり", "顔そり", "#menu", ICONS["first"]), ("身だしなみ", "眉・襟足", "#menu", ICONS["menu"]), ("お子様", "キッズ<br>カット", "#menu", ICONS["house"])], style="tile"),
  price_table("メニュー", "メニューと料金は、お店に確認して入れます。", [("理容室の基本メニュー（例）", [("カット", "", "要確認"), ("シャンプー", "", "要確認"), ("顔そり", "", "要確認")])], note="取り扱い内容・料金は未確認のため載せていません。"),
  work("仕上げまで、<br>ていねいに。", '<svg viewBox="0 0 340 200" role="img" aria-label="かみそりとシェービングブラシと蒸しタオルのイメージイラスト"><rect width="340" height="200" fill="#E9E4DA"/><g filter="url(#rough)"><rect x="30" y="110" width="280" height="70" rx="10" fill="#fff" stroke="#1d1d1d" stroke-width="2"/>' + "".join(f'<path d="M{50+i*50} 120q20 30 0 50" stroke="#d8d2c4" stroke-width="10" fill="none"/>' for i in range(5)) + '<use href="#razor" x="40" y="40" width="200" height="50"/><use href="#brush" x="250" y="20" width="60" height="100"/></g><g class="steam" fill="none" stroke="#9aa" stroke-width="3"><path d="M120 110q-8-12 0-24"/><path d="M180 110q-8-12 0-24"/></g></svg>',
       [("聞く", "ご希望の髪型や、お手入れのしかたを伺います。"), ("整える", "髪型や身だしなみを整えます。"), ("仕上げる", "最後まで、気持ちよく。")], "内容は、お店の実際のやり方に合わせて書き直します。"),
  flow("first", "ご来店の流れ", "", '<svg viewBox="0 0 340 130" role="img" aria-label="理容室のサインポールのイメージイラスト"><rect width="340" height="130" fill="#E9E4DA"/><g filter="url(#rough)"><rect x="150" y="12" width="40" height="106" rx="20" fill="#fff" stroke="#1d1d1d" stroke-width="2"/><path d="M152 34l36-14v14l-36 14z" fill="#B3262D"/><path d="M152 58l36-14v14l-36 14z" fill="#1F3A68"/><path d="M152 82l36-14v14l-36 14z" fill="#B3262D"/><path d="M152 106l36-14v14l-36 14z" fill="#1F3A68"/></g></svg>', "", [("ご予約", "ネットか、お電話で。"), ("ご来店", "ご希望をお伝えください。"), ("お会計", "次回のご予約も承ります。")]),
  reserve("ネット予約", "日にち・メニュー・時間を選ぶだけのイメージです。実際のご予約方法は、お店のご方針に合わせます。", mode="menu", menus=["カット", "カット＋顔そり", "顔そり", "その他"], line_text="空いている時間や、臨時休業をお知らせ。"),
  news([("12月01日", "年末は混み合います。早めのご予約を。"), ("11月20日", "年末年始の営業日をお知らせします。"), ("11月01日", "営業時間の変更は、ここでお知らせします。")], "店休日（要確認）"),
  faq([("営業時間を教えてください", "Googleマップには、営業時間が表示されていません。お電話でご確認ください。"), ("定休日はいつですか？", None), ("予約なしでも行けますか？", None), ("顔そりだけでも頼めますか？", None),
       ("子どものカットもできますか？", None), ("駐車場はありますか？", None), ("カードや電子マネーは使えますか？", None)]),
  access(place, "最寄り駅・道順は、お店に確認して記入します", "%E5%9F%BC%E7%8E%89%E7%9C%8C%E6%88%B8%E7%94%B0%E5%B8%82%E5%96%9C%E6%B2%A2%EF%BC%91%E4%B8%81%E7%9B%AE%EF%BC%93%EF%BC%93%E2%88%92%EF%BC%93%EF%BC%94"),
 ],
 css="""
.fv h1 .nm{font-size:clamp(60px,19vw,130px);letter-spacing:.04em;white-space:nowrap}
.fv h1 small{font-family:"Oswald",sans-serif;font-size:30px;letter-spacing:.4em}
.spin{animation:none}
h2{font-weight:900}
.tile a{border-radius:3px;border-top:6px solid #B3262D}
.combo{background:var(--paper)}
.cb{display:grid;gap:14px;margin-top:20px}
.cbo{display:grid;gap:8px}
.cbo input{position:absolute;opacity:0}
.cbo span{display:flex;justify-content:space-between;gap:8px;align-items:center;background:#fff;border:2px solid #d8d2c4;padding:12px 14px;cursor:pointer}
.cbo span::before{content:"";width:20px;height:20px;border:2px solid #1F3A68;flex:0 0 auto}
.cbo b{flex:1}.cbo em{font-style:normal;font-size:14px;color:#5a5a5a}
.cbo input:checked+span{border-color:#1F3A68;background:#eef2f8}
.cbo input:checked+span::before{background:#1F3A68;box-shadow:inset 0 0 0 3px #fff}
.cbo input:focus-visible+span{outline:3px solid #B3262D}
.cbr{background:#1F3A68;color:#F4F1EA;padding:18px}
.cbt b{font-family:"Oswald",sans-serif;font-size:54px;color:#C9A24A;margin-right:4px}
.cbm{font-size:14px}
.cbr .cap{color:#d8dde8}
.aisatsu{background:#1d1d1d!important}
.rep{background:#B3262D!important}
@media(min-width:760px){.cb{grid-template-columns:1.2fr 1fr;align-items:start}}
""",
 js="",
)
