"""実店舗デモ：demo-lp/2026-12-04/tent-1010-t4k8（お手本 genres/seitai.py から作成）
文章はすべてお店に合わせて書き換えること。お手本の架空店舗の内容を残さない。
トップ画像：Geminiで作った画像を OUT/img/hero-wide.webp（16:9）・hero-tall.webp（縦長）に置くと自動で使う。
ほかの写真：photo("https://images.unsplash.com/…", "説明") を svg の代わりに渡す（出典は place.json の images）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "other-hanyou", "汎用（例：クリーニング）", "その他", 10
RESEARCH = []

import json, pathlib
OUT = "demo-lp/2026-12-04/tent-1010-t4k8"
TEMPLATE = "hanyou"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="3"/><feDisplacementMap in="SourceGraphic" scale="1.2"/></filter>'
 '<symbol id="tbed" viewBox="0 0 300 110"><rect x="10" y="34" width="280" height="26" rx="6" fill="#F4EFE6" stroke="#1F2A2E" stroke-width="2.5"/><rect x="14" y="26" width="60" height="12" rx="6" fill="#fff" stroke="#1F2A2E" stroke-width="2"/><path d="M40 60v44M260 60v44M40 84h220" stroke="#1F2A2E" stroke-width="5"/></symbol>'
 '<symbol id="hito" viewBox="0 0 60 160"><circle cx="30" cy="18" r="13" fill="#F4EFE6" stroke="#1F2A2E" stroke-width="2.5"/><path d="M30 32v58M12 50l18-8 18 8M30 90l-12 62M30 90l12 62" fill="none" stroke="#1F2A2E" stroke-width="5" stroke-linecap="round"/></symbol>'
 '<symbol id="hand" viewBox="0 0 60 40"><path d="M4 30q10-20 26-22h20q6 0 6 5t-6 5H38l14 2q5 1 4 5t-6 4H30q-14 0-26-1z" fill="#F4EFE6" stroke="#1F2A2E" stroke-width="2"/></symbol>'
)

hero = ('<svg class="hero-ill" viewBox="0 0 360 250" role="img" aria-label="お店の入口のイメージイラスト"><rect width="360" height="250" rx="18" fill="#EEF2F0"/><g filter="url(#rough)">'
        '<path d="M0 214h360" stroke="#1F2A2E" stroke-width="2"/><rect x="60" y="70" width="240" height="144" fill="#FAF9F7" stroke="#1F2A2E" stroke-width="2.5"/>'
        '<path d="M50 70h260l-18-34H68z" fill="#B5432A" opacity=".85" stroke="#1F2A2E" stroke-width="2.5"/><rect x="90" y="110" width="80" height="104" fill="#fff" stroke="#1F2A2E" stroke-width="2.5"/>'
        '<rect x="200" y="106" width="76" height="60" fill="#EEF2F0" stroke="#1F2A2E" stroke-width="2.5"/><circle cx="160" cy="166" r="4" fill="#1F2A2E"/></g></svg>')


C = dict(main="#1F2A2E", main2="#2B3A3F", paper="#FAF9F7", wood="#EEF2F0", acc="#3F7D74", ink="#1F2A2E", gold="#B9CDC9", line="#dfe3e1", on="#FAF9F7", sub="#5e6a6d")
ASK = "お店に確認して記入します"
G = dict(
 place=place, title_genre="美容室", description="埼玉県戸田市新曽の美容室「1010 -tent-」のご案内（営業用サンプル）。住所・電話・地図を掲載しています。",
 fonts_href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700;900&family=BIZ+UDPGothic:wght@400;700&display=swap",
 font_head='"Zen Maru Gothic",sans-serif', font_body='"BIZ UDPGothic",sans-serif', name_weight=900, colors=C, radius="14px", rv_menu=True,
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs=defs, area_line="埼玉県戸田市新曽の美容室", name_small="hair salon", name_big="1010 -tent-",
 catch="「1010 -tent-」のご案内ページ（営業用サンプル）。<br>所在地は埼玉県戸田市新曽（2F）。メニュー・料金は、お店に確認して記入します。", hero=hero, btn2=("#access", "営業時間を見る"), fixed2=("#access", "アクセス"),
 nav=[("#menu", "料金", "bag"), ("#first", "ご来店", "talk"), ("#faq", "ご質問", "first"), ("#access", "アクセス", "pin")],
 share_title="1010 -tent-（戸田市の美容室）", schema="HairSalon",
 sections=[
  scene("お出かけ前に、<br>ご確認ください。", "営業時間と場所を、まとめました。", [("お品書き", "サービスと料金<br>（表示例）", "#menu", ICONS["menu"]), ("ご質問", "気になることを<br>確認できます", "#faq", ICONS["talk"]), ("場所", "営業時間と<br>地図", "#access", ICONS["pin"])], style="tile"),
  price_table("お品書き（表示例）", "メニュー名・料金は、お店に確認して記入します。下の表はイメージです。", [
    ("メニュー（表示例）", [("カット（表示例）", "", ASK), ("メニュー名（表示例）", "", ASK)])],
    note="掲載内容はサンプルです。実際のメニュー・料金は、お店でご確認ください。"),
  flow("first", "ご来店の流れ（表示例）", "ご来店からの流れは、お店に確認して記入します。下はイメージです。", None, "",
       [("ご予約（表示例）", "予約方法は、お店に確認して記入します。"), ("ご来店（表示例）", "お店に確認して記入します。"), ("ご来店（表示例）", "内容は、お店に確認して記入します。")]),
  reserve("ご予約（表示例）", "日にちと時間を選ぶだけのイメージです。実際のご予約方法は、お店のご方針に合わせます。", mode="menu", menus=["メニュー（表示例）"], line_text="営業日や臨時休業をお知らせ（表示例）。"),
  news([("12月01日", "営業日・営業時間のお知らせは、ここに載せます（表示例）。"), ("12月10日", "新しいメニューのご案内も、ここに載せられます（表示例）。")], "定休日はお店に確認して記入します"),
  faq([("営業時間を教えてください", "営業時間は、お店に確認して記入します。"),
       ("定休日はいつですか？", None), ("料金を教えてください", None), ("予約は必要ですか？", None), ("駐車場はありますか？", None), ("支払い方法は？", None)]),
  access(place, "最寄り駅からの徒歩時間は、お店に確認して記入します", "1010+-tent-+%E6%88%B8%E7%94%B0%E5%B8%82%E6%96%B0%E6%9B%BD", title="営業時間・アクセス"),
 ],
 css="""
