"""実店舗デモ：demo-lp/2026-12-04/hood-kawaguchi-r5c9（お手本 genres/hanyou.py から作成）
文章はすべてお店に合わせて書き換えること。お手本の架空店舗の内容を残さない。
トップ画像：その店の業態に似たフリー素材の画像を OUT/img/hero-wide.webp（16:9）・hero-tall.webp（縦長）に置くと自動で使う。実店舗の写真・生成画像は使わない。
ほかの写真：photo("https://images.unsplash.com/…", "説明") を svg の代わりに渡す（出典は place.json の images）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *
import json, pathlib, re
SLUG, LABEL, GROUP, ORDER = "food-hanyou", "飲食店", "飲食店", 900
RESEARCH = []
OUT = "demo-lp/2026-12-04/hood-kawaguchi-r5c9"
TEMPLATE = "hanyou"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))
ASK = "お店に確認して記入します"
hero = '<svg class="hero-ill" viewBox="0 0 360 250" role="img" aria-label="飲食店のイメージ"><rect width="360" height="250" rx="18" fill="#EDE6DA"/></svg>'
import engine as _e
_orig_page = _e.page
def _page(G):
    h = _orig_page(G)
    h = re.sub(r'<span class="tag">[0-9]+万円プランの<wbr>機能イメージ</span>', '', h)
    h = h.replace('<a class="btn acc" href="tel:None">電話する　None</a>', '<a class="btn acc" href="https://www.google.com/maps/search/hood/@35.803281999999996,139.75022479999998,19z" target="_blank" rel="noopener">Googleマップで開く</a>')
    h = h.replace('<a class="tel" href="tel:None">電話する</a>', '<a class="tel" href="#access">営業時間</a>')
    h = h.replace('<p><a class="tel" href="tel:None">None</a></p>', '<p>電話番号：お店に確認して記入します</p>')
    h = h.replace('横にスワイプして見られます。※写真はイメージです。</p>', '横にスワイプして見られます。<br>※写真はイメージです。ご契約後、お店の写真に差し替えます。</p>')
    h = h.replace('"telephone": null, ', '').replace('"telephone": null,', '')
    return h
_e.page = _page
C = {'main': '#2E2A27', 'main2': '#3D3733', 'paper': '#FAF7F2', 'wood': '#EDE6DA', 'acc': '#C0562B', 'ink': '#1f1b18', 'gold': '#D9A441', 'line': '#ddd3c2', 'on': '#FAF7F2', 'sub': '#645b53'}
G = dict(
 place=place, title_genre="飲食店", description="埼玉県埼玉県川口市付近の飲食店「hood」のご案内（営業用サンプル）。住所・地図を掲載しています。",
 fonts_href="https://fonts.googleapis.com/css2?family=Shippori+Mincho+B1:wght@500;700;800&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap",
 font_head='"Shippori Mincho B1",serif', font_body='"Zen Kaku Gothic New",sans-serif', name_weight=800, colors=C, radius="10px",
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs="", area_line="埼玉県川口市付近　飲食店", name_small="飲食店", name_big="hood",
 catch="Googleマップに載っている飲食店です。<br>メニュー・料金・営業時間は、お店に確認して記入します。<br>（案件の登録情報より）", hero=hero, btn2=("#access", "営業時間を見る"), fixed2=("#access", "アクセス"),
 nav=[("#menu", "料金", "menu"), ("#first", "はじめて", "talk"), ("#faq", "ご質問", "first"), ("#access", "アクセス", "pin")],
 share_title="hood（飲食店）", schema="Restaurant",
 sections=[
  scene("お出かけ前に、<br>ご確認ください。", "営業時間と場所を、まとめました。", [("料金", "メニューと料金<br>（表示例）", "#menu", ICONS["menu"]), ("ご質問", "気になることを<br>確認できます", "#faq", ICONS["talk"]), ("場所", "営業時間と<br>地図", "#access", ICONS["pin"])], style="tile"),
  price_table("料金（表示例）", "メニュー名・料金は、お店に確認して記入します。下の表はイメージです。", [('メニュー（表示例）', [('お料理（表示例）', '', '要確認'), ('お飲み物（表示例）', '', '要確認')])],
    note="掲載内容はサンプルです。実際のメニュー・料金は、お店でご確認ください。"),
  flow("first", "はじめての方へ（表示例）", "ご来店からの流れは、お店に確認して記入します。下はイメージです。", None, "",
       [("ご予約（表示例）", "予約の要否は、お店に確認して記入します。"), ("ご来店（表示例）", "お店に確認して記入します。"), ("ご注文（表示例）", "内容は、お店に確認して記入します。")]),
  reserve("ご予約（表示例）", "日にちと時間を選ぶだけのイメージです。実際のご予約方法は、お店のご方針に合わせます。", mode="menu", menus=["お料理（表示例）"], line_text="営業日や臨時休業をお知らせ（表示例）。"),
  news([("12月01日", "営業日・営業時間のお知らせは、ここに載せます（表示例）。")], "定休日はお店に確認して記入します"),
  faq([("営業時間を教えてください", None), ("定休日はいつですか？", None), ("料金を教えてください", None), ("予約は必要ですか？", None), ("駐車場はありますか？", None), ("支払い方法は？", None)]),
  access(place, "最寄り駅からの徒歩時間は、お店に確認して記入します", "35.803282,139.750225", title="営業時間・アクセス"),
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
G["mq"] = ['飲食店「hood」のご案内（営業用サンプル）', 'メニュー・料金・営業時間は、お店に確認して記入します（表示例）', 'Googleマップで場所を確認できます']
G["mq_style"] = {"bg": "#C0562B", "fg": "#FFF7F0", "sep": "◆", "sepc": "#F0C9A8", "font": "serif"}
G["gallery"] = {"title": "飲食店のイメージ", "items": [{'src': 'img/g1.webp', 'cap': 'コーヒーのイメージ', 'w': 800, 'h': 600}, {'src': 'img/g2.webp', 'cap': 'お料理のイメージ', 'w': 800, 'h': 600}, {'src': 'img/g3.webp', 'cap': 'パンのイメージ', 'w': 800, 'h': 600}]}
