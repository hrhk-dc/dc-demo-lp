"""実店舗デモ：demo-lp/2026-12-03/tailor-maruyama-p7xl（お手本 genres/hanyou.py から作成）
テーラーマルヤマ（埼玉県戸田市上戸田・洋服仕立て直し業）。分からない情報（営業時間・定休日・料金）は載せない。
トップ画像：Geminiで作った画像を OUT/img/hero-wide.webp・hero-tall.webp に置くと自動で使う。
ほかの写真：Pexels（商用利用可）。出典は place.json の images。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "other-hanyou", "汎用（例：クリーニング）", "その他", 10
RESEARCH = []

import json, pathlib
OUT = "demo-lp/2026-12-03/tailor-maruyama-p7xl"
TEMPLATE = "hanyou"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="47"/><feDisplacementMap in="SourceGraphic" scale="1"/></filter>')

hero = ('<svg class="hero-ill" viewBox="0 0 360 260" role="img" aria-label="ハンガーと糸巻きのイメージイラスト"><rect width="360" height="260" rx="24" fill="#E6EBF3"/><g filter="url(#rough)">'
        '<path d="M180 60q0-26 20-26t20 20-40 22L60 150h240L180 76" fill="none" stroke="#1F2F4A" stroke-width="5" stroke-linejoin="round"/>'
        '<rect x="90" y="180" width="40" height="50" rx="6" fill="#B5832A" stroke="#1F2F4A" stroke-width="3"/><rect x="170" y="180" width="40" height="50" rx="6" fill="#fff" stroke="#1F2F4A" stroke-width="3"/><rect x="250" y="180" width="40" height="50" rx="6" fill="#7B8BA8" stroke="#1F2F4A" stroke-width="3"/></g></svg>')

SO = [("丈つめ・裾上げ", "ズボンやスカートの丈"), ("サイズ直し", "ウエスト・身幅など"), ("袖丈・肩まわり", "ジャケットやシャツ"), ("ファスナー・ボタン", "交換や付け直し"), ("ほつれ・穴の補修", "小さな傷みの手当て"), ("制服・学生服", "ご購入や直しのご相談")]
soudan = sec("soudan", "soudan", h2("ご相談の例を、<br>のせました。", "できる内容・料金は、お店で確認してお伝えします。") +
  '<ul class="so">' + "".join(f'<li><b>{n}</b><span>{d}</span></li>' for n, d in SO) + '</ul>'
  '<p class="note">ご相談の例は表示例です。実際に対応できる内容は、お店に確認して記入します。</p>')

C = dict(main="#1F2F4A", main2="#2B3F61", paper="#FAF9F6", wood="#E6EBF3", acc="#B5832A", ink="#1B2433", gold="#C9A45C", line="#d9dee8", on="#FAF9F6", sub="#5a6475")
ASK = "お店に確認して記入します"
G = dict(
 place=place, title_genre="洋服のお直し・仕立て", description="埼玉県戸田市上戸田の洋服のお直し・仕立てのお店「テーラーマルヤマ」のご案内（営業用サンプル）。電話・地図・ご来店の流れを掲載しています。",
 fonts_href="https://fonts.googleapis.com/css2?family=Shippori+Mincho:wght@500;700;800&family=BIZ+UDPGothic:wght@400;700&display=swap",
 font_head='"Shippori Mincho",serif', font_body='"BIZ UDPGothic",sans-serif', name_weight=800, colors=C, radius="12px", rv_menu=False,
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs=defs, area_line="埼玉県戸田市上戸田", name_small="洋服のお直し・仕立て", name_big="テーラーマルヤマ",
 catch="大切な一着を、<br>ていねいに直します。", hero=hero, btn2=("#soudan", "ご相談の例を見る"), fixed2=("#soudan", "ご相談"),
 nav=[("#soudan", "ご相談", "bag"), ("#menu", "お品書き", "menu"), ("#k-anshin", "ご案内", "first"), ("#access", "アクセス", "pin")],
 share_title="テーラーマルヤマ（戸田市上戸田）", schema="LocalBusiness",
 sections=[
  scene("こんな時に、<br>ご相談ください。", "", [("お直し", "丈やサイズを<br>合わせたい", "#soudan", ICONS["bag"]), ("制服", "制服のご購入<br>ご相談", "#faq", ICONS["talk"]), ("ほつれ", "小さな傷みを<br>直したい", "#soudan", ICONS["house"]), ("場所", "電話・地図は<br>こちら", "#access", ICONS["pin"])], style="tile"),
  soudan,
  price_table("お品書き（表示例）", "メニュー名・料金は、お店に確認して記入します。下の表はイメージです。", [
    ("お直し（表示例）", [("丈つめ・裾上げ（表示例）", "", ASK), ("サイズ直し（表示例）", "", ASK), ("ファスナー交換（表示例）", "", ASK)])],
    note="掲載内容はサンプルです。実際のメニュー・料金は、お店でご確認ください。"),
  greeting("ごあいさつ", ["大切な洋服のお直しを、", "お預かりしています。", "どう直せるか、まずは", "お気軽にご相談ください。"], "お店より", "テーラーマルヤマ", None, vertical=False),
  review(place, ["手仕事の着け心地", "制服の購入に便利", "仕事帰りに寄れる"]),
  reserve("ご来店・ご相談の予約", "日にちと時間を選ぶだけのイメージです。実際のご予約方法は、お店のご方針に合わせます。", mode="menu", menus=["お直しのご相談", "制服のご相談", "仕立てのご相談"], line_text="営業日や臨時休業をお知らせ（表示例）。"),
  faq([("営業時間を教えてください", "営業時間は、お店に確認して記入します。"), ("定休日はいつですか？", None), ("料金を教えてください", None),
       ("制服の取り扱いはありますか？", "制服をご購入されたという声があります。取り扱いの内容は、お店に確認して記入します。"), ("予約は必要ですか？", None), ("駐車場はありますか？", None)]),
  access(place, "最寄り駅からの徒歩時間は、お店に確認して記入します", "%E3%83%86%E3%83%BC%E3%83%A9%E3%83%BC%E3%83%9E%E3%83%AB%E3%83%A4%E3%83%9E%20%E6%88%B8%E7%94%B0%E5%B8%82%E4%B8%8A%E6%88%B8%E7%94%B0", title="営業時間・アクセス"),
 ],
 css="""
