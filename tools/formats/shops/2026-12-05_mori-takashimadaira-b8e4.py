"""実店舗デモ：demo-lp/2026-12-05/mori-takashimadaira-b8e4（モリ・板橋区高島平の模型店）
模型店に当てはまるお手本が無いため、汎用お手本（クリーニング）は流用せず、模型店としてオリジナル構成で書いた。
セクション構成（id）は other-hanyou と同じ枠（品質ゲート用）だが、文章・料金・写真・仕掛けはすべて模型店用。
取扱品・料金・店主紹介などの実データは無いため、すべて「表示例」。"""
from engine import *
import json, pathlib

SLUG, LABEL, GROUP, ORDER = "shop-mori-takashimadaira-b8e4", "模型店", "実店舗", 900
RESEARCH = []
OUT = "demo-lp/2026-12-05/mori-takashimadaira-b8e4"
TEMPLATE = "hanyou"   # 品質ゲートの枠だけ。内容は使わない
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="52"/><feDisplacementMap in="SourceGraphic" scale="1"/></filter>'
 '<symbol id="kit" viewBox="0 0 120 70"><g fill="#fff" stroke="#27324A" stroke-width="3" stroke-linejoin="round"><rect x="8" y="10" width="104" height="52" rx="4"/><path d="M8 24h104"/><rect x="18" y="32" width="38" height="22" fill="#F2B84B"/><circle cx="82" cy="43" r="11" fill="#D9552B"/></g></symbol>')
hero = ('<svg class="hero-ill" viewBox="0 0 360 260" role="img" aria-label="模型の箱のイメージイラスト"><rect width="360" height="260" rx="24" fill="#E7EAF2"/><g filter="url(#rough)">'
        '<use href="#kit" x="30" y="70" width="170" height="99"/><use href="#kit" x="150" y="110" width="170" height="99"/><path d="M0 240h360" stroke="#27324A" stroke-width="3"/></g></svg>')

# 予算シミュレーター（日付に依存しない：選ぶと費用の目安の合計が出る）
YK = [("プラモデル本体（1個）", 2200), ("塗料（1本）", 220), ("接着剤", 330), ("ニッパー", 1100), ("ヤスリ・スポンジヤスリ", 550), ("筆・筆洗いセット", 660)]
yoken = sec("hayami", "hayami", h2("つくりたいものを選ぶと、<br>費用の目安が出ます。", "数は＋と－で変えられます。") +
  '<div class="hy"><ul class="hyl">' + "".join(f'<li data-p="{p}"><span class="hyn">{n}<small>{p:,}円（表示例）</small></span><span class="hyc"><button type="button" aria-label="{n}をへらす">−</button><output>0</output><button type="button" aria-label="{n}をふやす">＋</button></span></li>' for n, p in YK) + '</ul>'
  '<div class="hyr" aria-live="polite"><p>費用の目安<b id="hyp">0円</b></p><p>実際の価格<b>店頭で確認</b></p></div></div>'
  '<p class="note">価格はすべて表示例です（税込）。実際の取扱品・価格はお店が決めます。</p>')

