"""実店舗デモ：demo-lp/2026-12-01/minicar-century-warabi-d3k9（お手本 genres/hanyou.py から作成）
文章はすべてお店に合わせて書き換えること。お手本の架空店舗の内容を残さない。
トップ画像：Geminiで作った画像を OUT/img/hero-wide.webp（16:9）・hero-tall.webp（縦長）に置くと自動で使う。
ほかの写真：photo("https://images.unsplash.com/…", "説明") を svg の代わりに渡す（出典は place.json の images）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "other-hanyou", "汎用（ホビーショップ）", "その他", 10
RESEARCH = ["全国クリーニング生活衛生同業組合連合会：クリーニングの上手な利用（仕上がり日・事故賠償基準）", "消費者庁：クリーニングのトラブル（受け取り時の確認）", "ホットペッパー・エキテンなど、業種をまたいだ口コミの傾向（料金が分かる・待たない）",
            "これまでの全ジャンルの共通点（料金を先に見せる・はじめての流れ・よくある質問）", "Googleビジネスプロフィール：営業時間・定休日の正確さ"]

import json, pathlib
OUT = "demo-lp/2026-12-01/minicar-century-warabi-d3k9"
TEMPLATE = "hanyou"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

defs = ('<symbol id="car" viewBox="0 0 120 56"><path d="M6 40q0-10 10-12l16-14q4-3 10-3h30q8 0 14 5l14 11q10 1 14 6v7H6z" fill="#D7263D" stroke="#1d2a3a" stroke-width="2.5" stroke-linejoin="round"/><path d="M38 17h26l-3 12H30zM68 17q8 1 14 12H66z" fill="#BFE3F5" stroke="#1d2a3a" stroke-width="2"/><circle cx="32" cy="44" r="10" fill="#1d2a3a"/><circle cx="32" cy="44" r="4" fill="#ddd"/><circle cx="92" cy="44" r="10" fill="#1d2a3a"/><circle cx="92" cy="44" r="4" fill="#ddd"/></symbol>'
 '<symbol id="car2" viewBox="0 0 120 56"><path d="M6 40q0-8 12-10l12-12q4-4 12-4h28q8 0 12 4l14 12q14 1 18 8v6H6z" fill="#F2C14E" stroke="#1d2a3a" stroke-width="2.5" stroke-linejoin="round"/><path d="M42 19h22l4 11H34zM70 19q8 2 12 11H72z" fill="#BFE3F5" stroke="#1d2a3a" stroke-width="2"/><circle cx="32" cy="44" r="10" fill="#1d2a3a"/><circle cx="32" cy="44" r="4" fill="#ddd"/><circle cx="92" cy="44" r="10" fill="#1d2a3a"/><circle cx="92" cy="44" r="4" fill="#ddd"/></symbol>'
 '<symbol id="shelf" viewBox="0 0 320 20"><rect x="0" y="4" width="320" height="12" rx="3" fill="#8a6a45" stroke="#1d2a3a" stroke-width="2"/></symbol>')

def cars(x=0, y=0):
    return ('<g>'
            f'<use href="#car" x="{x+20}" y="{y}" width="130" height="61"/><use href="#car2" x="{x+170}" y="{y}" width="130" height="61"/>'
            f'<use href="#shelf" x="{x+10}" y="{y+56}" width="300" height="20"/>'
            f'<use href="#car2" x="{x+40}" y="{y+90}" width="110" height="52"/><use href="#car" x="{x+180}" y="{y+90}" width="110" height="52"/>'
            f'<use href="#shelf" x="{x+10}" y="{y+138}" width="300" height="20"/></g>')

hero = ('<svg class="hero-ill" viewBox="0 0 360 260" role="img" aria-label="棚に並ぶミニカーのイメージイラスト"><rect width="360" height="260" rx="24" fill="#E3EEF8"/>'
        + cars(20, 36) + '</svg>')

hinmoku = sec("hinmoku", "hinmoku", h2("取扱品と価格", "ここは表示例です。実際の取扱品・価格は、お店に確認して書き換えます。") +
  '<div class="pgroups"><div class="pgroup"><h3>ミニカー（表示例）</h3><table class="ptable">'
  '<tr><th>メーカー・シリーズ（表示例）</th><td class="tm">スケール</td><td class="pp">お店に確認して記入</td></tr>'
  '<tr><th>メーカー・シリーズ（表示例）</th><td class="tm">スケール</td><td class="pp">お店に確認して記入</td></tr></table></div>'
  '<div class="pgroup"><h3>その他ホビー用品（表示例）</h3><table class="ptable">'
  '<tr><th>品名（表示例）</th><td class="tm">種類</td><td class="pp">お店に確認して記入</td></tr>'
  '<tr><th>品名（表示例）</th><td class="tm">種類</td><td class="pp">お店に確認して記入</td></tr></table></div></div>'
  '<p class="cap">取扱品・価格は、お店から伺った内容で公開前に書き換えます。この表は仮の枠です。</p>')

C = dict(main="#1F3F66", main2="#2F5F96", paper="#F7FAFD", wood="#E3EEF8", acc="#D7263D", ink="#1d2a3a", gold="#F2C14E", line="#cddbea", on="#F7FAFD", sub="#52606f")
G = dict(
 place=place, title_genre="ホビーショップ", description="埼玉県蕨市北町のホビーショップ「ミニカーショップセンチュリー」。日曜定休。住所・電話・営業時間のご案内です。",
 fonts_href="https://fonts.googleapis.com/css2?family=M+PLUS+Rounded+1c:wght@500;800&family=BIZ+UDPGothic:wght@400;700&display=swap",
 font_head='"M PLUS Rounded 1c",sans-serif', font_body='"BIZ UDPGothic",sans-serif', name_weight=800, colors=C, radius="14px", rv_menu=False,
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 hero_img=dict(wide="img/hero-wide.webp", tall="img/hero-tall.webp", alt="棚に並ぶミニカーのイメージイラスト"),
 defs=defs, ticker=["日曜日は定休日です", "営業時間は、お出かけ前にお店へご確認ください"],
 area_line="蕨市北町　ホビーショップ　日曜定休", name_small="ミニカーショップ", name_big="センチュリー",
 catch="ミニカーの店、<br>センチュリーです。<br>お出かけ前に、ご確認を。", hero=hero, btn2=("#hinmoku", "取扱品"), fixed2=("#hinmoku", "取扱品"),
 nav=[("#hinmoku", "取扱品", "bag"), ("#work", "お店のこと", "menu"), ("#faq", "ご質問", "talk"), ("#access", "アクセス", "pin")],
 share_title="ミニカーショップセンチュリー（蕨市北町のホビーショップ）", schema="HobbyShop",
 sections=[
  scene("こんな時に、<br>ご覧ください。", "お出かけ前の確認にどうぞ。", [("営業日", "日曜日が<br>定休日です", "#access", ICONS["cal"]), ("取扱品", "品ぞろえは<br>お店に確認", "#hinmoku", ICONS["bag"]), ("お問い合わせ", "お電話は<br>下の案内から", "#access", ICONS["talk"]), ("場所", "蕨市北町<br>1丁目", "#access", ICONS["house"])], style="tile"),
  hinmoku,
  work("お店のこと、<br>書き入れます。", '<svg viewBox="0 0 340 200" role="img" aria-label="棚に並ぶミニカーのイメージイラスト"><rect width="340" height="200" fill="#E3EEF8"/>' + cars(10, 14) + '</svg>',
       [("品ぞろえ", "取り扱うメーカー・シリーズは、お店に確認して記入します。"), ("入荷情報", "新入荷のご案内方法は、お店に確認して記入します。"), ("ご相談", "探している品などのご相談への対応は、お店に確認して記入します。")],
       "このページの文章は、お店から伺った内容で書き直します。"),
  greeting("ごあいさつ", ["ごあいさつの文章は、", "お店の方のお言葉で、", "書き直します。"], "店主", "（お名前を記入）", None, vertical=False),
  reserve("お取り置き・ご相談", "お取り置きなどのご相談の流れを、日にち・時間を選ぶだけの形で見せるイメージです。実際の対応は、お店に確認して決めます。", line_text="入荷や臨時休業をお知らせ。"),
  news([("表示例", "お知らせの見本です。臨時休業や新入荷の案内を載せられます。"), ("表示例", "営業日の変更は、ここでお知らせします。")], "定休日（日曜）"),
  faq([("定休日はいつですか？", "日曜日です。祝日・年末年始の営業は、お店に確認して記入します。"),
       ("営業時間を教えてください", "Googleマップ上では、確認時点で19:00までの営業表示がありました。曜日ごとの時間は、お店に確認して記入します。"),
       ("取り置きはできますか？", None), ("通信販売はしていますか？", None), ("駐車場はありますか？", None), ("支払い方法は？", None)]),
  access(place, "最寄り駅からの道のりは、お店に確認して記入します", "%E5%9F%BC%E7%8E%89%E7%9C%8C%E8%95%A8%E5%B8%82%E5%8C%97%E7%94%BA1%E4%B8%81%E7%9B%AE22-13", title="営業時間・アクセス"),
 ],
 css="""