.fv{background:#FAF9F7;color:#1F2A2E}
.fv .area,.fv .catch{color:#1F2A2E}
.fv h1 .nm{font-size:clamp(40px,12vw,84px);color:#1F2A2E;white-space:nowrap}
.fv .status{background:#fff;border-color:#d8dfe0}.fv .btn.line{color:#1F2A2E;border-color:#1F2A2E}.fv .cap{color:#5d6b72}
.tile a{background:#EEF2F0;border:none}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.menu{background:#EEF2F0}
""",
 js="",
 ticker=["営業時間・定休日は、お店に確認して記入します", "メニュー・料金は、お店に確認して記入します"],
)

# 2026-11-30 確認修正：白いステータス表示の文字色、トップ画像の上の文字を読みやすく
G["css"] += '.fv .status,.fv-photo .status{color:#1d2b3a}.fv-photo::after{background:linear-gradient(180deg,rgba(20,24,30,.5) 0%,rgba(20,24,30,.58) 45%,rgba(20,24,30,.88) 100%)}.fv-photo h1,.fv-photo h1 .nm,.fv-photo .area,.fv-photo .kana{color:#fff}'
G["css"] += '.fv-photo .wrap p:not(.status),.fv-photo .cap,.fv-photo .catch{color:#fff!important}.fv-photo .btn.line{color:#fff!important;border-color:rgba(255,255,255,.85)!important}'
G["mq"] = ["戸田市のお店", "営業時間は確認中", "電話番号は確認中", "メニュー・料金は、お店に確認して記入します（表示例）"]
G["mq_style"] = {"bg": "#7A2E1D", "fg": "#FFF4E6", "sep": "◆", "sepc": "#F0C27A", "font": "serif"}
