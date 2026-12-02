"""実店舗デモ：demo-lp/2026-12-03/sushiwa-toda-h6n2（お手本 genres/sushi.py から作成）
文章はすべてお店に合わせて書き換えること。お手本の架空店舗の内容を残さない。
トップ画像：その店の業態に似たフリー素材の画像を OUT/img/hero-wide.webp（16:9）・hero-tall.webp（縦長）に置くと自動で使う。実店舗の写真・生成画像は使わない。
ほかの写真：photo("https://images.unsplash.com/…", "説明") を svg の代わりに渡す（出典は place.json の images）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *
import json, pathlib
SLUG, LABEL, GROUP, ORDER = "food-sushi", "寿司店", "飲食店", 900
RESEARCH = []
OUT = "demo-lp/2026-12-03/sushiwa-toda-h6n2"
TEMPLATE = "sushi"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))
ASK = "お店に確認して記入します"
hero = '<svg class="hero-ill" viewBox="0 0 360 250" role="img" aria-label="寿司店のイメージ"><rect width="360" height="250" rx="18" fill="#ECE6D8"/></svg>'
import engine as _e
_orig_page = _e.page
def _page(G):
    h = _orig_page(G)
    h = h.replace('<a class="btn acc" href="tel:None">電話する　None</a>', '<a class="btn acc" href="https://maps.app.goo.gl/8sabqRjXPJVrL97o8?g_st=ic" target="_blank" rel="noopener">Googleマップで開く</a>')
    h = h.replace('<a class="tel" href="tel:None">電話する</a>', '<a class="tel" href="#access">営業時間</a>')
    h = h.replace('<p><a class="tel" href="tel:None">None</a></p>', '<p>電話番号：お店に確認して記入します</p>')
    h = h.replace('"telephone": null, ', '').replace('"telephone": null,', '')
    return h
_e.page = _page
C = {'main': '#1F2A36', 'main2': '#2B3947', 'paper': '#F8F5EF', 'wood': '#ECE6D8', 'acc': '#B8322A', 'ink': '#1a222b', 'gold': '#C9A24B', 'line': '#ddd5c2', 'on': '#F8F5EF', 'sub': '#5d6670'}
G = dict(
 place=place, title_genre="寿司店", description="埼玉県戸田市上戸田の寿司店「寿司和」のご案内（営業用サンプル）。住所・地図を掲載しています。",
 fonts_href="https://fonts.googleapis.com/css2?family=Shippori+Mincho+B1:wght@500;700;800&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap",
 font_head='"Shippori Mincho B1",serif', font_body='"Zen Kaku Gothic New",sans-serif', name_weight=800, colors=C, radius="10px",
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs="", area_line="戸田市上戸田　寿司店", name_small="寿司店", name_big="寿司和",
 catch="戸田市上戸田の寿司店。<br>営業時間・お品書きは、お店に確認して記入します。<br>（Googleマップの掲載より）", hero=hero, btn2=("#access", "営業時間を見る"), fixed2=("#access", "アクセス"),
 nav=[("#menu", "料金", "menu"), ("#first", "はじめて", "talk"), ("#faq", "ご質問", "first"), ("#access", "アクセス", "pin")],
 share_title="寿司和（戸田市の寿司店）", schema="Restaurant",
 sections=[
  scene("お出かけ前に、<br>ご確認ください。", "営業時間と場所を、まとめました。", [("料金", "メニューと料金<br>（表示例）", "#menu", ICONS["menu"]), ("ご質問", "気になることを<br>確認できます", "#faq", ICONS["talk"]), ("場所", "営業時間と<br>地図", "#access", ICONS["pin"])], style="tile"),
  price_table("料金（表示例）", "メニュー名・料金は、お店に確認して記入します。下の表はイメージです。", [('お品書き（表示例）', [('にぎり（表示例）', '要確認（お店に確認して記入します）', '要確認（お店に確認して記入します）'), ('ちらし（表示例）', '要確認（お店に確認して記入します）', '要確認（お店に確認して記入します）')])],
    note="掲載内容はサンプルです。実際のメニュー・料金は、お店でご確認ください。"),
  flow("first", "はじめての方へ（表示例）", "ご来店からの流れは、お店に確認して記入します。下はイメージです。", None, "",
       [("ご予約（表示例）", "予約の要否は、お店に確認して記入します。"), ("ご来店（表示例）", "お店に確認して記入します。"), ("ご注文（表示例）", "内容は、お店に確認して記入します。")]),
  reserve("ご予約（表示例）", "日にちと時間を選ぶだけのイメージです。実際のご予約方法は、お店のご方針に合わせます。", mode="menu", menus=["にぎり（表示例）"], line_text="営業日や臨時休業をお知らせ（表示例）。"),
  news([("12月01日", "営業日・営業時間のお知らせは、ここに載せます（表示例）。")], "定休日はお店に確認して記入します"),
  faq([("営業時間を教えてください", None), ("定休日はいつですか？", None), ("料金を教えてください", None), ("予約は必要ですか？", None), ("駐車場はありますか？", None), ("支払い方法は？", None)]),
  access(place, "最寄り駅からの徒歩時間は、お店に確認して記入します", "%E5%9F%BC%E7%8E%89%E7%9C%8C%E6%88%B8%E7%94%B0%E5%B8%82%E4%B8%8A%E6%88%B8%E7%94%B04%E4%B8%81%E7%9B%AE6-5", title="営業時間・アクセス"),
 ],
 css="""
.fv h1 .nm{font-size:clamp(56px,17vw,120px);white-space:nowrap}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.fv-photo .status{color:#1d2b3a}.fv-photo::after{background:linear-gradient(180deg,rgba(20,24,30,.5) 0%,rgba(20,24,30,.58) 45%,rgba(20,24,30,.88) 100%)}
.fv-photo h1,.fv-photo h1 .nm,.fv-photo .area,.fv-photo .kana{color:#fff}
.fv-photo .wrap p:not(.status),.fv-photo .cap,.fv-photo .catch{color:#fff!important}.fv-photo .btn.line{color:#fff!important;border-color:rgba(255,255,255,.85)!important}
""",
 js="",
 ticker=["住所はGoogleマップの掲載をもとにしています", "メニュー・料金・営業時間は、お店に確認して記入します"],
)
G["mq"] = ['戸田市上戸田の寿司店', 'お品書き・料金・営業時間は、お店に確認して記入します（表示例）', 'Googleマップで場所を確認できます']
G["mq_style"] = {"bg": "#B8322A", "fg": "#FFF7F2", "sep": "◆", "sepc": "#F2D3C8", "font": "serif"}
G["gallery"] = {"title": "寿司店のイメージ", "items": [{'src': 'img/g1.webp', 'cap': 'にぎり寿司のイメージ', 'w': 800, 'h': 600}, {'src': 'img/g2.webp', 'cap': 'にぎり寿司の盛り合わせ（イメージ）', 'w': 800, 'h': 600}, {'src': 'img/g3.webp', 'cap': 'にぎり寿司のイメージ', 'w': 800, 'h': 600}]}
