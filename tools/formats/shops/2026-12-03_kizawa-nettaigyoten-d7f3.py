"""実店舗デモ：demo-lp/2026-12-03/kizawa-nettaigyoten-d7f3（お手本 genres/hanyou.py から作成）
文章はすべてお店に合わせて書き換えること。お手本の架空店舗の内容を残さない。
トップ画像：その店の業態に似たフリー素材の画像を OUT/img/hero-wide.webp（16:9）・hero-tall.webp（縦長）に置くと自動で使う。実店舗の写真・生成画像は使わない。
ほかの写真：photo("https://images.unsplash.com/…", "説明") を svg の代わりに渡す（出典は place.json の images）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *
import json, pathlib, re
SLUG, LABEL, GROUP, ORDER = "shop-kizawa-nettaigyoten-d7f3", "熱帯魚店", "実店舗", 900
RESEARCH = []
OUT = "demo-lp/2026-12-03/kizawa-nettaigyoten-d7f3"
TEMPLATE = "hanyou"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))
hero = '<svg class="hero-ill" viewBox="0 0 360 250" role="img" aria-label="熱帯魚店のイメージ"><rect width="360" height="250" rx="18" fill="#DCEAEE"/></svg>'
import engine as _e
_orig_page = _e.page
def _page(G):
    h = _orig_page(G)
    h = h.replace('<a class="btn acc" href="tel:None">電話する　None</a>', '<a class="btn acc" href="https://maps.app.goo.gl/m3pC3JPqZUVSpcNm7?g_st=ic" target="_blank" rel="noopener">Googleマップで開く</a>')
    h = h.replace('<a class="tel" href="tel:None">電話する</a>', '<a class="tel" href="#access">営業時間</a>')
    h = h.replace('<p><a class="tel" href="tel:None">None</a></p>', '<p>電話番号：お店に確認して記入します</p>')
    h = re.sub(r'<span class="tag">[0-9]+万円プランの<wbr>機能イメージ</span>','',h)
    h = h.replace('"telephone": null, ', '').replace('"telephone": null,', '')
    return h
_e.page = _page
C = {'main': '#16384A', 'main2': '#1F4B61', 'paper': '#F4F8F9', 'wood': '#DCEAEE', 'acc': '#E07B28', 'ink': '#102530', 'gold': '#F2B63C', 'line': '#c9dce2', 'on': '#F4F8F9', 'sub': '#4f6670'}
G = dict(
 place=place, title_genre="熱帯魚店", description="埼玉県戸田市喜沢の熱帯魚店「喜沢熱帯魚店」のご案内（営業用サンプル）。住所・地図を掲載しています。",
 fonts_href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700;900&family=BIZ+UDPGothic:wght@400;700&display=swap",
 font_head='"Zen Maru Gothic",sans-serif'.replace("'", ""), font_body='"BIZ UDPGothic",sans-serif'.replace("'", ""), name_weight=900, colors=C, radius="10px",
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs="", area_line="戸田市・喜沢　熱帯魚店", name_small="熱帯魚", name_big="喜沢熱帯魚店",
 catch="戸田市の熱帯魚店。<br>営業時間・メニュー・料金は、お店に確認して記入します。<br>（Googleマップの掲載より）", hero=hero, btn2=("#access", "営業時間を見る"), fixed2=("#access", "アクセス"),
 nav=[("#menu", "料金", "menu"), ("#first", "はじめて", "talk"), ("#faq", "ご質問", "first"), ("#access", "アクセス", "pin")],
 share_title="喜沢熱帯魚店（熱帯魚店）", schema="LocalBusiness",
 sections=[
  scene("お出かけ前に、<br>ご確認ください。", "営業時間と場所を、まとめました。", [("料金", "内容と料金<br>（表示例）", "#menu", ICONS["menu"]), ("ご質問", "気になることを<br>確認できます", "#faq", ICONS["talk"]), ("場所", "営業時間と<br>地図", "#access", ICONS["pin"])], style="tile"),
  price_table("取り扱い（表示例）", "取り扱いの生体・用品・料金は、お店に確認して記入します。下の表はイメージです。", [('取り扱い（表示例）', [('熱帯魚（表示例）', '', '要確認'), ('水槽・用品（表示例）', '', '要確認')])],
    note="掲載内容はサンプルです。実際の内容・料金は、お店でご確認ください。"),
  flow("first", "ご来店の流れ（表示例）", "ご来店からの流れは、お店に確認して記入します。下はイメージです。", None, "",
       [("ご来店前（表示例）", "予約の要否は、お店に確認して記入します。"), ("ご来店（表示例）", "お店に確認して記入します。"), ("ご案内（表示例）", "内容は、お店に確認して記入します。")]),
  news([("12月01日", "営業日・営業時間のお知らせは、ここに載せます（表示例）。")], "定休日はお店に確認して記入します"),
  faq([("営業時間を教えてください", None), ("定休日はいつですか？", None), ("料金を教えてください", None), ("予約は必要ですか？", None), ("駐車場はありますか？", None), ("支払い方法は？", None)]),
  access(place, "最寄り駅からの徒歩時間は、お店に確認して記入します", "%E5%9F%BC%E7%8E%89%E7%9C%8C%E6%88%B8%E7%94%B0%E5%B8%82%E5%96%9C%E6%B2%A22%E4%B8%81%E7%9B%AE41-7%20%E7%A7%8B%E5%85%83%E3%82%B3%E3%83%BC%E3%83%9DA%E6%A3%9F%20%E5%96%9C%E6%B2%A2%E7%86%B1%E5%B8%AF%E9%AD%9A%E5%BA%97", title="営業時間・アクセス"),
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
G["mq"] = ['戸田市喜沢の熱帯魚店', '取り扱い・料金・営業時間は、お店に確認して記入します（表示例）', 'Googleマップで場所を確認できます']
G["mq_style"] = {"bg": "#E07B28", "fg": "#FFFFFF", "sep": "◆", "sepc": "#F2B63C", "font": "serif"}
G["gallery"] = {"title": "熱帯魚店のイメージ", "items": [{'src': 'img/g1.webp', 'cap': '熱帯魚のイメージ', 'w': 800, 'h': 600}, {'src': 'img/g2.webp', 'cap': '小さな魚のイメージ', 'w': 800, 'h': 600}]}
