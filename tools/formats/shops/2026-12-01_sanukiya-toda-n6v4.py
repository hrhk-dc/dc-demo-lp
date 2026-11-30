"""実店舗デモ：demo-lp/2026-12-01/sanukiya-toda-n6v4（お手本 genres/soba.py から作成）
文章はすべてお店に合わせて書き換えること。お手本の架空店舗の内容を残さない。
トップ画像：Geminiで作った画像を OUT/img/hero-wide.webp（16:9）・hero-tall.webp（縦長）に置くと自動で使う。
ほかの写真：photo("https://images.unsplash.com/…", "説明") を svg の代わりに渡す（出典は place.json の images）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "food-soba", "そば・うどん", "飲食店", 70
RESEARCH = ["手打そば 清庵", "手打そば うどん 富", "手打ちそば 福伝", "本格手打ちそば 野の花", "手打そば 満志粉", "手打ち蕎麦 藤かけ", "手打ちそば さくら", "有喜屋（ぐるなび）", "手打そば 登茂吉"]

import json, pathlib
OUT = "demo-lp/2026-12-01/sanukiya-toda-n6v4"
TEMPLATE = "soba"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

noodles = "".join(f'<path d="M{20+i*7} 30q{(-1)**i*4} 14 0 28t0 28" fill="none" stroke="#9B8B6E" stroke-width="3.2" stroke-linecap="round"/>' for i in range(20))
defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="3"/><feDisplacementMap in="SourceGraphic" scale="1.6"/></filter>'
 '<linearGradient id="gSoba" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B9AA8A"/><stop offset="1" stop-color="#8A7A5E"/></linearGradient>'
 '<linearGradient id="gTen" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F3D27C"/><stop offset="1" stop-color="#D59A3A"/></linearGradient>'
 '<symbol id="seiro" viewBox="0 0 200 120"><rect x="10" y="70" width="180" height="40" fill="#5A3A22" stroke="#1E1B18" stroke-width="2"/><rect x="10" y="62" width="180" height="12" fill="#3A2416"/>'
 '<path d="M14 66h172" stroke="#C9A06A" stroke-width="1"/><path d="M22 66c4-70 152-70 156 0z" fill="url(#gSoba)"/>' + "".join(f'<path d="M{34+i*9} 64q{6 if i<7 else -6}-24 {14 if i<7 else -14}-40" stroke="#6E604A" stroke-width="2" fill="none" opacity=".7"/>' for i in range(15)) + '<path d="M70 22q24 10 56-4" stroke="#1d2a1d" stroke-width="6" stroke-linecap="round" opacity=".85"/></symbol>'
 '<symbol id="choko" viewBox="0 0 80 80"><path d="M10 20h60l-6 50H16z" fill="#F4EFE4" stroke="#1E1B18" stroke-width="2"/><ellipse cx="40" cy="20" rx="30" ry="7" fill="#3A2416"/><path d="M14 40h52" stroke="#2E4A6B" stroke-width="5"/></symbol>'
 '<symbol id="ten" viewBox="0 0 120 70"><path d="' + blob(60, 40, 52, 16, 12, .25, 4, -.2, .12) + '" fill="url(#gTen)"/><path d="M14 46l-10 8M108 30l8-10" stroke="#E2683F" stroke-width="5" stroke-linecap="round"/><path d="' + blob(40, 22, 22, 10, 10, .3, 7) + '" fill="url(#gTen)"/><path d="M30 20q10-6 20 0" stroke="#6E9A4E" stroke-width="4" fill="none"/></symbol>'
 '<symbol id="kamo" viewBox="0 0 120 90"><path d="M10 30h100l-10 56H20z" fill="#2E2A26" stroke="#1E1B18" stroke-width="2"/><ellipse cx="60" cy="30" rx="50" ry="12" fill="#6B4022"/>' + "".join(f'<ellipse cx="{x}" cy="30" rx="12" ry="6" fill="#B56A5A" stroke="#7a3a2a"/>' for x in (36, 60, 84)) + '<rect x="50" y="22" width="14" height="6" rx="2" fill="#7FA34B"/></symbol>'
 '<symbol id="ishiusu" viewBox="0 0 160 120"><ellipse cx="80" cy="96" rx="74" ry="18" fill="#7d7a74" stroke="#1E1B18" stroke-width="2"/><rect x="10" y="66" width="140" height="30" fill="#9a968e"/><ellipse cx="80" cy="66" rx="70" ry="16" fill="#b5b1a8" stroke="#1E1B18" stroke-width="2"/>'
 '<rect x="20" y="36" width="120" height="30" fill="#a8a49b" stroke="#1E1B18" stroke-width="2"/><ellipse cx="80" cy="36" rx="60" ry="13" fill="#c4c0b6" stroke="#1E1B18" stroke-width="2"/><circle cx="80" cy="36" r="6" fill="#5a564f"/><path d="M130 40l26-26" stroke="#5A3A22" stroke-width="7" stroke-linecap="round"/>'
 '<path d="M16 100q20 10 40 4" stroke="#E8E1CF" stroke-width="6" stroke-linecap="round"/></symbol>'
 '<symbol id="mendai" viewBox="0 0 300 120"><rect x="0" y="60" width="300" height="60" fill="#C9A06A"/><path d="M0 60h300" stroke="#1E1B18" stroke-width="2"/><path d="' + blob(140, 54, 110, 14, 12, .05, 2) + '" fill="#E7DCC4" stroke="#1E1B18" stroke-width="1.5"/>'
 '<rect x="40" y="20" width="200" height="12" rx="6" fill="#7a5a36" transform="rotate(-6 140 26)"/><path d="M250 30h40l-4 36h-40z" fill="#c4ccd1" stroke="#1E1B18" stroke-width="2"/><rect x="250" y="14" width="44" height="16" fill="#5A3A22"/></symbol>'
)

hero = ('<svg class="hero-ill" viewBox="0 0 360 270" role="img" aria-label="せいろに盛ったそばと、そばちょこ、天ぷらのイメージイラスト"><rect x="10" y="10" width="340" height="210" rx="6" fill="#E9E1CF"/>'
        '<circle cx="270" cy="70" r="46" fill="#2E4A6B"/><g filter="url(#rough)"><rect x="0" y="200" width="360" height="70" fill="#5A3A22"/>'
        '<use href="#seiro" x="6" y="70" width="250" height="150"/><use href="#choko" x="240" y="150" width="76" height="76"/><use href="#ten" x="210" y="214" width="120" height="70"/></g>'
        '<text x="300" y="30" font-family="Yuji Syuku,serif" font-size="22" fill="#F4EFE4" style="writing-mode:vertical-rl" writing-mode="vertical-rl">手打</text></svg>')

def ill(label, sym, vb="0 0 200 120", extra=""):
    return f'<svg viewBox="{vb}" role="img" aria-label="{label}のイメージイラスト"><g filter="url(#rough)"><use href="#{sym}"/>{extra}</g></svg>'

C = dict(main="#1E1B18", main2="#2E2A26", paper="#F4EFE4", wood="#E9E1CF", acc="#2E4A6B", ink="#1E1B18", gold="#B9AA8A", line="#d6ccb6", on="#F4EFE4", sub="#625a4f")
G = dict(
 place=place, title_genre="うどん", description="戸田市上戸田の「さぬきや」のデモページ（サンプル）。うどん屋。日曜定休。",
 fonts_href="https://fonts.googleapis.com/css2?family=Yuji+Syuku&family=Shippori+Mincho+B1:wght@500;700&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap",
 font_head='"Shippori Mincho B1",serif', font_body='"Zen Kaku Gothic New",sans-serif', font_name='"Yuji Syuku",serif', name_weight=400, colors=C,
 tex=dict(paper=fibers(.55,.48,.36), wood=fibers(.5,.42,.3,.6), main=noise(1,1,1,.05,".7",4), alt=fibers(.55,.48,.36)),
 ticker=["日曜は定休日です", "火曜は11:00から営業の表示があります"],
 defs=defs, topper='<div class="sudare" aria-hidden="true"></div>',
 area_line="戸田市・上戸田　うどん", name_small="うどん", name_big="さぬきや",
 catch="戸田・上戸田の、<br>うどん屋です。<br>日曜はお休みです。", hero=hero, btn2=("#menu", "お品書きを見る"), fixed2=("#menu", "品書き"),
 nav=[("#menu", "お品書き", "menu"), ("#reserve", "ご予約", "cal"), ("#access", "営業時間", "pin")],
 share_title="さぬきや（戸田市のうどん）", schema="Restaurant",
 sections=[
  scene("今日は、<br>どうしますか。", "行く前に、営業時間を確かめられます。", [("お店で", "お品書きを<br>見る", "#menu"), ("行く前に", "営業時間を<br>見る", "#access"), ("電話で", "お店に<br>問い合わせ", "#access"), ("よくある質問", "FAQを<br>見る", "#faq")]),
  menu_cards("お品書き（表示例）", "メニュー名・価格は、お店に確認して記入します。下の内容は、並び方のイメージを見ていただくための表示例です。", [
    ("うどん（表示例）", "価格はお店に確認して記入します", "表示例", "メニュー名と説明は、お店に確認して記入します", ill("うどん", "seiro")),
    ("天ぷら付き（表示例）", "価格はお店に確認して記入します", "表示例", "天ぷらなどの内容は、お店に確認して記入します", ill("天ぷら付きのうどん", "seiro", extra='<use href="#ten" x="120" y="0" width="80" height="47"/>')),
    ("温かいうどん（表示例）", "価格はお店に確認して記入します", "表示例", "温かいメニューの有無は、お店に確認して記入します", ill("温かいうどん", "choko", "0 0 80 80"))],
    None, note="これは表示例です。実際のメニュー・価格は、お店に確認して書き換えます。"),
  reserve("お席のご予約", "日にち・人数・時間を選ぶだけのイメージです。実際のご予約方法は、お店のご方針に合わせます。", line_text="臨時休業や営業時間の変更をお知らせ。"),
  faq([("営業時間を教えてください", "火曜日は11:00から営業の表示があります。終了時間やほかの曜日は、お店に確認して記入します。"), ("定休日はいつですか？", "日曜日が定休日です。"), ("駐車場はありますか？", None), ("お持ち帰りはできますか？", None), ("支払い方法は？", None), ("席数を教えてください", None)]),
  access(place, "最寄り駅からのご案内は、お店に確認して記入します", "%E5%9F%BC%E7%8E%89%E7%9C%8C%E6%88%B8%E7%94%B0%E5%B8%82%E4%B8%8A%E6%88%B8%E7%94%B0%EF%BC%91%EF%BC%90%EF%BC%91%E2%88%92%EF%BC%93"),
 ],
 css="""
