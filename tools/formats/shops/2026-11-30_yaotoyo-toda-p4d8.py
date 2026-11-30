"""実店舗デモ：demo-lp/2026-11-30/yaotoyo-toda-p4d8（お手本 genres/hanyou.py から作成）
文章はすべてお店に合わせて書き換えること。お手本の架空店舗の内容を残さない。
トップ画像：Geminiで作った画像を OUT/img/hero-wide.webp（16:9）・hero-tall.webp（縦長）に置くと自動で使う。
ほかの写真：photo("https://images.unsplash.com/…", "説明") を svg の代わりに渡す（出典は place.json の images）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "other-hanyou", "汎用（八百屋）", "その他", 10
RESEARCH = ["全国クリーニング生活衛生同業組合連合会：クリーニングの上手な利用（仕上がり日・事故賠償基準）", "消費者庁：クリーニングのトラブル（受け取り時の確認）", "ホットペッパー・エキテンなど、業種をまたいだ口コミの傾向（料金が分かる・待たない）",
            "これまでの全ジャンルの共通点（料金を先に見せる・はじめての流れ・よくある質問）", "Googleビジネスプロフィール：営業時間・定休日の正確さ"]

import json, pathlib
OUT = "demo-lp/2026-11-30/yaotoyo-toda-p4d8"
TEMPLATE = "hanyou"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="47"/><feDisplacementMap in="SourceGraphic" scale="1"/></filter>'
 '<symbol id="tomato" viewBox="0 0 60 60"><circle cx="30" cy="34" r="22" fill="#D9482B" stroke="#2b3a1f" stroke-width="2"/><path d="M18 18q12 6 24 0M30 12v8" stroke="#3F7A32" stroke-width="4" fill="none" stroke-linecap="round"/></symbol>'
 '<symbol id="daikon" viewBox="0 0 40 100"><path d="M12 30q8-8 16 0l-4 64q-4 6-8 0z" fill="#F7F4E8" stroke="#2b3a1f" stroke-width="2"/><path d="M20 30q-14-10-12-26M20 30q0-18 4-28M20 30q14-10 14-24" stroke="#3F7A32" stroke-width="4" fill="none" stroke-linecap="round"/></symbol>'
 '<symbol id="kabocha" viewBox="0 0 70 56"><ellipse cx="35" cy="32" rx="30" ry="22" fill="#3F7A32" stroke="#2b3a1f" stroke-width="2"/><path d="M35 10v44M20 14q-8 18 0 38M50 14q8 18 0 38" stroke="#2b3a1f" stroke-width="1.5" fill="none"/><path d="M35 10q2-8 8-8" stroke="#6b4a1f" stroke-width="4" fill="none" stroke-linecap="round"/></symbol>'
 '<symbol id="ringo" viewBox="0 0 60 60"><path d="M30 18q-24-10-24 16 0 20 14 22 6 0 10-3 4 3 10 3 14-2 14-22 0-26-24-16z" fill="#E4572E" stroke="#2b3a1f" stroke-width="2"/><path d="M30 18q0-10 6-14" stroke="#6b4a1f" stroke-width="3" fill="none" stroke-linecap="round"/></symbol>'
 '<symbol id="kago" viewBox="0 0 120 50"><path d="M4 8h112l-12 38H16z" fill="#C79A5B" stroke="#2b3a1f" stroke-width="2"/><path d="M14 20h92M18 32h84" stroke="#8a6532" stroke-width="2"/></symbol>'
)

def veg_row(x=0, y=0, w=320):
    return ('<g filter="url(#rough)">'
            f'<use href="#daikon" x="{x+20}" y="{y+10}" width="50" height="125"/><use href="#kabocha" x="{x+78}" y="{y+70}" width="86" height="68"/>'
            f'<use href="#tomato" x="{x+168}" y="{y+72}" width="64" height="64"/><use href="#ringo" x="{x+236}" y="{y+76}" width="62" height="62"/>'
            f'<use href="#kago" x="{x+4}" y="{y+110}" width="{w-8}" height="62"/></g>')

hero = ('<svg class="hero-ill" viewBox="0 0 360 260" role="img" aria-label="かごに入った野菜と果物のイメージイラスト"><rect width="360" height="260" rx="24" fill="#EAF3DC"/>'
        '<path d="M0 214h360" stroke="#2b3a1f" stroke-width="3"/>' + veg_row(20, 40, 320) + '</svg>')

hinmoku = sec("hinmoku", "hinmoku", h2("品ぞろえと価格", "ここは表示例です。実際の品名・価格は、お店に確認して書き換えます。") +
  '<div class="pgroups"><div class="pgroup"><h3>野菜（表示例）</h3><table class="ptable">'
  '<tr><th>品名（表示例）</th><td class="tm">産地・時期</td><td class="pp">お店に確認して記入</td></tr>'
  '<tr><th>品名（表示例）</th><td class="tm">産地・時期</td><td class="pp">お店に確認して記入</td></tr></table></div>'
  '<div class="pgroup"><h3>果物（表示例）</h3><table class="ptable">'
  '<tr><th>品名（表示例）</th><td class="tm">産地・時期</td><td class="pp">お店に確認して記入</td></tr>'
  '<tr><th>品名（表示例）</th><td class="tm">産地・時期</td><td class="pp">お店に確認して記入</td></tr></table></div></div>'
  '<p class="cap">取扱品・価格・産地は、お店から伺った内容で公開前に書き換えます。この表は仮の枠です。</p>')

C = dict(main="#2F5D2A", main2="#3F7A32", paper="#FBFCF5", wood="#EAF3DC", acc="#E4572E", ink="#22301a", gold="#F2C14E", line="#d8e4c4", on="#FBFCF5", sub="#56624a")
G = dict(
 place=place, title_genre="八百屋", description="埼玉県戸田市本町の八百屋「八百豊」。日曜定休。住所・電話・営業時間のご案内です。",
 fonts_href="https://fonts.googleapis.com/css2?family=M+PLUS+Rounded+1c:wght@500;800&family=BIZ+UDPGothic:wght@400;700&display=swap",
 font_head='"M PLUS Rounded 1c",sans-serif', font_body='"BIZ UDPGothic",sans-serif', name_weight=800, colors=C, radius="14px", rv_menu=False,
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 hero_img=dict(wide="img/hero-wide.webp", tall="img/hero-tall.webp", alt="店先に野菜と果物が並ぶ八百屋のイメージ画像"),
 defs=defs, ticker=["日曜日は定休日です", "営業時間は、お出かけ前にお店へご確認ください"],
 area_line="戸田市本町　八百屋　日曜定休", name_small="八百屋", name_big="八百豊",
 catch="野菜と果物の店、<br>八百豊です。<br>お出かけ前に、お電話でも。", hero=hero, btn2=("#hinmoku", "品ぞろえ"), fixed2=("#hinmoku", "品ぞろえ"),
 nav=[("#hinmoku", "品ぞろえ", "bag"), ("#work", "お店のこと", "menu"), ("#faq", "ご質問", "talk"), ("#access", "アクセス", "pin")],
 share_title="八百豊（戸田市本町の八百屋）", schema="GroceryStore",
 sections=[
  scene("こんな時に、<br>ご覧ください。", "お出かけ前の確認にどうぞ。", [("営業日", "日曜日が<br>定休日です", "#access", ICONS["cal"]), ("品ぞろえ", "取扱品は<br>お店に確認", "#hinmoku", ICONS["bag"]), ("お問い合わせ", "お電話は<br>048-441-6220", "#access", ICONS["talk"]), ("場所", "戸田市本町<br>3丁目", "#access", ICONS["house"])], style="tile"),
  hinmoku,
  work("お店のこと、<br>書き入れます。", '<svg viewBox="0 0 340 200" role="img" aria-label="かごに並んだ野菜と果物のイメージイラスト"><rect width="340" height="200" fill="#EAF3DC"/>' + veg_row(10, 10, 320) + '</svg>',
       [("仕入れ", "仕入れ先・産地のこだわりは、お店に確認して記入します。"), ("旬のもの", "季節のおすすめは、お店に確認して記入します。"), ("ご相談", "ご要望への対応は、お店に確認して記入します。")],
       "このページの文章は、お店から伺った内容で書き直します。"),
  greeting("ごあいさつ", ["ごあいさつの文章は、", "お店の方のお言葉で、", "書き直します。"], "店主", "（お名前を記入）", None, vertical=False),
  reserve("お取り置き・ご相談", "お取り置きなどのご相談の流れを、日にち・時間を選ぶだけの形で見せるイメージです。実際の対応は、お店に確認して決めます。", line_text="入荷や臨時休業をお知らせ。"),
  news([("表示例", "お知らせの見本です。臨時休業や入荷の案内を載せられます。"), ("表示例", "営業日の変更は、ここでお知らせします。")], "定休日（日曜）"),
  faq([("定休日はいつですか？", "日曜日です。祝日・年末年始の営業は、お店に確認して記入します。"),
       ("営業時間を教えてください", "Googleマップ上では、確認時点で19:00までの営業表示がありました。曜日ごとの時間は、お店に確認して記入します。"),
       ("取り置きはできますか？", None), ("配達はしていますか？", None), ("駐車場はありますか？", None), ("支払い方法は？", None)]),
  access(place, "最寄り駅からの道のりは、お店に確認して記入します", "%E5%9F%BC%E7%8E%89%E7%9C%8C%E6%88%B8%E7%94%B0%E5%B8%82%E6%9C%AC%E7%94%BA%EF%BC%93%E4%B8%81%E7%9B%AE%EF%BC%91%E2%88%92%EF%BC%92%EF%BC%97", title="営業時間・アクセス"),
 ],
 css="""