C = {'main': '#27324A', 'main2': '#33405C', 'paper': '#F5F6F9', 'wood': '#E7EAF2', 'acc': '#D9552B', 'ink': '#18202F', 'gold': '#F2B84B', 'line': '#d3d8e4', 'on': '#F5F6F9', 'sub': '#5a6376'}
G = dict(
 place=place, title_genre="模型店", description="板橋区・高島平の模型店「モリ」のご案内（営業用サンプル）。プラモデル・塗料・工具など、模型づくりの品ぞろえのイメージを掲載しています。",
 fonts_href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700;900&family=BIZ+UDPGothic:wght@400;700&display=swap",
 font_head='"Zen Maru Gothic",sans-serif', font_body='"BIZ UDPGothic",sans-serif', name_weight=900, colors=C, radius="10px", rv_menu=False,
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs=defs, area_line="板橋区・高島平　模型店", name_small="", name_big="モリ",
 catch="プラモデルも、塗料も、工具も。<br>つくる前の相談にどうぞ。", hero=hero, btn2=("#hayami", "費用の目安"), fixed2=("#hayami", "目安"),
 nav=[("#hayami", "費用の目安", "bag"), ("#menu", "取扱品", "menu"), ("#first", "はじめて", "first"), ("#access", "アクセス", "pin")],
 share_title="モリ（板橋区高島平の模型店）", schema="HobbyShop",
 sections=[
  scene("こんな時に、<br>ご相談ください。", "", [("はじめて", "何から買えば<br>いいか知りたい", "#first", ICONS["talk"]), ("プラモデル", "ガンプラ・車・<br>飛行機など", "#menu", ICONS["menu"]), ("塗料・工具", "足りない道具を<br>そろえたい", "#hayami", ICONS["bag"]), ("お店まで", "西台駅から<br>歩いて約3分", "#access", ICONS["pin"])], style="tile"),
  yoken,
  price_table("取扱品の例", "すべて税込・表示例です。実際の品ぞろえ・価格は店頭でご確認ください。", [
    ("模型・キット", [("プラモデル（スケールモデル）", "表示例", "1,100円〜"), ("プラモデル（キャラクターモデル）", "表示例", "880円〜"), ("ミニ四駆・パーツ", "表示例", "550円〜")]),
    ("塗料・工具・材料", [("塗料（ラッカー・水性）", "表示例", "220円〜"), ("ニッパー・ヤスリ", "表示例", "550円〜"), ("ジオラマ材料", "表示例", "330円〜")])],
    note="取扱品・価格は表示例です。在庫は日によって変わります。"),
  flow("first", "はじめての方へ", "", None, "",
       [("つくりたいものを決める", "好きな車・機体・キャラクターから選びます。"), ("道具を確認", "ニッパー・接着剤・塗料など、最初に必要な道具をご相談ください。"), ("お会計", "価格は店頭の表示をご確認ください。"), ("つくりはじめる", "わからないところは、次回ご来店のときにお聞きください。")]),
  work("つくる前に、<br>そろえておくもの。", '<svg viewBox="0 0 340 200" role="img" aria-label="模型づくりの道具のイメージイラスト"><rect width="340" height="200" fill="#E7EAF2"/><g filter="url(#rough)"><rect x="20" y="160" width="300" height="12" fill="#fff" stroke="#27324A" stroke-width="2.5"/><use href="#kit" x="40" y="50" width="150" height="88"/><use href="#kit" x="170" y="70" width="130" height="76"/></g></svg>',
       [("切る", "パーツはニッパーで切り離します。"), ("整える", "切り口はヤスリで整えます。"), ("組む・塗る", "接着剤と塗料で仕上げます。")]),
  greeting("ごあいさつ", ["模型づくりのことなら、", "どんなことでも", "ご相談ください。", "はじめての方も歓迎です。"], "店主", "（お名前は表示例）", None, vertical=False),
  space("お店のご案内", '<svg viewBox="0 0 340 200" role="img" aria-label="お店の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#27324A" stroke-width="2"><rect x="8" y="8" width="324" height="170" rx="12"/><path d="M24 40h290" stroke-width="6"/><rect x="24" y="100" width="150" height="34" rx="6" fill="#E7EAF2"/><rect x="230" y="80" width="84" height="80" rx="6"/><path d="M80 178v-12h60v12" stroke="#D9552B"/></g>'
        '<g font-family="BIZ UDPGothic,sans-serif" font-size="12" fill="#18202F"><text x="99" y="122" text-anchor="middle">レジ</text><text x="170" y="62" text-anchor="middle">プラモデルの棚</text><text x="272" y="124" text-anchor="middle">塗料・工具</text><text x="110" y="158" fill="#D9552B" text-anchor="middle">入口</text></g></svg>',
        [("店頭", "入口正面に特価品を並べるイメージです（表示例）。"), ("プラモデル", "スケールモデルとキャラクターモデルを取り扱うイメージです（表示例）。"), ("塗料・工具", "道具もまとめて見られるイメージです（表示例）。")]),
  review(place, ["オールジャンルで見やすい", "塗料・工具も揃う", "相談しやすい"]),
  reserve("ご来店前のご相談・お取り置き", "来店の日にちと、相談の内容を選んでください。", mode="menu", menus=["プラモデルの相談", "塗料・工具の相談", "お取り置き", "その他"], line_text="入荷や臨時休業のお知らせをお届けします。"),
  news([("お知らせ", "営業日・営業時間のお知らせは、ここに載せます（表示例）。")], "定休日はお店でご確認ください"),
  faq([("営業時間を教えてください", "掲載情報が見つからなかったため、Googleマップやお電話でご確認ください。"), ("はじめてでも買えますか？", "もちろんです。何を選べばいいか、お気軽にご相談ください（表示例）。"), ("取り置きはできますか？", None),
       ("在庫はありますか？", "日によって変わります。お電話でご確認ください（表示例）。"), ("カードや電子マネーは使えますか？", None), ("駐車場はありますか？", None)]),
  access(place, "都営三田線 西台駅A口から歩いて約3分（所在地：東京都板橋区高島平9丁目5-15）", "%E6%9D%B1%E4%BA%AC%E9%83%BD%E6%9D%BF%E6%A9%8B%E5%8C%BA%E9%AB%98%E5%B3%B6%E5%B9%B3%EF%BC%99%E4%B8%81%E7%9B%AE%EF%BC%95%E2%88%92%EF%BC%91%EF%BC%95%20%E3%83%A2%E3%83%AA", title="営業時間・アクセス"),
 ],
 css="""
.fv .btn.line{color:#fff;border-color:#fff}
.fv h1 .nm{font-size:clamp(40px,12vw,100px);white-space:normal}
.tile a{background:#fff;border:2px solid #E7EAF2}
.hayami{background:#fff}
.hy{background:#E7EAF2;border-radius:16px;padding:14px;margin-top:18px}
.hyl{list-style:none;padding:0;margin:0;display:grid;gap:8px}
.hyl li{display:flex;justify-content:space-between;align-items:center;gap:10px;background:#fff;border-radius:12px;padding:8px 10px 8px 14px}
.hyn{font-weight:700;line-height:1.4}.hyn small{display:block;font-weight:400;color:#5a6376}
.hyc{display:flex;align-items:center;gap:6px}
.hyc button{width:44px;height:44px;border-radius:50%;border:2px solid #27324A;background:#fff;font:700 20px sans-serif;color:#27324A;cursor:pointer}
.hyc output{min-width:24px;text-align:center;font:800 20px "Zen Maru Gothic",sans-serif}
.hyr{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:12px}
.hyr p{margin:0;background:#27324A;color:#fff;border-radius:12px;padding:10px 12px;font-size:13px}
.hyr b{display:block;font:800 22px "Zen Maru Gothic",sans-serif;color:#fff}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.menu{background:#E7EAF2}
.job{border-top-color:#D9552B}.job b{color:#27324A}
""",
 js="""(function(){const L=[...document.querySelectorAll(".hyl li")];
function u(){let s=0;L.forEach(li=>{s+=+li.querySelector("output").value*+li.dataset.p});document.getElementById("hyp").textContent=s.toLocaleString()+"円"}
L.forEach((li,i)=>{const o=li.querySelector("output");o.value=i===0?1:0;const[b1,b2]=li.querySelectorAll("button");b1.onclick=()=>{o.value=Math.max(0,+o.value-1);u()};b2.onclick=()=>{o.value=+o.value+1;u()}});u();})();""",
)