.fv{background:#F7FAFD;color:#1d2a3a}
.fv .area,.fv .catch{color:#1d2a3a}
.fv h1 .nm{font-size:clamp(60px,18vw,120px);color:#1F3F66;white-space:nowrap}
.fv-photo h1 .nm,.fv-photo h1 .nm2{color:#F6EAD0!important}.fv-photo .area,.fv-photo .catch{color:#fff!important}
.fv .status{background:#fff;border-color:#cddbea}.fv .btn.line{color:#1d2a3a;border-color:#1d2a3a}.fv .cap{color:#52606f}
.tile a{background:#fff;border:2px solid #E3EEF8}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.menu,.hinmoku{background:#E3EEF8}
.job{border-top-color:#D7263D}.job b{color:#1F3F66}
""",
 js="",
)

# 2026-11-30 確認修正：白いステータス表示の文字色、トップ画像の上の文字を読みやすく
G["css"] += '.fv .status,.fv-photo .status{color:#1d2b3a}.fv-photo::after{background:linear-gradient(180deg,rgba(20,24,30,.5) 0%,rgba(20,24,30,.58) 45%,rgba(20,24,30,.88) 100%)}.fv-photo h1,.fv-photo h1 .nm,.fv-photo .area,.fv-photo .kana{color:#fff}'
G["css"] += '.fv-photo .wrap p:not(.status),.fv-photo .cap,.fv-photo .catch{color:#fff!important}.fv-photo .btn.line{color:#fff!important;border-color:rgba(255,255,255,.85)!important}'
G["mq"] = ["蕨市北町のミニカー専門店", "ミニカー・ホビー用品（表示例）", "日曜は定休日", "入荷情報は、お店に確認して記入します", "Googleマップで場所を確認できます"]
G["mq_style"] = {"bg": "#D92B2B", "fg": "#FFFFFF", "sep": "▶", "sepc": "#FFE066", "font": "bold", "check": True}
G["gallery"] = {"title": "ミニカーのイメージ", "items": [{"src": "img/g1.webp", "cap": "ケースに入ったミニカー（イメージ）", "w": 800, "h": 600}, {"src": "img/g2.webp", "cap": "ずらりと並ぶミニカーの棚（イメージ）", "w": 800, "h": 600}, {"src": "img/g3.webp", "cap": "駐車場風に並べたミニカー（イメージ）", "w": 800, "h": 600}]}
