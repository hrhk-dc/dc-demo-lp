"""実店舗デモ：demo-lp/2026-12-03/lunabelle-toda-m4x7（お手本 genres/seitai.py から作成）
文章はすべてお店に合わせて書き換えること。お手本の架空店舗の内容を残さない。
トップ画像：Geminiで作った画像を OUT/img/hero-wide.webp（16:9）・hero-tall.webp（縦長）に置くと自動で使う。
ほかの写真：photo("https://images.unsplash.com/…", "説明") を svg の代わりに渡す（出典は place.json の images）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "beauty-nail", "ネイル・まつげ", "美容院", 30
RESEARCH = []

import json, pathlib
OUT = "demo-lp/2026-12-03/lunabelle-toda-m4x7"
TEMPLATE = "nail"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="3"/><feDisplacementMap in="SourceGraphic" scale="1.2"/></filter>'
 '<symbol id="tbed" viewBox="0 0 300 110"><rect x="10" y="34" width="280" height="26" rx="6" fill="#F4EFE6" stroke="#5B4A44" stroke-width="2.5"/><rect x="14" y="26" width="60" height="12" rx="6" fill="#fff" stroke="#5B4A44" stroke-width="2"/><path d="M40 60v44M260 60v44M40 84h220" stroke="#5B4A44" stroke-width="5"/></symbol>'
 '<symbol id="hito" viewBox="0 0 60 160"><circle cx="30" cy="18" r="13" fill="#F4EFE6" stroke="#5B4A44" stroke-width="2.5"/><path d="M30 32v58M12 50l18-8 18 8M30 90l-12 62M30 90l12 62" fill="none" stroke="#5B4A44" stroke-width="5" stroke-linecap="round"/></symbol>'
 '<symbol id="hand" viewBox="0 0 60 40"><path d="M4 30q10-20 26-22h20q6 0 6 5t-6 5H38l14 2q5 1 4 5t-6 4H30q-14 0-26-1z" fill="#F4EFE6" stroke="#5B4A44" stroke-width="2"/></symbol>'
)

hero = ('<svg class="hero-ill" viewBox="0 0 360 250" role="img" aria-label="まつげサロンのイメージイラスト"><rect width="360" height="250" rx="18" fill="#F6E3E1"/><g filter="url(#rough)">'
        '<path d="M0 200h360" stroke="#5B4A44" stroke-width="2"/><use href="#tbed" x="30" y="110" width="300" height="110"/>'
        '<path d="M70 132q60-14 190-6" stroke="#5B4A44" stroke-width="18" stroke-linecap="round" fill="none"/><circle cx="62" cy="128" r="14" fill="#F4EFE6" stroke="#5B4A44" stroke-width="2.5"/>'
        '<circle cx="200" cy="34" r="14" fill="#F4EFE6" stroke="#5B4A44" stroke-width="2.5"/><path d="M198 50q-4 30 2 64" stroke="#5B4A44" stroke-width="22" stroke-linecap="round" fill="none"/><path d="M194 62q-20 30-34 54M206 62q10 30 2 54" stroke="#5B4A44" stroke-width="7" stroke-linecap="round" fill="none"/><use href="#hand" x="140" y="108" width="36" height="24"/><use href="#hand" x="190" y="108" width="36" height="24"/><path d="M150 100q10-8 20 0M200 100q10-8 20 0" stroke="#B5606C" stroke-width="3" fill="none" stroke-linecap="round"/>'
        '<circle cx="300" cy="50" r="22" fill="#B5606C" opacity=".25"/></g></svg>')

import engine as _e
_orig_page = _e.page
def _page(G):
    h = _orig_page(G)
    h = h.replace('<a class="btn acc" href="tel:None">電話する　None</a>', '<a class="btn acc" href="https://maps.app.goo.gl/DcU7WA9PbW4uyfmy8?g_st=ic" target="_blank" rel="noopener">Googleマップで開く</a>')
    h = h.replace('<a class="tel" href="tel:None">電話する</a>', '<a class="tel" href="#access">営業時間</a>')
    h = h.replace('<p><a class="tel" href="tel:None">None</a></p>', '<p>電話番号：お店に確認して記入します</p>')
    h = h.replace('"telephone": null, ', '').replace('"telephone": null,', '')
    return h
_e.page = _page

C = dict(main="#5B4A44", main2="#6B5852", paper="#FBF7F4", wood="#F6E3E1", acc="#B5606C", ink="#3A2E2B", gold="#E8C07A", line="#ecdcd6", on="#FBF7F4", sub="#7a6a64")
ASK = "お店に確認して記入します"
G = dict(
 place=place, title_genre="まつげサロン", description="埼玉県戸田市中町のまつげサロン「アイラッシュサロン Lunabelle」のご案内（営業用サンプル）。住所・地図を掲載しています。",
 fonts_href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700;900&family=BIZ+UDPGothic:wght@400;700&display=swap",
 font_head='"Zen Maru Gothic",sans-serif', font_body='"BIZ UDPGothic",sans-serif', name_weight=900, colors=C, radius="14px", rv_menu=True,
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs=defs, area_line="戸田市本町　戸田公園駅前ビル3F", name_small="アイラッシュサロン", name_big="Lunabelle",
 catch="戸田公園駅前ビルの3階にある、まつげサロン。<br>営業時間・メニューは、お店に確認して記入します。<br>（Googleマップの掲載より）", hero=hero, btn2=("#access", "営業時間を見る"), fixed2=("#access", "アクセス"),
 nav=[("#menu", "料金", "bag"), ("#first", "はじめて", "talk"), ("#faq", "ご質問", "first"), ("#access", "アクセス", "pin")],
 share_title="アイラッシュサロン Lunabelle（戸田市のまつげサロン）", schema="BeautySalon",
 sections=[
  scene("お出かけ前に、<br>ご確認ください。", "営業時間と場所を、まとめました。", [("料金", "メニューと料金<br>（表示例）", "#menu", ICONS["menu"]), ("ご質問", "気になることを<br>確認できます", "#faq", ICONS["talk"]), ("場所", "営業時間と<br>地図", "#access", ICONS["pin"])], style="tile"),
  price_table("料金（表示例）", "メニュー名・時間・料金は、お店に確認して記入します。下の表はイメージです。", [
    ("メニュー（表示例）", [("コース名（表示例）", ASK, ASK), ("コース名（表示例）", ASK, ASK)])],
    note="掲載内容はサンプルです。実際のメニュー・料金は、お店でご確認ください。"),
  flow("first", "はじめての方へ（表示例）", "ご来店からの流れは、お店に確認して記入します。下はイメージです。", None, "",
       [("ご予約（表示例）", "予約方法は、お店に確認して記入します。"), ("ご来店（表示例）", "お店に確認して記入します。"), ("ご案内（表示例）", "内容は、お店に確認して記入します。")]),
  reserve("ご予約（表示例）", "日にちと時間を選ぶだけのイメージです。実際のご予約方法は、お店のご方針に合わせます。", mode="menu", menus=["メニュー（表示例）"], line_text="営業日や臨時休業をお知らせ（表示例）。"),
  news([("12月01日", "営業日・営業時間のお知らせは、ここに載せます（表示例）。"), ("12月10日", "新しいメニューのご案内も、ここに載せられます（表示例）。")], "定休日はお店に確認して記入します"),
  faq([("営業時間を教えてください", None),
       ("定休日はいつですか？", None), ("料金を教えてください", None), ("予約は必要ですか？", None), ("駐車場はありますか？", None), ("支払い方法は？", None)]),
  access(place, "最寄り駅からの徒歩時間は、お店に確認して記入します", "%E5%9F%BC%E7%8E%89%E7%9C%8C%E6%88%B8%E7%94%B0%E5%B8%82%E6%9C%AC%E7%94%BA%EF%BC%91%E4%B8%81%E7%9B%AE%EF%BC%91%EF%BC%96%EF%BC%8D%EF%BC%91%EF%BC%96", title="営業時間・アクセス"),
 ],
 css="""