.fv{background:#FAF9F6;color:#1B2433}
.fv .area,.fv .catch{color:#1B2433}
.fv h1 .nm{font-size:clamp(38px,11.5vw,100px);color:#1F2F4A;white-space:nowrap}
.fv .status{background:#fff;border-color:#d9dee8}.fv .btn.line{color:#1B2433;border-color:#1B2433}.fv .cap{color:#5a6475}
.tile a{background:#fff;border:2px solid #E6EBF3}
.soudan{background:#fff}
.so{list-style:none;padding:0;margin:18px 0 0;display:grid;grid-template-columns:1fr 1fr;gap:10px}
.so li{background:#E6EBF3;border-radius:12px;padding:12px 14px;line-height:1.5}
.so b{display:block;color:#1F2F4A}.so span{font-size:13px;color:#5a6475}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.menu{background:#E6EBF3}
""",
 js="",
 ticker=["営業時間・定休日は、お店に確認して記入します", "メニュー・料金は、お店に確認して記入します"],
)

G["css"] += '.fv .status,.fv-photo .status{color:#1d2b3a}.fv-photo::after{background:linear-gradient(180deg,rgba(20,24,30,.5) 0%,rgba(20,24,30,.58) 45%,rgba(20,24,30,.88) 100%)}.fv-photo h1,.fv-photo h1 .nm,.fv-photo .area,.fv-photo .kana{color:#fff}'
G["css"] += '.fv-photo .wrap p:not(.status),.fv-photo .cap,.fv-photo .catch{color:#fff!important}.fv-photo .btn.line{color:#fff!important;border-color:rgba(255,255,255,.85)!important}'
G["mq"] = ["戸田市上戸田", "洋服のお直し・仕立て", "営業時間は確認中", "メニュー・料金は、お店に確認して記入します（表示例）"]
G["mq_style"] = {"bg": "#1F2F4A", "fg": "#FAF9F6", "sep": "◆", "sepc": "#C9A45C", "font": "serif"}

from sora_conf import add, apply_sora
add("tailor", hero=3342364, light_name=True, photos=[3342364, 39548, 2564604, 5452905, 3342364],
    alt="ミシンで布を縫う手元のイメージ写真", eyebrow="TAILOR — ALTERATIONS & MADE TO ORDER", tate="まず、気軽にご相談を。",
    wm={'scene': 'Welcome', 'soudan': 'Guide', 'menu': 'Menu', 'access': 'Welcome'},
    str=[("相談", "困りごとから、<br>お聞かせください。", "どこをどう直したいか、うかがいます。<br>お電話でもどうぞ。", 2, "糸と針のイメージ写真"),
         ("手仕事", "一針ずつ、<br>ていねいに。", "洋服に合わせて、仕立てと直しを行います。<br>内容はお店が決めます（サンプル）。", 3, "糸巻きと針とボタンのイメージ写真"),
         ("対応", "誠実に、<br>わかりやすく。", "分からない点はその都度ご説明します。<br>安心してご相談ください。", 4, "針と糸のイメージ写真")])
apply_sora(globals(), "tailor")
IMAGES[0] = {"use": "トップ", "url": "img/hero-wide.webp, img/hero-tall.webp", "source": "Gemini（画像生成AI）", "page": "", "license": "AI生成（DCが作成）"}

from sora_conf import PX
G["kata"] = dict(
 story={"title": "ご相談から仕上がりまで、<br>4つの流れです。", "lead": "実際の流れは、お店に確認して記入します。下はイメージです。",
        "steps": [("ご相談", "直したい服をお持ちいただき、お話をうかがいます。"), ("確認", "仕上がりのイメージを、一緒に確かめます。"),
                  ("お見積もり", "料金と仕上がり日をお伝えします（表示例）。"), ("お受け取り", "仕上がったら、着心地をご確認ください。")]},
 anshin={"title": "ご相談の前に", "lead": "分かっていることだけ、載せています。",
         "tags": ["お直しのご相談OK", "制服のご相談OK", "お一人でもOK"],
         "rows": [("所在地", "埼玉県戸田市上戸田2丁目14-20"), ("電話", "048-441-5136"), ("営業時間", "お店に確認して記入します"), ("定休日", "お店に確認して記入します"), ("お支払い", "お店に確認して記入します")],
         "notes": ["内容はすべてサンプルです。実際の内容は、お店でご確認ください。"]},
)

BACKDROP = {'tex': 'soft', 'pat': 'dots', 'alt': 'waves', 'dark': 'velvet', 'glow': '#ffffff', 'op': '.10'}
