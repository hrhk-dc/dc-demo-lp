"""実店舗デモ：demo-lp/2026-12-04/kinu-chiffon-q7d3（お手本 genres/bakery.py の全コピーから作成）
お手本の構造・全セクション・機能は削らない。書き換えるのは末尾の「店舗固有の差し替え」ブロックだけ。
トップ画像・メニュー写真など：お手本の img/ と同じ枚数・配置が自動でコピーされる（ジャンルに合う画像）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "food-bakery", "パン・洋菓子・和菓子", "飲食店", 80
RESEARCH = ["パン アンコール（静岡新聞）", "スマイリングベーカリー にこにこ（取り置き予約）", "静岡の町のパン屋（静岡新聞）", "Wixのカフェ・ベーカリーテンプレート", "カフェ・焼き菓子の調査（food-cafe と共通）"]

import json, pathlib
OUT = "demo-lp/2026-12-04/kinu-chiffon-q7d3"
TEMPLATE = "bakery"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="8"/><feDisplacementMap in="SourceGraphic" scale="1.5"/></filter>'
 '<linearGradient id="gCrust" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#D8913E"/><stop offset="1" stop-color="#A55F22"/></linearGradient>'
 '<linearGradient id="gCroi" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E7A54C"/><stop offset="1" stop-color="#B66A26"/></linearGradient>'
 '<symbol id="shoku" viewBox="0 0 160 120"><path d="M20 110V54q0-40 30-40h60q30 0 30 40v56z" fill="url(#gCrust)" stroke="#4A2E1E" stroke-width="3"/><path d="M36 50q0-24 22-24M76 50q0-24 22-24" stroke="#F2C98A" stroke-width="4" fill="none" opacity=".6"/><path d="M20 110h120" stroke="#4A2E1E" stroke-width="3"/></symbol>'
 '<symbol id="croi" viewBox="0 0 160 100"><path d="M10 70Q40 20 80 20t70 50q-20 10-30 0-10-30-40-30t-40 30q-10 10-30 0z" fill="url(#gCroi)" stroke="#4A2E1E" stroke-width="3"/>' + "".join(f'<path d="M{x} {y}q6 14 0 30" stroke="#8A4A1A" stroke-width="2" fill="none"/>' for x, y in [(50,34),(66,26),(82,24),(98,26),(114,34)]) + '</symbol>'
 '<symbol id="shio" viewBox="0 0 160 100"><path d="' + blob(80, 56, 64, 30, 12, .05, 3) + '" fill="url(#gCroi)" stroke="#4A2E1E" stroke-width="3"/>' + "".join(f'<path d="M{40+i*20} 36q10 20 4 40" stroke="#8A4A1A" stroke-width="2" fill="none"/>' for i in range(5)) + "".join(f'<rect x="{x}" y="{y}" width="3" height="3" fill="#fff"/>' for x, y in [(60,40),(84,36),(104,44),(74,52),(96,30)]) + '</symbol>'
 '<symbol id="anpan" viewBox="0 0 160 100"><ellipse cx="80" cy="62" rx="62" ry="32" fill="url(#gCrust)" stroke="#4A2E1E" stroke-width="3"/><ellipse cx="66" cy="48" rx="18" ry="6" fill="#fff" opacity=".25"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="1.6" fill="#2a1a10"/>' for x, y in [(76,40),(82,38),(88,42),(80,44),(86,36)]) + '</symbol>'
 '<symbol id="kago" viewBox="0 0 300 140"><path d="M10 50h280l-24 84H34z" fill="#C9A06A" stroke="#4A2E1E" stroke-width="3"/>' + "".join(f'<path d="M{20+i*20} 54l{(-1)**i*8} 76" stroke="#8A6A3E" stroke-width="2"/>' for i in range(14)) + '<path d="M10 50h280" stroke="#4A2E1E" stroke-width="5"/></symbol>'
 '<symbol id="oven" viewBox="0 0 200 160"><rect x="10" y="10" width="180" height="140" rx="10" fill="#3A3A3A" stroke="#1d1d1d" stroke-width="3"/><rect x="26" y="36" width="148" height="70" rx="6" fill="#F2A34A"/><rect x="26" y="36" width="148" height="70" rx="6" fill="none" stroke="#1d1d1d" stroke-width="3"/>'
 '<path d="M30 92h140" stroke="#8A4A1A" stroke-width="3"/><rect x="40" y="16" width="16" height="10" rx="3" fill="#bbb"/><rect x="64" y="16" width="16" height="10" rx="3" fill="#bbb"/><rect x="26" y="118" width="148" height="10" rx="5" fill="#bbb"/></symbol>'
)

def ill(label, sym, vb="0 0 160 100"):
    return f'<svg viewBox="{vb}" role="img" aria-label="{label}のイメージイラスト"><g filter="url(#rough)"><use href="#{sym}"/></g></svg>'

hero = ('<svg class="hero-ill" viewBox="0 0 360 270" role="img" aria-label="シフォンケーキのイメージイラスト"><circle cx="180" cy="120" r="112" fill="#F7D07A"/>'
        + "".join(f'<path d="M180 120L{180+150*__import__("math").cos(a*0.5236):.0f} {120+150*__import__("math").sin(a*0.5236):.0f}" stroke="#fff" stroke-width="10" opacity=".25"/>' for a in range(12)) +
        '<g filter="url(#rough)"><use href="#shoku" x="90" y="40" width="150" height="112"/><use href="#croi" x="20" y="110" width="150" height="94"/><use href="#shio" x="190" y="110" width="140" height="88"/><use href="#anpan" x="110" y="130" width="130" height="81"/>'
        '<use href="#kago" x="20" y="150" width="320" height="120"/></g><g class="steam" fill="none" stroke="#fff" stroke-width="3"><path d="M150 40q-8-12 0-24t0-24"/><path d="M180 36q-8-12 0-24t0-24"/></g></svg>')

YAKI = [("7:30", "食パン（角・山）", "shoku"), ("8:00", "クロワッサン", "croi"), ("9:00", "塩パン", "shio"), ("10:30", "あんぱん・クリームパン", "anpan"), ("11:30", "惣菜パン", "croi"), ("13:00", "塩パン（2回目）", "shio"), ("15:00", "食パン（2回目）", "shoku")]
C = dict(main="#4A2E1E", main2="#5E3C28", paper="#FBF6EC", wood="#F1E4C8", acc="#C2542D", ink="#3A2418", gold="#F7D07A", line="#e3d4b5", on="#FBF6EC", sub="#6e5b4a")
G = dict(
 place=place, title_genre="シフォンケーキ専門店", description="蕨市のシフォンケーキ専門店",
 fonts_href="https://fonts.googleapis.com/css2?family=Kiwi+Maru:wght@500&family=Zen+Maru+Gothic:wght@400;500;700;900&display=swap",
 font_head='"Zen Maru Gothic",sans-serif', font_body='"Zen Maru Gothic",sans-serif', font_name='"Kiwi Maru",serif', name_weight=500, colors=C, radius="18px", rv_menu=True,
 tex=dict(paper=dots("#C2542D", .05, 22, 1.4), wood=noise(.5,.4,.25,.08,".7",3), main=dots("#fff", .06, 20, 1.4), alt=stripes("#C2542D", .04, 14)),
 defs=defs, ticker=["約40種類のシフォンケーキ", "手作業で焼いています"],
 area_line="蕨市北町　シフォンケーキ専門店", name_small="101 シフォンケーキ専門店", name_big="Kinu.",
 catch="ふんわり、しっとり。<br>手づくりのシフォンケーキ。", hero=hero, btn2=("#menu", "シフォンを見る"), fixed2=("#reserve", "ご予約"),
 nav=[("#menu", "シフォン", "menu"), ("#reserve", "ご予約", "bag"), ("#access", "営業時間", "pin")],
 share_title="101 シフォンケーキ専門店 Kinu.（蕨市）", schema="Bakery",
 sections=[
  scene("どんなシフォンを<br>さがしてますか。", "自分用、手みやげ、お祝い、季節のおやつ。", [("自分用に", "お好みの味<br>カット", "#menu", ICONS["first"]), ("手みやげに", "ホール<br>ギフト", "#menu", ICONS["bag"]), ("季節の味", "季節限定<br>シフォン", "#menu", ICONS["talk"]), ("前もって", "ご予約<br>お取り置き", "#reserve", ICONS["cal"])], style="tile"),
  menu_cards("シフォンケーキ", "約40種類。季節限定の味もあります。", [
    ("特製シフォン（バニラ）", "価格は店頭で", "看板", "人気のバニラ味。小さな型でしっとり焼き上げています", ill("シフォンケーキ", "shoku", "0 0 160 120")),
    ("季節のシフォン", "価格は店頭で", "季節限定", "季節の素材を使った限定の味です", ill("シフォンケーキ", "shio")),
    ("定番の味いろいろ", "価格は店頭で", None, "約40種類の中から、お好みの味を", ill("シフォンケーキ", "croi"))],
    [("ホール（丸ごと）", "ご相談ください"), ("カット", "店頭でご確認ください"), ("ハンドメイドグッズ", "店頭にあります")], dark=False),
  work("小さな型で、<br>手作業で焼く。", ill("オーブン", "oven", "0 0 200 160"), [("小さな型で", "小さな型で焼き上げ、焼き時間を短くして、生地のしっとり感を保っています。"), ("無添加で", "ベーキングパウダーは使わず、メレンゲの調整だけでふっくら仕上げています。"), ("すべて手作業", "生地づくりから焼き上げまで、すべて手作業で行っています。")], "出典：埼玉県の商店紹介ページ。詳しい内容は、お店に確認して書き直します。"),
  greeting("ごあいさつ", ["蕨市北町で、シフォンケーキ専門店をしています。", "小さな型で、ひとつずつ手作業で焼いています。", "ベーキングパウダーは使わず、メレンゲだけでふっくらと。", "お近くにお越しの際は、ぜひお立ち寄りください。"], "店主", "Kinu.", None, vertical=False),
  review(place, ["約40種類の味", "しっとりふんわり", "手作業で無添加"]),
  flow("buy", "お買いものの流れ", "ショーケースから、お好みのシフォンケーキを選んでください。", ill("かご", "kago", "0 0 300 140"), "",
       [("選ぶ", "約40種類の中から、お好みの味を。"), ("お会計", "カットかホールか、スタッフにお伝えください。"), ("温めて", "レンジやトースターで温めても、おいしく召し上がれます。")]),
  reserve("シフォンケーキのご予約", "受け取りの日・ケーキ・時間を選ぶだけ。定休日は選べないようになっています。", mode="menu", menus=["特製シフォン（バニラ）", "季節のシフォン", "お好みの味 ホール", "詰め合わせ"], line_text="新しい味や、営業のお知らせ。ご予約もLINEで。"),
  news([], "店休日（毎週月曜・第2・第4火曜）"),
  faq([("定休日はいつですか？", "毎週月曜日と、第2・第4火曜日です。"), ("営業時間は？", "10時から18時までです。"), ("どんな味がありますか？", "約40種類。季節限定の味もあります。"),
       ("温めて食べられますか？", "電子レンジやオーブントースターで温めても、おいしく召し上がれます。"),
       ("イートインはありますか？", None), ("卵や乳を使わないものはありますか？", None), ("駐車場はありますか？", None), ("カードや電子マネーは使えますか？", None)]),
  access(place, "蕨駅から徒歩約10分（蕨市役所から徒歩1分）", "%E8%95%A8%E5%B8%82%E5%BD%B9%E6%89%80"),
 ],
 css="""