.fv{background:#F4F6F4;color:#22313A}
.fv .area,.fv .catch{color:#22313A}
.fv h1 .nm{font-size:clamp(56px,17vw,120px);color:#5B4A44;white-space:nowrap}
.fv .status{background:#fff;border-color:#d8dfe0}.fv .btn.line{color:#22313A;border-color:#22313A}.fv .cap{color:#5d6b72}
.tile a{background:#F6E3E1;border:none}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.menu{background:#F6E3E1}
""",
 js="",
 ticker=["住所はGoogleマップの掲載をもとにしています", "メニュー・料金・営業時間は、お店に確認して記入します"],
)

# 2026-11-30 確認修正：白いステータス表示の文字色、トップ画像の上の文字を読みやすく
G["css"] += '.fv .status,.fv-photo .status{color:#1d2b3a}.fv-photo::after{background:linear-gradient(180deg,rgba(20,24,30,.5) 0%,rgba(20,24,30,.58) 45%,rgba(20,24,30,.88) 100%)}.fv-photo h1,.fv-photo h1 .nm,.fv-photo .area,.fv-photo .kana{color:#fff}'
G["css"] += '.fv-photo .wrap p:not(.status),.fv-photo .cap,.fv-photo .catch{color:#fff!important}.fv-photo .btn.line{color:#fff!important;border-color:rgba(255,255,255,.85)!important}'
G["mq"] = ["戸田公園駅前ビル3Fのまつげサロン", "Googleの評価は3.4", "メニュー・料金は、お店に確認して記入します（表示例）", "Googleマップで場所を確認できます"]
G["mq_style"] = {"bg": "#B5606C", "fg": "#FFF7F5", "sep": "♡", "sepc": "#F2D7D9", "font": "serif"}
G["gallery"] = {"title": "まつげケアのイメージ", "items": [{"src": "img/g1.webp", "cap": "まつげのイメージ", "w": 800, "h": 600}, {"src": "img/g2.webp", "cap": "丁寧な施術（イメージ）", "w": 800, "h": 600}, {"src": "img/g3.webp", "cap": "エクステ用のまつげ（イメージ）", "w": 800, "h": 600}, {"src": "img/g4.webp", "cap": "ピンセットでの施術（イメージ）", "w": 800, "h": 600}]}
