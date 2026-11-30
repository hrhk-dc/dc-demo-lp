"""実店舗デモ：demo-lp/2026-12-01/atom-toda-g7y5（お手本 genres/hanyou.py から作成）
文章はすべてお店に合わせて書き換えること。お手本の架空店舗の内容を残さない。
トップ画像：Geminiで作った画像を OUT/img/hero-wide.webp（16:9）・hero-tall.webp（縦長）に置くと自動で使う。
ほかの写真：photo("https://images.unsplash.com/…", "説明") を svg の代わりに渡す（出典は place.json の images）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "other-hanyou", "汎用（中古車販売）", "その他", 10
RESEARCH = ["Googleマップ上の店舗情報（住所・電話・評価・定休日）", "中古車購入の一般的な流れ（見積もり内容・保証・車検の確認）"]

import json, pathlib
OUT = "demo-lp/2026-12-01/atom-toda-g7y5"
TEMPLATE = "hanyou"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="47"/><feDisplacementMap in="SourceGraphic" scale="1"/></filter>'
 '<symbol id="car" viewBox="0 0 160 70"><path d="M8 48v-8q0-6 8-8l22-4 18-16h48l22 16 20 6q6 2 6 8v6z" fill="#3B6EA5" stroke="#1d2b3a" stroke-width="2.5" stroke-linejoin="round"/>'
 '<path d="M56 22h22v14H44zM84 22h20l16 14H84z" fill="#DCEBF7" stroke="#1d2b3a" stroke-width="2"/>'
 '<circle cx="42" cy="52" r="12" fill="#2a2f36" stroke="#1d2b3a" stroke-width="2"/><circle cx="42" cy="52" r="5" fill="#cfd6dd"/>'
 '<circle cx="120" cy="52" r="12" fill="#2a2f36" stroke="#1d2b3a" stroke-width="2"/><circle cx="120" cy="52" r="5" fill="#cfd6dd"/></symbol>'
 '<symbol id="car2" viewBox="0 0 160 70"><path d="M8 48v-8q0-6 8-8l22-4 18-16h48l22 16 20 6q6 2 6 8v6z" fill="#E8A33D" stroke="#1d2b3a" stroke-width="2.5" stroke-linejoin="round"/>'
 '<path d="M56 22h22v14H44zM84 22h20l16 14H84z" fill="#DCEBF7" stroke="#1d2b3a" stroke-width="2"/>'
 '<circle cx="42" cy="52" r="12" fill="#2a2f36" stroke="#1d2b3a" stroke-width="2"/><circle cx="42" cy="52" r="5" fill="#cfd6dd"/>'
 '<circle cx="120" cy="52" r="12" fill="#2a2f36" stroke="#1d2b3a" stroke-width="2"/><circle cx="120" cy="52" r="5" fill="#cfd6dd"/></symbol>'
)

def cars(x=0, y=0, w=320):
    return ('<g filter="url(#rough)">'
            f'<use href="#car" x="{x+6}" y="{y+20}" width="170" height="74"/><use href="#car2" x="{x+150}" y="{y+60}" width="150" height="66"/>'
            f'<path d="M{x} {y+134}h{w}" stroke="#1d2b3a" stroke-width="3"/></g>')

hero = ('<svg class="hero-ill" viewBox="0 0 360 260" role="img" aria-label="中古車のイメージイラスト"><rect width="360" height="260" rx="24" fill="#E3EEF8"/>'
        + cars(20, 50, 320) + '</svg>')

sharyou = sec("sharyou", "sharyou", h2("取扱車両と価格", "ここは表示例です。実際の車種・価格は、お店に確認して書き換えます。") +
  '<div class="pgroups"><div class="pgroup"><h3>在庫車両（表示例）</h3><table class="ptable">'
  '<tr><th>車種（表示例）</th><td class="tm">年式・走行距離</td><td class="pp">お店に確認して記入</td></tr>'
  '<tr><th>車種（表示例）</th><td class="tm">年式・走行距離</td><td class="pp">お店に確認して記入</td></tr></table></div>'
  '<div class="pgroup"><h3>諸費用・保証（表示例）</h3><table class="ptable">'
  '<tr><th>項目（表示例）</th><td class="tm">内容</td><td class="pp">お店に確認して記入</td></tr>'
  '<tr><th>項目（表示例）</th><td class="tm">内容</td><td class="pp">お店に確認して記入</td></tr></table></div></div>'
  '<p class="cap">取扱車種・価格・保証は、お店から伺った内容で公開前に書き換えます。この表は仮の枠です。</p>')

C = dict(main="#1F4E79", main2="#3B6EA5", paper="#F8FBFE", wood="#E3EEF8", acc="#E8A33D", ink="#1d2b3a", gold="#F2C14E", line="#cfdceb", on="#F8FBFE", sub="#4d5b6a")
G = dict(
 place=place, title_genre="中古車販売", description="埼玉県戸田市上戸田の中古車販売「株式会社 アトム」。日曜定休。住所・電話・営業時間のご案内です。",
 fonts_href="https://fonts.googleapis.com/css2?family=M+PLUS+Rounded+1c:wght@500;800&family=BIZ+UDPGothic:wght@400;700&display=swap",
 font_head='"M PLUS Rounded 1c",sans-serif', font_body='"BIZ UDPGothic",sans-serif', name_weight=800, colors=C, radius="14px", rv_menu=False,
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 hero_img=dict(wide="img/hero-wide.webp", tall="img/hero-tall.webp", alt="店先に中古車が並ぶ中古車販売店のイメージ画像"),
 defs=defs, ticker=["日曜日は定休日です", "営業時間は、お出かけ前にお店へご確認ください"],
 area_line="戸田市上戸田　中古車販売　日曜定休", name_small="中古車販売", name_big="アトム",
 catch="中古車のご相談は、<br>株式会社 アトムへ。<br>まずはお電話でも。", hero=hero, btn2=("#sharyou", "取扱車両"), fixed2=("#sharyou", "取扱車両"),
 nav=[("#sharyou", "取扱車両", "bag"), ("#work", "お店のこと", "menu"), ("#faq", "ご質問", "talk"), ("#access", "アクセス", "pin")],
 share_title="株式会社 アトム（戸田市上戸田の中古車販売）", schema="AutoDealer",
 sections=[
  scene("こんな時に、<br>ご覧ください。", "お出かけ前の確認にどうぞ。", [("営業日", "日曜日が<br>定休日です", "#access", ICONS["cal"]), ("取扱車両", "車種・価格は<br>お店に確認", "#sharyou", ICONS["bag"]), ("お問い合わせ", "お電話は<br>048-242-3955", "#access", ICONS["talk"]), ("場所", "戸田市上戸田<br>2丁目", "#access", ICONS["house"])], style="tile"),
  sharyou,
  work("お店のこと、<br>書き入れます。", '<svg viewBox="0 0 340 200" role="img" aria-label="中古車のイメージイラスト"><rect width="340" height="200" fill="#E3EEF8"/>' + cars(10, 14, 320) + '</svg>',
       [("車両の仕入れ", "仕入れ方法・車両の選び方は、お店に確認して記入します。"), ("保証・整備", "保証内容や整備については、お店に確認して記入します。"), ("ご相談", "ご要望への対応は、お店に確認して記入します。")],
       "このページの文章は、お店から伺った内容で書き直します。"),
  greeting("ごあいさつ", ["ごあいさつの文章は、", "お店の方のお言葉で、", "書き直します。"], "代表", "（お名前を記入）", None, vertical=False),
  reserve("ご来店・ご相談", "ご来店のご相談の流れを、日にち・時間を選ぶだけの形で見せるイメージです。実際の対応は、お店に確認して決めます。", line_text="新着車両や臨時休業をお知らせ。"),
  news([("表示例", "お知らせの見本です。新着車両や臨時休業の案内を載せられます。"), ("表示例", "営業日の変更は、ここでお知らせします。")], "定休日（日曜）"),
  faq([("定休日はいつですか？", "日曜日です。祝日・年末年始の営業は、お店に確認して記入します。"),
       ("営業時間を教えてください", "Googleマップ上では、確認時点で17:00までの営業表示がありました。曜日ごとの時間は、お店に確認して記入します。"),
       ("下取り・買取はできますか？", None), ("ローンは使えますか？", None), ("保証はありますか？", None), ("駐車場はありますか？", None)]),
  access(place, "最寄り駅からの道のりは、お店に確認して記入します", "%E5%9F%BC%E7%8E%89%E7%9C%8C%E6%88%B8%E7%94%B0%E5%B8%82%E4%B8%8A%E6%88%B8%E7%94%B02%E4%B8%81%E7%9B%AE14-13", title="営業時間・アクセス"),
 ],
 css="""