.fv{background:#FBFCF5;color:#22301a}
.fv .area,.fv .catch{color:#22301a}
.fv h1 .nm{font-size:clamp(84px,26vw,170px);color:#2F5D2A;white-space:nowrap}
.fv-photo h1 .nm,.fv-photo h1 .nm2{color:#F6EAD0!important}.fv-photo .area,.fv-photo .catch{color:#fff!important}
.fv .status{background:#fff;border-color:#d8e4c4}.fv .btn.line{color:#22301a;border-color:#22301a}.fv .cap{color:#56624a}
.tile a{background:#fff;border:2px solid #EAF3DC}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.menu,.hinmoku{background:#EAF3DC}
.job{border-top-color:#E4572E}.job b{color:#2F5D2A}
""",
 js="",
)

# 2026-11-30 確認修正：白いステータス表示の文字色、トップ画像の上の文字を読みやすく
G["css"] += '.fv .status,.fv-photo .status{color:#1d2b3a}.fv-photo::after{background:linear-gradient(180deg,rgba(20,24,30,.5) 0%,rgba(20,24,30,.58) 45%,rgba(20,24,30,.88) 100%)}.fv-photo h1,.fv-photo h1 .nm,.fv-photo .area,.fv-photo .kana{color:#fff}'
G["css"] += '.fv-photo .wrap p:not(.status),.fv-photo .cap,.fv-photo .catch{color:#fff!important}.fv-photo .btn.line{color:#fff!important;border-color:rgba(255,255,255,.85)!important}'
G["mq"] = ["戸田市本町の八百屋", "旬の野菜・果物（表示例）", "日曜は定休日", "電話 048-441-6220", "お取り置き・ご相談は、お電話でも"]
G["mq_style"] = {"bg": "#2E6B34", "fg": "#FDF6D8", "sep": "●", "sepc": "#F26B3A"}
G["gallery"] = {"title": "野菜と果物のイメージ", "items": [{"src": "img/g1.webp", "cap": "野菜が並ぶ売り場（イメージ）", "w": 800, "h": 600}, {"src": "img/g2.webp", "cap": "野菜と果物の売り場（イメージ）", "w": 800, "h": 600}, {"src": "img/g3.webp", "cap": "葉物野菜（イメージ）", "w": 800, "h": 600}, {"src": "img/g4.webp", "cap": "野菜の棚（イメージ）", "w": 800, "h": 600}]}
