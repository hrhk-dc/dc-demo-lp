"""実店舗デモ：demo-lp/2026-12-05/porque-hanaten-q7k2（101 ポルク花店）A178
花店に当てはまるお手本が無いため、汎用お手本（クリーニング）は流用せず花店用のオリジナル構成。
セクション構成（id）は other-hanyou と同じ枠（品質ゲート用）だが、文章・料金・写真・仕掛けはすべて花店用。
品書き・料金・店主紹介などの実データは無いため、すべて「表示例」。"""
from engine import *
import json, pathlib

SLUG, LABEL, GROUP, ORDER = "shop-porque-hanaten-q7k2", "花店", "実店舗", 900
RESEARCH = []
OUT = "demo-lp/2026-12-05/porque-hanaten-q7k2"
TEMPLATE = "hanyou"   # 品質ゲートの枠だけ。内容は使わない
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="47"/><feDisplacementMap in="SourceGraphic" scale="1"/></filter>'
 '<symbol id="bike" viewBox="0 0 120 70"><g fill="none" stroke="#3E5A47" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><circle cx="60" cy="22" r="9"/><circle cx="42" cy="30" r="8"/><circle cx="78" cy="30" r="8"/><path d="M60 31v34M60 50c-10-4-16-8-18-12M60 44c10-4 16-8 18-14M46 66h28"/></g></symbol>')
hero = ('<svg class="hero-ill" viewBox="0 0 360 260" role="img" aria-label="花のイメージイラスト"><rect width="360" height="260" rx="24" fill="#F3E4E4"/><g filter="url(#rough)">'
        '<use href="#bike" x="40" y="80" width="280" height="163"/><path d="M0 240h360" stroke="#3E5A47" stroke-width="3"/></g></svg>')


# 予算シミュレーター（日付に依存しない：選ぶと料金の目安の合計が出る）
YK = [("ミニブーケ（小さな花束）", 1100), ("花束（おまかせ・中）", 3300), ("花束（おまかせ・大）", 5500), ("アレンジメント（かご・器入り）", 4400), ("鉢植え・観葉植物（小）", 2200), ("ラッピング・メッセージカード", 0)]
yoken = sec("hayami", "hayami", h2("ほしいお花を選ぶと、<br>ご予算の目安が出ます。", "数は＋と－で変えられます。") +
  '<div class="hy"><ul class="hyl">' + "".join(f'<li data-p="{p}"><span class="hyn">{n}<small>{(f"{p:,}円〜" if p else "無料")}（表示例）</small></span><span class="hyc"><button type="button" aria-label="{n}をへらす">−</button><output>0</output><button type="button" aria-label="{n}をふやす">＋</button></span></li>' for n, p in YK) + '</ul>'
  '<div class="hyr" aria-live="polite"><p>ご予算の目安<b id="hyp">0円</b></p><p>お花の種類<b>ご相談</b></p></div></div>'
  '<p class="note">金額は表示例です（税込）。お花の種類・季節・大きさでかわります。ご希望をうかがってから、お見積もりをお伝えする想定です。</p>')