.fv{background:#F8FBFE;color:#1d2b3a}
.fv .area,.fv .catch{color:#1d2b3a}
.fv h1 .nm{font-size:clamp(84px,26vw,170px);color:#1F4E79;white-space:nowrap}
.fv-photo h1 .nm,.fv-photo h1 .nm2{color:#F6EAD0!important}.fv-photo .area,.fv-photo .catch{color:#fff!important}
.fv .status{background:#fff;border-color:#cfdceb}.fv .btn.line{color:#1d2b3a;border-color:#1d2b3a}.fv .cap{color:#4d5b6a}
.tile a{background:#fff;border:2px solid #E3EEF8}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.menu,.sharyou{background:#E3EEF8}
.job{border-top-color:#E8A33D}.job b{color:#1F4E79}
""",
 js="",
)

# 2026-11-30 確認修正：白いステータス表示の文字色、トップ画像の上の文字を読みやすく
G["css"] += '.fv .status,.fv-photo .status{color:#1d2b3a}.fv-photo::after{background:linear-gradient(180deg,rgba(20,24,30,.5) 0%,rgba(20,24,30,.58) 45%,rgba(20,24,30,.88) 100%)}.fv-photo h1,.fv-photo h1 .nm,.fv-photo .area,.fv-photo .kana{color:#fff}'
G["css"] += '.fv-photo .wrap p:not(.status),.fv-photo .cap,.fv-photo .catch{color:#fff!important}.fv-photo .btn.line{color:#fff!important;border-color:rgba(255,255,255,.85)!important}'
G["mq"] = ["戸田市上戸田の中古車販売", "展示車両（表示例）", "日曜は定休日", "電話 048-242-3955", "ご相談は、お電話でも"]
G["mq_style"] = {"bg": "#14416E", "fg": "#FFFFFF", "sep": "▶", "sepc": "#7FC4FF"}
G["gallery"] = {"title": "展示車両のイメージ", "items": [{"src": "img/g1.webp", "cap": "並ぶ中古車（イメージ）", "w": 800, "h": 600}, {"src": "img/g2.webp", "cap": "広い展示場の車（イメージ）", "w": 800, "h": 600}, {"src": "img/g3.webp", "cap": "ショールームの車（イメージ）", "w": 800, "h": 600}, {"src": "img/g4.webp", "cap": "展示車両（イメージ）", "w": 800, "h": 600}]}
