"""実店舗デモ：demo-lp/2026-12-01/pottery-fancy-glaze-toda-k6w2（お手本 genres/hanyou.py から作成）
文章はすべてお店に合わせて書き換えること。お手本の架空店舗の内容を残さない。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "other-hanyou", "汎用（ポタリーペインティング）", "その他", 10
RESEARCH = []

import json, pathlib
OUT = "demo-lp/2026-12-01/pottery-fancy-glaze-toda-k6w2"
TEMPLATE = "hanyou"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

defs = ('<symbol id="cup" viewBox="0 0 120 100"><path d="M18 22h74v30q0 28-37 28T18 52z" fill="#F4D9C6" stroke="#4a2e22" stroke-width="3" stroke-linejoin="round"/><path d="M92 32h12q12 0 12 14t-12 14H90" fill="none" stroke="#4a2e22" stroke-width="3"/><path d="M30 38q12 8 24 0t24 0" fill="none" stroke="#C9663D" stroke-width="3"/></symbol>'
 '<symbol id="dish" viewBox="0 0 140 60"><ellipse cx="70" cy="32" rx="64" ry="22" fill="#E8F0F5" stroke="#4a2e22" stroke-width="3"/><ellipse cx="70" cy="30" rx="44" ry="13" fill="#F6E3C8" stroke="#C9663D" stroke-width="2.5"/></symbol>')
hero = ('<svg class="hero-ill" viewBox="0 0 360 260" role="img" aria-label="器と筆のイメージイラスト"><rect width="360" height="260" rx="24" fill="#F0E2D3"/>'
        '<use href="#cup" x="40" y="60" width="130" height="108"/><use href="#dish" x="170" y="110" width="150" height="64"/></svg>')

menu = sec("menu", "menu", h2("体験・料金", "ここは表示例です。実際のコース・料金は、お店に確認して書き換えます.".replace(".", "。")) +
  '<div class="pgroups"><div class="pgroup"><h3>絵付け体験（表示例）</h3><table class="ptable">'
  '<tr><th>器の種類（表示例）</th><td class="tm">所要時間</td><td class="pp">お店に確認して記入します</td></tr>'
  '<tr><th>器の種類（表示例）</th><td class="tm">所要時間</td><td class="pp">お店に確認して記入します</td></tr></table></div></div>'
  '<p class="cap">コース・料金は、お店から伺った内容で公開前に書き換えます。この表は仮の枠です。</p>')

C = dict(main="#7A3E2E", main2="#8E5240", paper="#FBF5EE", wood="#F0E2D3", acc="#C9663D", ink="#33241E", gold="#E0A458", line="#e6d4c3", on="#FBF5EE", sub="#6E5B50")
G = dict(
 place=place, title_genre="ポタリーペインティング", description="埼玉県戸田市下前のポタリーペインティング教室「ファンシーグレイズ」のご案内（営業用サンプル）。住所・電話・地図を掲載しています。",
 fonts_href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700;900&family=BIZ+UDPGothic:wght@400;700&display=swap",
 font_head='"Zen Maru Gothic",sans-serif', font_body='"BIZ UDPGothic",sans-serif', name_weight=900, colors=C, radius="16px", rv_menu=False,
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 hero_img=dict(wide="img/hero-wide.webp", tall="img/hero-tall.webp", alt="器に絵付けをする手元のイメージ写真"),
 defs=defs, area_line="戸田市下前　ポタリーペインティング", name_small="ポタリーペインティング倶楽部", name_big="ファンシーグレイズ",
 catch="戸田市下前の、<br>ポタリーペインティング教室です。<br>お出かけ前に、ご確認を。", hero=hero, btn2=("#menu", "体験・料金"), fixed2=("#menu", "料金"),
 nav=[("#menu", "体験・料金", "bag"), ("#work", "お店のこと", "menu"), ("#faq", "ご質問", "talk"), ("#access", "アクセス", "pin")],
 share_title="ポタリーペインティング倶楽部 ファンシーグレイズ（戸田市下前）", schema="LocalBusiness",
 sections=[
  scene("こんな時に、<br>ご覧ください。", "お出かけ前の確認にどうぞ。", [("体験・料金", "コースと料金は<br>お店に確認", "#menu", ICONS["bag"]), ("お問い合わせ", "お電話は<br>下の案内から", "#access", ICONS["talk"]), ("ご質問", "気になることを<br>確認できます", "#faq", ICONS["cal"]), ("場所", "戸田市下前<br>1丁目", "#access", ICONS["pin"])], style="tile"),
  menu,
  work("お店のこと、<br>書き入れます。", '<svg viewBox="0 0 340 200" role="img" aria-label="器と筆のイメージイラスト"><rect width="340" height="200" fill="#F0E2D3"/><use href="#cup" x="40" y="40" width="120" height="100"/><use href="#dish" x="170" y="90" width="140" height="60"/></svg>',
       [("教室のこと", "教室の内容や雰囲気は、お店に確認して記入します。"), ("体験の流れ", "はじめての方の流れは、お店に確認して記入します。"), ("ご相談", "グループやお子さまのご利用などは、お店に確認して記入します。")],
       "このページの文章は、お店から伺った内容で書き直します。"),
  reserve("お申し込み・ご相談", "日にち・時間を選ぶだけの形で見せるイメージです。実際のお申し込み方法は、お店に確認して決めます。", line_text="休業日や新しい体験メニューをお知らせ。"),
  news([("表示例", "お知らせの見本です。"), ("表示例", "お休みの変更は、ここでお知らせします。")], "定休日はお店に確認して記入します"),
  faq([("営業時間を教えてください", "営業時間は、お店に確認して記入します。"), ("定休日はいつですか？", None), ("予約は必要ですか？", None), ("所要時間はどのくらいですか？", None), ("駐車場はありますか？", None), ("支払い方法は？", None)]),
  access(place, "最寄り駅からの道のりは、お店に確認して記入します", "%E5%9F%BC%E7%8E%89%E7%9C%8C%E6%88%B8%E7%94%B0%E5%B8%82%E4%B8%8B%E5%89%8D1%E4%B8%81%E7%9B%AE6-22", title="営業時間・アクセス"),
 ],
 css="""