C = {'main': '#3E5A47', 'main2': '#55765F', 'paper': '#FBF6F3', 'wood': '#F3E4E4', 'acc': '#D86A8A', 'ink': '#2A3A2F', 'gold': '#E8B36A', 'line': '#e6d3d3', 'on': '#FBF6F3', 'sub': '#6b6360'}
MAPQ = "%E6%9D%B1%E4%BA%AC%E9%83%BD%E6%9D%BF%E6%A9%8B%E5%8C%BA%E5%9D%82%E4%B8%8B1%E4%B8%81%E7%9B%AE16-12%20%E6%9E%97%E8%8D%98%20101%20%E3%83%9D%E3%83%AB%E3%82%AF%E8%8A%B1%E5%BA%97"
G = dict(
 place=place, title_genre="花店", description="板橋区・坂下の花店「101 ポルク花店」のご案内（営業用サンプル）。花束・アレンジメント・鉢花・お祝い花のイメージを掲載しています。",
 fonts_href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700;900&family=BIZ+UDPGothic:wght@400;700&display=swap",
 font_head='"Zen Maru Gothic",sans-serif', font_body='"BIZ UDPGothic",sans-serif', name_weight=900, colors=C, radius="10px", rv_menu=False,
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs=defs, area_line="板橋区・坂下　花店", name_small="", name_big="101 ポルク花店",
 catch="花束・アレンジメント・お祝い花、<br>まずはお気軽にご相談ください。", hero=hero, btn2=("#hayami", "ご予算の目安"), fixed2=("#hayami", "料金"),
 nav=[("#hayami", "料金", "bag"), ("#menu", "お花", "menu"), ("#first", "ご注文", "first"), ("#access", "アクセス", "pin")],
 share_title="101 ポルク花店（板橋区）", schema="Florist",
 sections=[
  scene("こんな時に、<br>ご相談ください。", "", [("贈り物", "誕生日・記念日<br>感謝を伝える花", "#hayami", ICONS["bag"]), ("お祝い", "開店・開業・<br>退職・発表会", "#first", ICONS["talk"]), ("おうちに", "部屋に飾る<br>季節の花・鉢花", "#menu", ICONS["menu"]), ("お供え", "お見舞い・<br>お供えの花", "#access", ICONS["pin"])], style="tile"),
  yoken,
  price_table("花束・アレンジメント・そのほか", "すべて税込・表示例です。実際の料金はお店でご確認ください。", [
    ("花束・アレンジメント", [("ミニブーケ", "", "1,100円〜"), ("花束（おまかせ）", "ご予算とイメージで", "3,300円〜"), ("アレンジメント", "かご・器入り", "4,400円〜"), ("ラッピング・メッセージカード", "", "無料")]),
    ("鉢花・お祝い", [("鉢植え・観葉植物", "表示例", "2,200円〜"), ("お祝い・お供えの花", "表示例", "要相談"), ("スタンド花・大きなアレンジ", "表示例", "要相談")])],
    note="料金・取り扱いのお花は表示例です。季節やお花の種類でかわります。"),
  flow("first", "はじめての方へ", "", None, "",
       [("ご希望をお伝え", "贈る相手・用途・ご予算・お好みの色をお聞かせください。"), ("お花を選ぶ", "その日のお花を見ながら、いっしょに決めます。"), ("お包みします", "ラッピングやメッセージカードもご相談ください。"), ("お渡し", "お持ち帰りの方法・飾り方のポイントもお伝えします。")]),
  work("お花の選び方を、<br>いっしょに考えます。", '<svg viewBox="0 0 340 200" role="img" aria-label="花束をつくるイメージイラスト"><rect width="340" height="200" fill="#F3E4E4"/><g filter="url(#rough)"><rect x="20" y="160" width="300" height="12" fill="#fff" stroke="#3E5A47" stroke-width="2.5"/><use href="#bike" x="100" y="30" width="140" height="140"/><circle cx="170" cy="70" r="36" fill="none" stroke="#D86A8A" stroke-width="3" opacity=".8"/></g></svg>',
       [("聞く", "贈る相手・シーン・お好みの色をおうかがいします。"), ("提案", "季節のお花から、ご予算に合わせてご提案します。"), ("つくる", "ご納得いただいてから、その場でお包みします。")]),
  greeting("ごあいさつ", ["お花のことなら、", "どんなことでもご相談ください。", "贈り物も、おうち用も、", "まずは気軽にお声がけください。"], "店主", "（お名前は表示例）", None, vertical=False),
  space("お店のご案内", '<svg viewBox="0 0 340 200" role="img" aria-label="お店の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#3E5A47" stroke-width="2"><rect x="8" y="8" width="324" height="170" rx="12"/><rect x="24" y="100" width="200" height="34" rx="6" fill="#F3E4E4"/><path d="M24 40h290" stroke-width="6"/><rect x="250" y="80" width="64" height="80" rx="6"/><path d="M80 178v-12h60v12" stroke="#D86A8A"/></g>'
        '<g font-family="BIZ UDPGothic,sans-serif" font-size="12" fill="#2A3A2F"><text x="124" y="122" text-anchor="middle">カウンター</text><text x="170" y="62" text-anchor="middle">切り花・鉢花の棚</text><text x="282" y="124" text-anchor="middle">作業台</text><text x="110" y="158" fill="#D86A8A" text-anchor="middle">入口</text></g></svg>',
        [("店頭", "季節のお花を見ながらご相談いただけます（表示例）。"), ("カウンター", "ラッピング・メッセージカードもその場でお付けします（表示例）。"), ("ご予約", "大きな花束・お祝い花は、ご予約をおすすめします（表示例）。")]),
  review(place, ["相談しやすい", "予算に合わせてくれる", "季節のお花が選べる"]),
  reserve("ご来店・ご注文のご予約", "お渡しの日にちと、ご希望のお花を選んでください。", mode="menu", menus=["花束", "アレンジメント", "鉢花・観葉植物", "お祝い・お供えの花"], line_text="季節のお花や、臨時休業のお知らせをお届けします。"),
  news([("お知らせ", "営業日・営業時間のお知らせは、ここに載せます（表示例）。")], "定休日：毎週 火・水・木曜日"),
  faq([("当日の注文でも花束はつくれますか？", "お花の在庫によります。お急ぎの時はお電話でご相談ください（表示例）。"), ("予算はいくらからですか？", "ミニブーケは1,100円〜の想定です（表示例）。"), ("お花の種類を指定できますか？", "ご希望をうかがい、季節のお花からご提案します（表示例）。"),
       ("配達はしていますか？", None), ("カードや電子マネーは使えますか？", None), ("駐車場はありますか？", None)]),
  access(place, "所在地：東京都板橋区坂下1丁目16−12 林荘（Googleマップで道順を確認できます）", MAPQ, title="営業時間・アクセス"),
 ],
 css="""
.fv .btn.line{color:#fff;border-color:#fff}
.fv h1 .nm{font-size:clamp(40px,12vw,100px);white-space:normal}
.tile a{background:#fff;border:2px solid #F3E4E4}
.hayami{background:#fff}
.hy{background:#F3E4E4;border-radius:16px;padding:14px;margin-top:18px}
.hyl{list-style:none;padding:0;margin:0;display:grid;gap:8px}
.hyl li{display:flex;justify-content:space-between;align-items:center;gap:10px;background:#fff;border-radius:12px;padding:8px 10px 8px 14px}
.hyn{font-weight:700;line-height:1.4}.hyn small{display:block;font-weight:400;color:#6b6360}
.hyc{display:flex;align-items:center;gap:6px}
.hyc button{width:44px;height:44px;border-radius:50%;border:2px solid #3E5A47;background:#fff;font:700 20px sans-serif;color:#3E5A47;cursor:pointer}
.hyc output{min-width:24px;text-align:center;font:800 20px "Zen Maru Gothic",sans-serif}
.hyr{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:12px}
.hyr p{margin:0;background:#3E5A47;color:#fff;border-radius:12px;padding:10px 12px;font-size:13px}
.hyr b{display:block;font:800 22px "Zen Maru Gothic",sans-serif;color:#fff}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.menu{background:#F3E4E4}
.job{border-top-color:#D86A8A}.job b{color:#3E5A47}
""",
 js="""(function(){const L=[...document.querySelectorAll(".hyl li")];
function u(){let s=0;L.forEach(li=>{s+=+li.querySelector("output").value*+li.dataset.p});document.getElementById("hyp").textContent=s.toLocaleString()+"円"}
L.forEach((li,i)=>{const o=li.querySelector("output");o.value=i===0?1:0;const[b1,b2]=li.querySelectorAll("button");b1.onclick=()=>{o.value=Math.max(0,+o.value-1);u()};b2.onclick=()=>{o.value=+o.value+1;u()}});u();})();""",
)