.sudare{height:22px;background:repeating-linear-gradient(90deg,#8a6a3e 0 3px,#c9a46a 3px 9px);border-bottom:3px solid #3A2416}
.fv h1 .nm{font-size:clamp(78px,24vw,160px);letter-spacing:.06em}
h2{letter-spacing:.1em}
.mcard{background:#2E2A26}
""",
 js="",
)


SORA = dict(eyebrow="SANUKIYA — UDON, TODA", tate="戸田の、うどん屋。", wm={"scene": "Udon", "menu": "Menu", "access": "Welcome"}, dark="#1E1B18", card="#F4EFE4")
SORA["css"] = ""
SORA["dark_sections"] = []
G["mq"] = ["戸田市上戸田のうどん屋", "日曜は定休日", "火曜は11:00から営業", "電話 048-443-3783", "うどん・天ぷら・お持ち帰り（表示例）"]
G["mq_style"] = {"bg": "#1F3A5F", "fg": "#F0EDE4", "sep": "◇", "sepc": "#9CC3E6", "font": "serif"}
G["gallery"] = {"title": "麺のイメージ", "items": [{"src": "img/g1.webp", "cap": "天ぷらを添えた一膳（イメージ）", "w": 800, "h": 600}, {"src": "img/g2.webp", "cap": "お盆にのった一杯（イメージ）", "w": 800, "h": 600}, {"src": "img/g3.webp", "cap": "卵をのせたあたたかい麺（イメージ）", "w": 800, "h": 600}, {"src": "img/g4.webp", "cap": "麺をすくう箸（イメージ）", "w": 800, "h": 600}]}
