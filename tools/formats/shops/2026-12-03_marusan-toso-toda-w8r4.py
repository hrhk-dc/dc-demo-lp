"""実店舗デモ：demo-lp/2026-12-03/marusan-toso-toda-w8r4（お手本 genres/tosou.py から作成）
文章はすべてお店に合わせて書き換えること。お手本の架空店舗の内容を残さない。
トップ画像：その店の業態に似たフリー素材の画像を OUT/img/hero-wide.webp（16:9）・hero-tall.webp（縦長）に置くと自動で使う。実店舗の写真・生成画像は使わない。
ほかの写真：photo("https://images.unsplash.com/…", "説明") を svg の代わりに渡す（出典は place.json の images）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *
import json, pathlib
SLUG, LABEL, GROUP, ORDER = "build-tosou", "塗装会社", "建築・土木", 900
RESEARCH = []
OUT = "demo-lp/2026-12-03/marusan-toso-toda-w8r4"
TEMPLATE = "tosou"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))
ASK = "会社に確認して記入します"
hero = '<svg class="hero-ill" viewBox="0 0 360 250" role="img" aria-label="塗装会社のイメージ"><rect width="360" height="250" rx="18" fill="#E8ECEE"/></svg>'
import engine as _e
_orig_page = _e.page
def _page(G):
    h = _orig_page(G)
    h = h.replace('<a class="btn acc" href="tel:None">電話する　None</a>', '<a class="btn acc" href="https://maps.app.goo.gl/swT7BEeU2BSNMcadA?g_st=ic" target="_blank" rel="noopener">Googleマップで開く</a>')
    h = h.replace('<a class="tel" href="tel:None">電話する</a>', '<a class="tel" href="#access">営業時間</a>')
    h = h.replace('<p><a class="tel" href="tel:None">None</a></p>', '<p>電話番号：会社に確認して記入します</p>')
    h = h.replace('"telephone": null, ', '').replace('"telephone": null,', '')
    return h
_e.page = _page
C = {'main': '#2F4858', 'main2': '#3B5A6E', 'paper': '#F7F7F4', 'wood': '#E8ECEE', 'acc': '#D9822B', 'ink': '#1b2830', 'gold': '#E3B04B', 'line': '#d5dde1', 'on': '#F7F7F4', 'sub': '#5b6a73'}
G = dict(
 place=place, title_genre="塗装会社", description="埼玉県戸田市上戸田の塗装会社「マルサン塗装社」のご案内（営業用サンプル）。住所・地図を掲載しています。",
 fonts_href="https://fonts.googleapis.com/css2?family=Shippori+Mincho+B1:wght@500;700;800&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap",
 font_head='"Shippori Mincho B1",serif', font_body='"Zen Kaku Gothic New",sans-serif', name_weight=800, colors=C, radius="10px",
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs="", area_line="戸田市上戸田　塗装会社", name_small="", name_big="マルサン塗装社",
 catch="戸田市上戸田の塗装会社。<br>対応内容・料金・営業時間は、会社に確認して記入します。<br>（Googleマップの掲載より）", hero=hero, btn2=("#access", "営業時間を見る"), fixed2=("#access", "アクセス"),
 nav=[("#menu", "料金", "menu"), ("#first", "はじめて", "talk"), ("#faq", "ご質問", "first"), ("#access", "アクセス", "pin")],
 share_title="マルサン塗装社（戸田市の塗装会社）", schema="HomeAndConstructionBusiness",
 sections=[
  scene("お出かけ前に、<br>ご確認ください。", "営業時間と場所を、まとめました。", [("料金", "対応内容と料金<br>（表示例）", "#menu", ICONS["menu"]), ("ご質問", "気になることを<br>確認できます", "#faq", ICONS["talk"]), ("場所", "営業時間と<br>地図", "#access", ICONS["pin"])], style="tile"),
  price_table("料金（表示例）", "対応内容・料金は、会社に確認して記入します。下の表はイメージです。", [('対応内容（表示例）', [('外壁塗装（表示例）', '要確認（会社に確認して記入します）', '要確認（会社に確認して記入します）'), ('屋根塗装（表示例）', '要確認（会社に確認して記入します）', '要確認（会社に確認して記入します）')])],
    note="掲載内容はサンプルです。実際の対応内容・料金は、会社でご確認ください。"),
  flow("first", "ご相談の流れ（表示例）", "ご相談・お見積りからの流れは、会社に確認して記入します。下はイメージです。", None, "",
       [("ご相談（表示例）", "ご相談方法は、会社に確認して記入します。"), ("ご相談・お見積り（表示例）", "会社に確認して記入します。"), ("ご契約（表示例）", "内容は、会社に確認して記入します。")]),
  reserve("ご相談予約（表示例）", "日にちと時間を選ぶだけのイメージです。実際のご予約方法は、会社のご方針に合わせます。", mode="menu", menus=["外壁塗装（表示例）"], line_text="営業日や臨時休業をお知らせ（表示例）。"),
  news([("12月01日", "営業日・営業時間のお知らせは、ここに載せます（表示例）。")], "定休日は会社に確認して記入します"),
  faq([("営業時間を教えてください", None), ("定休日はいつですか？", None), ("料金を教えてください", None), ("予約は必要ですか？", None), ("駐車場はありますか？", None), ("支払い方法は？", None)]),
  access(place, "最寄り駅からの徒歩時間は、会社に確認して記入します", "%E5%9F%BC%E7%8E%89%E7%9C%8C%E6%88%B8%E7%94%B0%E5%B8%82%E4%B8%8A%E6%88%B8%E7%94%B04%E4%B8%81%E7%9B%AE7-6", title="営業時間・アクセス"),
 ],
 css="""
.fv h1 .nm{font-size:clamp(56px,17vw,120px);white-space:nowrap}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.fv-photo .status{color:#1d2b3a}.fv-photo::after{background:linear-gradient(180deg,rgba(20,24,30,.5) 0%,rgba(20,24,30,.58) 45%,rgba(20,24,30,.88) 100%)}
.fv-photo h1,.fv-photo h1 .nm,.fv-photo .area,.fv-photo .kana{color:#fff}
.fv-photo .wrap p:not(.status),.fv-photo .cap,.fv-photo .catch{color:#fff!important}.fv-photo .btn.line{color:#fff!important;border-color:rgba(255,255,255,.85)!important}
""",
 js="",
 ticker=["住所はGoogleマップの掲載をもとにしています", "メニュー・料金・営業時間は、会社に確認して記入します"],
)
G["mq"] = ['戸田市上戸田の塗装会社', '対応内容・料金・営業時間は、会社に確認して記入します（表示例）', 'Googleマップで場所を確認できます']
G["mq_style"] = {"bg": "#2F4858", "fg": "#F7F7F4", "sep": "◆", "sepc": "#E3B04B", "font": "serif"}
G["gallery"] = {"title": "塗装会社のイメージ", "items": [{'src': 'img/g1.webp', 'cap': 'ローラーでの塗装（イメージ）', 'w': 800, 'h': 600}, {'src': 'img/g2.webp', 'cap': '刷毛での塗装（イメージ）', 'w': 800, 'h': 600}, {'src': 'img/g3.webp', 'cap': 'ローラー塗装のイメージ', 'w': 800, 'h': 600}]}