.fv h1 .nm{font-size:clamp(64px,18vw,140px);color:#F7D07A;white-space:nowrap;letter-spacing:.04em}
.fv{border-radius:0 0 50% 50% / 0 0 24px 24px}
h2{font-weight:900}
.tile a{border-radius:22px;border:2px solid #4A2E1E;box-shadow:4px 4px 0 #F7D07A}
.yaki{background:var(--wood)}
.ytl{list-style:none;margin-top:22px;position:relative;padding-left:12px}
.ytl::before{content:"";position:absolute;left:52px;top:10px;bottom:10px;width:3px;background:#4A2E1E;opacity:.25}
.ytl li{display:grid;grid-template-columns:52px 60px 1fr auto;gap:10px;align-items:center;padding:8px 0}
.ytl time{font-weight:900;font-size:16px}
@media(max-width:380px){.ytl li{grid-template-columns:50px 46px 1fr auto;gap:6px}.ytl em{padding:2px 7px;font-size:11px}}
@media(max-width:340px){.ytl li{grid-template-columns:46px 36px 1fr auto;gap:4px}.ytl em{padding:2px 5px;font-size:10px}.ytl time{font-size:14px}}
.yi svg{width:60px;display:block}
.ytl b{font-size:16px}
.ytl em{white-space:nowrap;font-style:normal;font-size:12px;font-weight:700;border-radius:999px;padding:2px 10px}
.ytl li.done em{background:#fff;color:#6e5b4a}
.ytl li.hot em{background:#C2542D;color:#fff;animation:blink 1.6s infinite}
.ytl li.next em{background:#F7D07A;color:#3A2418}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.mcard{border:2px solid #4A2E1E}
.mill{background:#FBF6EC;border-radius:14px}
.job{border-top-color:#C2542D;border-radius:14px}
.aisatsu{background:#4A2E1E!important}
""",
 js="""(function(){const {m}=nowJST();const lis=[...document.querySelectorAll("#ytl li")];let nextSet=false;
lis.forEach(li=>{const t=toMin(li.dataset.t),e=li.querySelector("em");if(m>=t&&m<t+60){li.classList.add("hot");e.textContent="焼きたて"}else if(m>=t+60){li.classList.add("done");e.textContent="並んでいます"}else if(!nextSet){li.classList.add("next");e.textContent="次の焼き上がり";nextSet=true}});})();""",
)


from sora_conf import apply_sora
import sora_conf
sora_conf.CONF["kinu"] = dict(sora_conf.CONF["bakery"], hero=1359331, photos=[1605486, 1359318, 11019175, 1359328, 34411312],
    alt="シフォンケーキのイメージ写真", eyebrow="KINU. — CHIFFON CAKE", tate="ふんわり、しっとり。",
    wm={"scene": "Chiffon", "menu": "Menu", "yaki": "Fresh", "access": "Welcome"},
    str=[("手作業", "ひとつずつ、<br>手作業で焼く。", "生地づくりから焼き上げまで、すべて手作業です。<br>小さな型で焼き、しっとり感を保っています。", 2, "シフォンケーキのイメージ写真"),
         ("無添加", "メレンゲだけで、<br>ふっくら。", "ベーキングパウダーは使わず、メレンゲの調整だけで仕上げています。<br>素材のやさしい味をめざしています。", 3, "シフォンケーキのイメージ写真"),
         ("品ぞろえ", "約40種類。<br>季節の味も。", "定番の味から季節限定まで、約40種類。<br>人気は特製シフォン（バニラ味）です。", 4, "シフォンケーキのイメージ写真")])
apply_sora(globals(), "kinu")

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 kanban={"title": "まずは、この3つを。", "lead": "約40種類の中から、はじめての方におすすめの味です。",
         "items": [("特製シフォン（バニラ）", "価格は店頭で", "人気のバニラ味。しっとり、ふんわりした食感です。", PX(1359318, 900, 900), "シフォンケーキのイメージ写真"),
                   ("季節のシフォン", "価格は店頭で", "季節の素材を使った限定の味です。", PX(11019175, 900, 900), "シフォンケーキのイメージ写真"),
                   ("お好みの味", "価格は店頭で", "定番の味がたくさん。お好きな味をお選びください。", PX(1359328, 900, 900), "シフォンケーキのイメージ写真")],
         "more": ("#menu", "シフォンケーキをすべて見る")},
 story={"title": "シフォンケーキは、<br>温めても、おいしい。", "lead": "そのままでも、温めても。",
        "src": PX(34411312, 900, 1100), "alt": "シフォンケーキのイメージ写真",
        "steps": [("起", "まずはそのまま。ふんわりした生地の、やさしい甘さをどうぞ。"),
                  ("承", "しっとりした食感は、小さな型で焼いているからです。"),
                  ("転", "電子レンジやオーブントースターで温めると、また違った味わいに。"),
                  ("結", "紅茶やコーヒーと一緒に、ゆっくりお楽しみください。")]},
 anshin={"title": "ご来店の前に", "lead": "お持ち帰りのシフォンケーキを、お気軽に。",
         "tags": ["テイクアウト", "ご予約OK", "ハンドメイドグッズあり", "季節限定あり"],
         "rows": [("席数", "お持ち帰りが中心です（表示例）"), ("お支払い", "お店に確認して記入します"), ("ご予約", "お電話（048-420-5133）で承ります（表示例）")],
         "notes": ["人気の味は、夕方に少なくなることがあります。", "ホールのご注文は、お早めにご相談ください。"]},
 people={"title": "シフォンケーキを焼くのは、<br>この店主です。", "lead": "ひとつずつ、手作業で焼いています。",
         "items": [{"ini": "K", "role": "店主", "name": "Kinu.", "stats": [("40", "種類", "シフォンケーキの味"), ("10", "時", "開店時間"), ("18", "時", "閉店時間")],
                    "quals": ["手作業で製造", "ベーキングパウダー不使用"], "msg": "小さな型で焼いて、しっとり感を大切にしています。"}]},
 updates={"title": "お店のこと。", "lead": "営業時間と定休日のご案内です。",
          "items": [("営業時間", "10:00〜18:00", "水曜〜日曜は10時から18時まで営業しています", PX(1359318, 600, 600), "シフォンケーキのイメージ写真"),
                    ("定休日", "月曜・第2/第4火曜", "毎週月曜日と、第2・第4火曜日はお休みです", PX(11019175, 600, 600), "シフォンケーキのイメージ写真"),
                    ("ご案内", "約40種類", "季節限定の味もあります", PX(1359328, 600, 600), "シフォンケーキのイメージ写真")]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'kraft', 'pat': 'wheat', 'alt': 'dots', 'dark': 'velvet', 'glow': '#fff4dc', 'op': '.12'}


# =====================================================================
# 店舗固有の差し替え（ここだけ書き換える。上のお手本の中身は削らない）
#   差し替えてよいもの：店名・地域・ジャンル語・マップ/座標・分かっている住所/電話/営業時間
#   差し替えないもの  ：品書き・価格・店主紹介・強み等のサンプル内容（build が「表示例」注記を付ける）
# =====================================================================
G.update(
    area_line="蕨市・北町　シフォンケーキ専門店",
    name_small="シフォンケーキ専門店",
    name_big="Kinu.",
    title_genre="シフォンケーキ専門店",
    description="蕨市北町のシフォンケーキ専門店「101 シフォンケーキ専門店 Kinu.」。約40種類を手作業で。営業10〜18時（営業用サンプル）。",
    share_title="101 シフォンケーキ専門店 Kinu.（蕨市）",
    name_html='<small>101 シフォンケーキ専門店</small><span class="nm">Kinu.</span>',
    catch="ふんわり、しっとり。<br>手づくりのシフォンケーキ。",
)
SUBS = []