.fv{background:#FBF5EE;color:#33241E}
.fv .area,.fv .catch{color:#33241E}
.fv h1 .nm{font-size:clamp(44px,12vw,96px);color:#7A3E2E;white-space:nowrap}
.fv .status{background:#fff;border-color:#e6d4c3}.fv .btn.line{color:#33241E;border-color:#33241E}.fv .cap{color:#6E5B50}
.tile a{background:#fff;border:2px solid #F0E2D3}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.menu{background:#F0E2D3}
.job{border-top-color:#C9663D}.job b{color:#7A3E2E}
""",
 js="",
)

G["css"] += '.fv .status,.fv-photo .status{color:#1d2b3a}.fv-photo::after{background:linear-gradient(180deg,rgba(20,24,30,.5) 0%,rgba(20,24,30,.58) 45%,rgba(20,24,30,.88) 100%)}.fv-photo h1,.fv-photo h1 .nm,.fv-photo .area,.fv-photo .kana{color:#fff}'
G["css"] += '.fv-photo .wrap p:not(.status),.fv-photo .cap,.fv-photo .catch{color:#fff!important}.fv-photo .btn.line{color:#fff!important;border-color:rgba(255,255,255,.85)!important}'
G["css"] += ".fv h1 small{font-size:min(20px,4.4vw)!important;letter-spacing:.06em!important;white-space:nowrap}"
G["mq"] = ["戸田市下前のポタリーペインティング教室", "器に絵付けを楽しむ（表示例）", "電話 048-433-0256", "コース・料金は、お店に確認して記入します（表示例）", "Googleマップで場所を確認できます"]
G["mq_style"] = {"bg": "#C9663D", "fg": "#FFF8EE", "sep": "✿", "sepc": "#FFE0A8", "font": "serif", "border": "border-bottom:3px dotted #7A3E2E"}
G["gallery"] = {"title": "絵付けのイメージ", "items": [{"src": "img/g1.webp", "cap": "筆で絵付けをする様子（イメージ）", "w": 800, "h": 600}, {"src": "img/g2.webp", "cap": "お皿に絵付け（イメージ）", "w": 800, "h": 600}, {"src": "img/g3.webp", "cap": "色とりどりの器（イメージ）", "w": 800, "h": 600}, {"src": "img/g4.webp", "cap": "工房の雰囲気（イメージ）", "w": 800, "h": 600}]}
