"""実店舗デモ：demo-lp/2026-12-03/hair-salon-uchizawa-t3w8（お手本 genres/beauty.py から作成）
文章はすべてお店に合わせて書き換えること。お手本の架空店舗の内容を残さない。
トップ画像：その店の業態に似たフリー素材の画像を OUT/img/hero-wide.webp（16:9）・hero-tall.webp（縦長）に置くと自動で使う。実店舗の写真・生成画像は使わない。
ほかの写真：photo("https://images.unsplash.com/…", "説明") を svg の代わりに渡す（出典は place.json の images）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *
import json, pathlib, re
SLUG, LABEL, GROUP, ORDER = "shop-hair-salon-uchizawa-t3w8", "美容室", "実店舗", 900
RESEARCH = []
OUT = "demo-lp/2026-12-03/hair-salon-uchizawa-t3w8"
TEMPLATE = "beauty"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))
hero = '<svg class="hero-ill" viewBox="0 0 360 250" role="img" aria-label="美容室のイメージ"><rect width="360" height="250" rx="18" fill="#F3E6E1"/></svg>'
import engine as _e
_orig_page = _e.page
def _page(G):
    h = _orig_page(G)
    h = h.replace('<a class="btn acc" href="tel:None">電話する　None</a>', '<a class="btn acc" href="https://maps.app.goo.gl/tkscgpQmSBCsNGjy8?g_st=ic" target="_blank" rel="noopener">Googleマップで開く</a>')
    h = h.replace('<a class="tel" href="tel:None">電話する</a>', '<a class="tel" href="#access">営業時間</a>')
    h = h.replace('<p><a class="tel" href="tel:None">None</a></p>', '<p>電話番号：お店に確認して記入します</p>')
    h = re.sub(r'<span class="tag">[0-9]+万円プランの<wbr>機能イメージ</span>','',h)
    h = h.replace('"telephone": null, ', '').replace('"telephone": null,', '')
    return h
_e.page = _page
C = {'main': '#4A3B3B', 'main2': '#5A4949', 'paper': '#FBF7F5', 'wood': '#F3E6E1', 'acc': '#B5606C', 'ink': '#2e2424', 'gold': '#E0B26A', 'line': '#e8d9d3', 'on': '#FBF7F5', 'sub': '#7a6a68'}
G = dict(
 place=place, title_genre="美容室", description="埼玉県蕨市南町の美容室「ヘアーサロンウチザワ」のご案内（営業用サンプル）。住所・地図を掲載しています。",
 fonts_href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700;900&family=BIZ+UDPGothic:wght@400;700&display=swap",
 font_head='"Zen Maru Gothic",sans-serif'.replace("'", ""), font_body='"BIZ UDPGothic",sans-serif'.replace("'", ""), name_weight=900, colors=C, radius="10px",
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs="", area_line="蕨市・南町　美容室", name_small="ヘアーサロン", name_big="ヘアーサロンウチザワ",
 catch="蕨市の美容室。<br>営業時間・メニュー・料金は、お店に確認して記入します。<br>（Googleマップの掲載より）", hero=hero, btn2=("#access", "営業時間を見る"), fixed2=("#access", "アクセス"),
 nav=[("#menu", "料金", "menu"), ("#first", "はじめて", "talk"), ("#faq", "ご質問", "first"), ("#access", "アクセス", "pin")],
 share_title="ヘアーサロンウチザワ（美容室）", schema="HairSalon",
 sections=[
  scene("お出かけ前に、<br>ご確認ください。", "営業時間と場所を、まとめました。", [("料金", "内容と料金<br>（表示例）", "#menu", ICONS["menu"]), ("ご質問", "気になることを<br>確認できます", "#faq", ICONS["talk"]), ("場所", "営業時間と<br>地図", "#access", ICONS["pin"])], style="tile"),
  price_table("料金（表示例）", "メニュー名・時間・料金は、お店に確認して記入します。下の表はイメージです。", [('メニュー（表示例）', [('カット（表示例）', '', '要確認'), ('カラー（表示例）', '', '要確認')])],
    note="掲載内容はサンプルです。実際の内容・料金は、お店でご確認ください。"),
  flow("first", "ご来店の流れ（表示例）", "ご来店からの流れは、お店に確認して記入します。下はイメージです。", None, "",
       [("ご来店前（表示例）", "予約の要否は、お店に確認して記入します。"), ("ご来店（表示例）", "お店に確認して記入します。"), ("ご案内（表示例）", "内容は、お店に確認して記入します。")]),
  reserve("ご予約（表示例）", "日にちと時間は表示例です（営業日・時間は未確認のため仮の表示）。実際のご予約方法は、お店のご方針に合わせます。", mode="menu", menus=["カット（表示例）"], line_text="営業日や臨時休業をお知らせ（表示例）。"),
  news([("12月01日", "営業日・営業時間のお知らせは、ここに載せます（表示例）。")], "定休日はお店に確認して記入します"),
  faq([("営業時間を教えてください", None), ("定休日はいつですか？", None), ("料金を教えてください", None), ("予約は必要ですか？", None), ("駐車場はありますか？", None), ("支払い方法は？", None)]),
  access(place, "最寄り駅からの徒歩時間は、お店に確認して記入します", "%E5%9F%BC%E7%8E%89%E7%9C%8C%E8%95%A8%E5%B8%82%E5%8D%97%E7%94%BA2%E4%B8%81%E7%9B%AE14-23%20%E3%83%98%E3%82%A2%E3%83%BC%E3%82%B5%E3%83%AD%E3%83%B3%E3%82%A6%E3%83%81%E3%82%B6%E3%83%AF", title="営業時間・アクセス"),
 ],
 css="""
.fv h1 .nm{font-size:clamp(40px,12vw,100px);white-space:normal;line-height:1.1}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.fv-photo .status{color:#fff;background:rgba(0,0,0,.55);border-color:rgba(255,255,255,.5)}.fv-photo::after{background:linear-gradient(180deg,rgba(20,24,30,.5) 0%,rgba(20,24,30,.58) 45%,rgba(20,24,30,.88) 100%)}
.fv-photo h1,.fv-photo h1 .nm,.fv-photo .area,.fv-photo .kana{color:#fff}
.fv-photo .wrap p:not(.status),.fv-photo .cap,.fv-photo .catch{color:#fff!important}.fv-photo .btn.line{color:#fff!important;border-color:rgba(255,255,255,.85)!important}
""",
 js="",
 ticker=["住所はGoogleマップの掲載をもとにしています", "メニュー・料金・営業時間は、お店に確認して記入します"],
)
G["mq"] = ['蕨市南町の美容室', 'メニュー・料金・営業時間は、お店に確認して記入します（表示例）', 'Googleマップで場所を確認できます']
G["mq_style"] = {"bg": "#B5606C", "fg": "#FFFFFF", "sep": "◆", "sepc": "#E0B26A", "font": "serif"}
G["gallery"] = {"title": "美容室のイメージ", "items": [{'src': 'img/g1.webp', 'cap': '施術のイメージ', 'w': 800, 'h': 600}, {'src': 'img/g2.webp', 'cap': 'ヘアカットのイメージ', 'w': 800, 'h': 600}, {'src': 'img/g3.webp', 'cap': 'カットのイメージ', 'w': 800, 'h': 600}]}
