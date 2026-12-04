"""実店舗デモ：demo-lp/2026-12-04/asian-restaurant-haruka-n9w5（お手本 genres/bistro.py から作成）
文章はすべてお店に合わせて書き換えること。お手本の架空店舗の内容を残さない。
トップ画像：その店の業態に似たフリー素材の画像を OUT/img/hero-wide.webp（16:9）・hero-tall.webp（縦長）に置くと自動で使う。実店舗の写真・生成画像は使わない。
ほかの写真：photo("https://images.unsplash.com/…", "説明") を svg の代わりに渡す（出典は place.json の images）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *
import json, pathlib, re
SLUG, LABEL, GROUP, ORDER = "shop-asian-restaurant-haruka-n9w5", "飲食店", "実店舗", 900
RESEARCH = []
OUT = "demo-lp/2026-12-04/asian-restaurant-haruka-n9w5"
TEMPLATE = "bistro"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))
hero = '<svg class="hero-ill" viewBox="0 0 360 250" role="img" aria-label="飲食店のイメージ"><rect width="360" height="250" rx="18" fill="#EFE4D6"/></svg>'
import engine as _e
_orig_page = _e.page
def _page(G):
    h = _orig_page(G)
    h = h.replace('<a class="btn acc" href="tel:None">電話する　None</a>', '<a class="btn acc" href="https://maps.app.goo.gl/6M3sXhpNQ7EVatjX8?g_st=ic" target="_blank" rel="noopener">Googleマップで開く</a>')
    h = h.replace('<a class="tel" href="tel:None">電話する</a>', '<a class="tel" href="#access">営業時間</a>')
    h = h.replace('<p><a class="tel" href="tel:None">None</a></p>', '<p>電話番号：お店に確認して記入します</p>')
    h = h.replace('"telephone": null, ', '').replace('"telephone": null,', '')
    return h
_e.page = _page
C = {'main': '#3A2A22', 'main2': '#4B372D', 'paper': '#FAF6F0', 'wood': '#EFE4D6', 'acc': '#B8402C', 'ink': '#2a1d17', 'gold': '#D9A441', 'line': '#e4d6c4', 'on': '#FAF6F0', 'sub': '#7a6a5e'}
G = dict(
 place=place, title_genre="飲食店", description="埼玉県さいたま市浦和区高砂の飲食店「アジアンレストラン ハルカ」のご案内（営業用サンプル）。住所・地図を掲載しています。",
 fonts_href="https://fonts.googleapis.com/css2?family=Shippori+Mincho+B1:wght@500;700;800&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap",
 font_head='"Shippori Mincho B1",serif'.replace("'", ""), font_body='"Zen Kaku Gothic New",sans-serif'.replace("'", ""), name_weight=800, colors=C, radius="10px",
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs="", area_line="さいたま市浦和区・高砂　飲食店", name_small="飲食店", name_big="アジアンレストラン ハルカ",
 catch="さいたま市浦和区の飲食店。<br>営業時間・メニュー・料金は、お店に確認して記入します。<br>（Googleマップの掲載より）", hero=hero, btn2=("#access", "営業時間を見る"), fixed2=("#access", "アクセス"),
 nav=[("#menu", "料金", "menu"), ("#first", "はじめて", "talk"), ("#faq", "ご質問", "first"), ("#access", "アクセス", "pin")],
 share_title="アジアンレストラン ハルカ（飲食店）", schema="Restaurant",
 sections=[
  scene("お出かけ前に、<br>ご確認ください。", "営業時間と場所を、まとめました。", [("料金", "内容と料金<br>（表示例）", "#menu", ICONS["menu"]), ("ご質問", "気になることを<br>確認できます", "#faq", ICONS["talk"]), ("場所", "営業時間と<br>地図", "#access", ICONS["pin"])], style="tile"),
  price_table("お品書き（表示例）", "お品書きと料金は、お店に確認して記入します。下の表はイメージです。", [('お品書き（表示例）', [('お食事（表示例）', '', '要確認'), ('お飲み物（表示例）', '', '要確認')])],
    note="掲載内容はサンプルです。実際の内容・料金は、お店でご確認ください。"),
  flow("first", "ご来店の流れ（表示例）", "ご来店からの流れは、お店に確認して記入します。下はイメージです。", None, "",
       [("ご来店前（表示例）", "予約の要否は、お店に確認して記入します。"), ("ご来店（表示例）", "お店に確認して記入します。"), ("ご案内（表示例）", "内容は、お店に確認して記入します。")]),
  reserve("ご予約（表示例）", "日にち・人数・時間を選ぶだけ。定休日は選べないようになっています（表示例）。", mode="people", line_text="臨時休業やお知らせをお届けします（表示例）。"),
  news([("12月01日", "営業日・営業時間のお知らせは、ここに載せます（表示例）。")], "定休日はお店に確認して記入します"),
  faq([("営業時間を教えてください", None), ("定休日はいつですか？", None), ("料金を教えてください", None), ("予約は必要ですか？", None), ("駐車場はありますか？", None), ("支払い方法は？", None)]),
  access(place, "最寄り駅からの徒歩時間は、お店に確認して記入します", "%E5%9F%BC%E7%8E%89%E7%9C%8C%E3%81%95%E3%81%84%E3%81%9F%E3%81%BE%E5%B8%82%E6%B5%A6%E5%92%8C%E5%8C%BA%E9%AB%98%E7%A0%823%E4%B8%81%E7%9B%AE10-1%20Shintei%20Urawa%20Building%201F%20%E3%82%A2%E3%82%B8%E3%82%A2%E3%83%B3%E3%83%AC%E3%82%B9%E3%83%88%E3%83%A9%E3%83%B3%20%E3%83%8F%E3%83%AB%E3%82%AB", title="営業時間・アクセス"),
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
G["mq"] = ['さいたま市浦和区の飲食店', 'お品書き・料金・営業時間は、お店に確認して記入します（表示例）', 'Googleマップで場所を確認できます']
G["mq_style"] = {"bg": "#B8402C", "fg": "#FFFFFF", "sep": "◆", "sepc": "#D9A441", "font": "serif"}
G["gallery"] = {"title": "飲食店のイメージ", "items": [{'src': 'img/g1.webp', 'cap': 'テーブルのイメージ', 'w': 800, 'h': 600}, {'src': 'img/g2.webp', 'cap': '店内のイメージ', 'w': 800, 'h': 600}]}