from sora_conf import add, apply_sora, PX
add("mori", hero=33846177, light_name=True, photos=[33846177, 29582800, 33846177, 29582800, 33846177],
    alt="棚のようにずらりと並んだ模型のイメージ写真", eyebrow="HOBBY SHOP — MODELS & TOOLS", tate="つくる前の、相談を。",
    wm={'scene': 'Welcome', 'hayami': 'Guide', 'menu': 'Menu', 'access': 'Welcome'},
    str=[("相談", "何から買うか、<br>いっしょに考えます。", "プラモデル・塗料・工具の選び方をご相談ください。<br>はじめての方も歓迎です（サンプル）。", 2, "並べた模型のイメージ写真"),
         ("品ぞろえ", "模型から道具まで。", "キット・塗料・工具・ジオラマ材料を取り扱うイメージです。<br>実際の取扱品はお店が決めます（サンプル）。", 3, "ケースに入った模型のイメージ写真"),
         ("駅近", "西台駅から、<br>歩いて約3分。", "都営三田線 西台駅A口から歩いて行けます。<br>道のりはGoogleマップでも確認できます。", 4, "並べた模型のイメージ写真")])
apply_sora(globals(), "mori")

G["kata"] = dict(
 story={"title": "ご来店から、<br>お買い物までの4つの流れです。", "lead": "はじめての方は、先に流れをご覧ください。",
        "steps": [("ご来店", "つくりたいものを、お聞かせください。"), ("ご相談", "必要な道具と、選び方をお伝えします。"), ("お会計", "価格は店頭の表示をご確認ください。"), ("つくる", "わからないところは、次回ご来店のときにお聞きください。")]},
 slider={"title": "模型のイメージ", "lead": "写真はイメージです。横にスワイプできます。",
         "items": [(PX(29582800, 800, 1000), "ケースに入った模型のイメージ写真", "ケースに入った模型（イメージ）"), (PX(33846177, 800, 1000), "ずらりと並べた模型のイメージ写真", "並べた模型（イメージ）")]},
 anshin={"title": "ご来店の前に", "lead": "在庫は日によって変わります。お電話でもご確認ください。",
         "tags": ["プラモデルOK", "塗料・工具OK", "はじめての方OK", "お一人でもOK", "西台駅から徒歩約3分"],
         "rows": [("相談", "無料（表示例）"), ("取扱品", "プラモデル・塗料・工具・ジオラマ材料など（掲載情報・表示例）"),
                  ("お支払い", "店頭でご確認ください"), ("営業時間", "Googleマップでご確認ください"),
                  ("お取り置き", "お電話でご相談ください（表示例）")],
         "notes": ["在庫・価格は店頭でご確認ください。", "お探しの品がある時は、先にお電話でご確認ください。", "営業日・営業時間は、お出かけ前にご確認ください。"]},
 people={"title": "ご相談をうかがうのは、<br>この人です。", "lead": "わからないことは、正直にお伝えします。",
         "items": [{"ini": "M", "role": "店主", "name": "（表示例）", "stats": [("1", "個", "ずつ、ご相談から"), ("3", "つ", "切る・整える・組む"), ("0", "円", "ご相談")],
                    "quals": ["模型の販売（表示例）"], "msg": "模型づくりの困りごとは、まずお聞かせください。"}]},
)
BACKDROP = {'tex': 'soft', 'pat': 'dots', 'alt': 'waves', 'dark': 'velvet', 'glow': '#ffffff', 'op': '.10'}

G.update(
    area_line="板橋区・高島平　模型店",
    name_small="",
    name_big="モリ",
    title_genre="模型店",
    description="板橋区・高島平の模型店「モリ」のご案内（営業用サンプル）。",
    share_title="モリ（板橋区高島平の模型店）",
)
SUBS = []