from sora_conf import add, apply_sora, PX
add("porque", hero=0, light_name=True, photos=[5414056, 5894099, 5414056, 5894099, 5414056],
    alt="花束がバケツに入ったお店のイメージ写真（AI生成）", eyebrow="FLOWER SHOP — BOUQUET & GIFT", tate="お花を、気軽に。",
    wm={'scene': 'Welcome', 'hayami': 'Guide', 'menu': 'Flowers', 'access': 'Welcome'},
    str=[("相談", "贈る相手を、<br>お聞かせください。", "用途・ご予算・お好みの色をうかがい、<br>季節のお花からご提案します。", 2, "花束をリボンで結ぶ手元のイメージ写真"),
         ("料金", "ご予算の目安を、<br>先にお伝えします。", "花束・アレンジメントの目安を事前にお伝えします。<br>実際の金額はお店が決めます（サンプル）。", 3, "花を整える手元のイメージ写真"),
         ("対応", "ラッピングも、<br>ご相談ください。", "リボン・包み紙・メッセージカードなど、<br>贈り物らしく仕上げます。", 4, "花束をリボンで結ぶ手元のイメージ写真")])
apply_sora(globals(), "porque")
G["IMAGES"] = place["images"]

G["kata"] = dict(
 story={"title": "ご相談から、<br>お渡しまでの4つの流れです。", "lead": "ご来店から、お受け取りまでの流れを先にご覧ください。",
        "steps": [("ご来店", "贈る相手・用途・ご予算をお聞かせください。"), ("お花選び", "季節のお花を見ながら、いっしょに選びます。"),
                  ("お包み", "ご納得いただいてから、その場でお包みします。"), ("お渡し", "お持ち帰りの方法・飾り方もお伝えします。")]},
 slider={"title": "お花づくりのイメージ", "lead": "写真はイメージです。横にスワイプできます。",
         "items": [(PX(5414056, 800, 1000), "花束をリボンで結ぶ手元のイメージ写真", "花束づくり（表示例）"), (PX(5894099, 800, 1000), "花を整える手元のイメージ写真", "花を整える（表示例）")]},
 anshin={"title": "ご来店の前に", "lead": "ご予算の目安は、お花を選ぶ前にお伝えします。",
         "tags": ["花束OK", "アレンジメントOK", "お祝い花OK", "お一人でもOK", "ラッピングOK", "メッセージカードOK"],
         "rows": [("相談・見積もり", "無料（お花を選ぶ前にご予算の目安をお伝えします）"), ("取り扱い", "切り花・アレンジメント・鉢花（表示例）"),
                  ("お支払い", "現金・各種決済（表示例）"), ("営業時間", "月・土・日 11:00〜14:00／16:00〜20:00、金 16:00〜20:00"),
                  ("定休日", "毎週 火・水・木曜日")],
         "notes": ["お花の種類・季節・大きさで料金がかわります。", "大きな花束・お祝い花は、ご予約をおすすめします。", "ご予約の変更は、お早めにご連絡ください（表示例）。"]},
 people={"title": "ご相談をうかがうのは、<br>この人です。", "lead": "わからないことは、正直にお伝えします。",
         "items": [{"ini": "P", "role": "店主", "name": "（表示例）", "stats": [("1", "つ", "ずつ、お話をうかがいます"), ("3", "つ", "用途・予算・お好み"), ("0", "円", "お見積もり")],
                    "quals": ["花束・アレンジメントの制作（表示例）"], "msg": "お花のご相談は、まずお聞かせください。"}]},
)
BACKDROP = {'tex': 'soft', 'pat': 'dots', 'alt': 'waves', 'dark': 'velvet', 'glow': '#ffffff', 'op': '.10'}

G.update(
    area_line="板橋区・坂下　花店",
    name_small="",
    name_big="101 ポルク花店",
    title_genre="花店",
    description="板橋区・坂下の花店「101 ポルク花店」のご案内（営業用サンプル）。",
    share_title="101 ポルク花店（花店）",
)
SUBS = [("食べ方の案内", "ご注文の流れの案内"), ("品書き・料金", "お花・料金")]
