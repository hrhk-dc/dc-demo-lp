"""実店舗デモ：demo-lp/2026-12-05/porc-hanaten-k5w2（101 ポルク花店）
花店に合うお手本が無いため、汎用お手本（クリーニング）は使わず、花店の言葉でオリジナル構成にした。
セクション構成（id）は other-hanyou と同じ枠（品質ゲート用）だが、文章・料金・写真・仕掛けはすべて花店用。
営業時間は依頼（アプリ登録）の情報。品書き・料金・店主紹介などは実データが無いため、すべて「表示例」。"""
from engine import *
import json, pathlib

SLUG, LABEL, GROUP, ORDER = "shop-porc-hanaten-k5w2", "花店", "実店舗", 900
RESEARCH = []
OUT = "demo-lp/2026-12-05/porc-hanaten-k5w2"
TEMPLATE = "hanyou"   # 品質ゲートの枠だけ。内容は使わない
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="47"/><feDisplacementMap in="SourceGraphic" scale="1"/></filter>'
 '<symbol id="flower" viewBox="0 0 120 120"><g fill="none" stroke="#3B4A3A" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">'
 '<path d="M60 70v44M60 100c-14-4-22-12-24-22 12 0 22 8 24 22zM60 92c12-4 20-12 22-22-12 0-20 8-22 22z"/>'
 '<circle cx="60" cy="40" r="10"/><circle cx="60" cy="18" r="9"/><circle cx="60" cy="62" r="9"/><circle cx="38" cy="40" r="9"/><circle cx="82" cy="40" r="9"/></g></symbol>')
hero = ('<svg class="hero-ill" viewBox="0 0 360 260" role="img" aria-label="花のイメージイラスト"><rect width="360" height="260" rx="24" fill="#F3E6E1"/><g filter="url(#rough)">'
        '<use href="#flower" x="100" y="30" width="160" height="160"/><path d="M0 240h360" stroke="#3B4A3A" stroke-width="3"/></g></svg>')

# 花束の予算シミュレーター（日付に依存しない：選ぶと料金の目安の合計が出る）
YK = [("ミニブーケ", 1100), ("花束（小）", 2200), ("花束（中）", 3300), ("アレンジメント", 4400), ("ラッピング・リボン", 330), ("メッセージカード", 0)]
yoken = sec("hayami", "hayami", h2("ほしい花を選ぶと、<br>料金の目安が出ます。", "数は＋と－で変えられます。") +
  '<div class="hy"><ul class="hyl">' + "".join(f'<li data-p="{p}"><span class="hyn">{n}<small>{(f"{p:,}円" if p else "無料")}（表示例）</small></span><span class="hyc"><button type="button" aria-label="{n}をへらす">−</button><output>0</output><button type="button" aria-label="{n}をふやす">＋</button></span></li>' for n, p in YK) + '</ul>'
  '<div class="hyr" aria-live="polite"><p>料金の目安<b id="hyp">0円</b></p><p>お花の内容<b>ご相談</b></p></div></div>'
  '<p class="note">料金は表示例です（税込）。お花の種類・本数・季節によって変わります。ご予算とご用途をうかがってから、お見積もりをお伝えする想定です。</p>')

C = {'main': '#3B4A3A', 'main2': '#4B5D49', 'paper': '#FBF6F2', 'wood': '#F3E6E1', 'acc': '#C9546B', 'ink': '#232B22', 'gold': '#E8B94A', 'line': '#e6d8d2', 'on': '#FBF6F2', 'sub': '#667064'}
G = dict(
 place=place, title_genre="花店", description="板橋区・坂下の花店「101 ポルク花店」のご案内（営業用サンプル）。花束・アレンジメント・ギフトのイメージを掲載しています。",
 fonts_href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700;900&family=BIZ+UDPGothic:wght@400;700&display=swap",
 font_head='"Zen Maru Gothic",sans-serif', font_body='"BIZ UDPGothic",sans-serif', name_weight=900, colors=C, radius="10px", rv_menu=False,
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs=defs, area_line="板橋区・坂下　花店", name_small="", name_big="101 ポルク花店",
 catch="花束・アレンジメント・ギフト、<br>まずはお気軽にご相談ください。", hero=hero, btn2=("#hayami", "花束の料金の目安"), fixed2=("#hayami", "料金"),
 nav=[("#hayami", "料金", "bag"), ("#menu", "メニュー", "menu"), ("#first", "はじめて", "first"), ("#access", "アクセス", "pin")],
 share_title="101 ポルク花店（板橋区）", schema="Florist",
 sections=[
  scene("こんな時に、<br>ご相談ください。", "", [("贈りもの", "誕生日・記念日<br>お祝いの花束", "#hayami", ICONS["bag"]), ("おうち用", "お部屋に飾る<br>季節の花", "#first", ICONS["talk"]), ("アレンジ", "プレゼント用の<br>フラワーアレンジ", "#menu", ICONS["menu"]), ("お供え", "ご仏前・<br>お墓参りの花", "#access", ICONS["pin"])], style="tile"),
  yoken,
  price_table("花束・アレンジ・そのほか", "すべて税込・表示例です。実際の料金はお店でご確認ください。", [
    ("花束・アレンジ", [("ミニブーケ", "", "1,100円〜"), ("花束（小・中・大）", "", "2,200円〜"), ("フラワーアレンジメント", "", "4,400円〜"), ("季節の切り花（1本）", "", "110円〜")]),
    ("ギフト・そのほか", [("お祝い・開店祝いのスタンド花", "表示例", "要相談"), ("お供えの花", "表示例", "要相談"), ("ラッピング・メッセージカード", "", "330円〜")])],
    note="料金・取り扱いのお花は表示例です。お花の種類・季節によって変わります。"),
  flow("first", "はじめての方へ", "", None, "",
       [("ご相談", "贈る相手・ご用途・ご予算を、お聞かせください。"), ("お花を選ぶ", "店頭の旬のお花から、イメージに合うものをいっしょに選びます。"), ("お見積もり", "仕上げる前に、料金の目安をお伝えします。"), ("お渡し", "ラッピングしてお渡しします。お届けのご相談もどうぞ（表示例）。")]),
  work("お客さまの想いを、<br>花にします。", '<svg viewBox="0 0 340 200" role="img" aria-label="花束をつくるイメージイラスト"><rect width="340" height="200" fill="#F3E6E1"/><g filter="url(#rough)"><rect x="20" y="160" width="300" height="12" fill="#fff" stroke="#3B4A3A" stroke-width="2.5"/><use href="#flower" x="110" y="30" width="120" height="120"/><circle cx="170" cy="78" r="44" fill="none" stroke="#C9546B" stroke-width="3" opacity=".8"/></g></svg>',
       [("聞く", "贈る相手・場面・好みの色を、うかがいます。"), ("選ぶ", "その時期に店頭にある花から、ご予算に合わせてご提案します。"), ("仕上げる", "ご納得いただいてから、束ねてラッピングします。")]),
  greeting("ごあいさつ", ["お花のことなら、", "どんなことでもご相談ください。", "贈りものも、ご自宅用も、", "まずは気軽にお声がけください。"], "店主", "（お名前は表示例）", None, vertical=False),
  space("お店のご案内", '<svg viewBox="0 0 340 200" role="img" aria-label="お店の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#3B4A3A" stroke-width="2"><rect x="8" y="8" width="324" height="170" rx="12"/><rect x="24" y="100" width="200" height="34" rx="6" fill="#F3E6E1"/><path d="M24 40h290" stroke-width="6"/><rect x="250" y="80" width="64" height="80" rx="6"/><path d="M80 178v-12h60v12" stroke="#C9546B"/></g>'
        '<g font-family="BIZ UDPGothic,sans-serif" font-size="12" fill="#232B22"><text x="124" y="122" text-anchor="middle">作業台・レジ</text><text x="170" y="62" text-anchor="middle">切り花の棚</text><text x="282" y="124" text-anchor="middle">鉢もの</text><text x="110" y="158" fill="#C9546B" text-anchor="middle">入口</text></g></svg>',
        [("店頭", "切り花や鉢ものを見ながらご相談いただけます（表示例）。"), ("作業台", "その場で花束やアレンジを仕上げます（表示例）。"), ("ご予約", "人数の多い贈りものは、ご予約をおすすめします（表示例）。")]),
  review(place, ["相談しやすい", "料金が先に分かる", "予算に合わせてくれる"]),
  reserve("ご来店・お花のご予約", "ご来店の日にちと、ご用意するお花の種類を選んでください。", mode="menu", menus=["花束", "アレンジメント", "お供えの花", "お祝い・ギフト"], line_text="お店からのお知らせや、臨時休業のご連絡をお届けします。"),
  news([("お知らせ", "営業日・営業時間のお知らせは、ここに載せます（表示例）。")], "定休日：毎週 火・水・木曜日"),
  faq([("当日、花束はつくってもらえますか？", "お花の在庫やご用意の数によります。お急ぎの場合は、お電話などでご相談ください（表示例）。"), ("予算に合わせてもらえますか？", "ご予算とご用途をうかがって、お花を選びます（表示例）。"), ("配達はできますか？", None),
       ("お供えの花も選べますか？", None), ("カードや電子マネーは使えますか？", None), ("駐車場はありますか？", None)]),
  access(place, "所在地：東京都板橋区坂下1丁目16-12 林荘（Googleマップで道順を確認できます）", "%E6%9D%B1%E4%BA%AC%E9%83%BD%E6%9D%BF%E6%A9%8B%E5%8C%BA%E5%9D%82%E4%B8%8B1%E4%B8%81%E7%9B%AE16-12%20101%20%E3%83%9D%E3%83%AB%E3%82%AF%E8%8A%B1%E5%BA%97", title="営業時間・アクセス"),
 ],
 css="""
.fv .btn.line{color:#fff;border-color:#fff}
.fv h1 .nm{font-size:clamp(36px,11vw,92px);white-space:normal}
.tile a{background:#fff;border:2px solid #F3E6E1}
.hayami{background:#fff}
.hy{background:#F3E6E1;border-radius:16px;padding:14px;margin-top:18px}
.hyl{list-style:none;padding:0;margin:0;display:grid;gap:8px}
.hyl li{display:flex;justify-content:space-between;align-items:center;gap:10px;background:#fff;border-radius:12px;padding:8px 10px 8px 14px}
.hyn{font-weight:700;line-height:1.4}.hyn small{display:block;font-weight:400;color:#667064}
.hyc{display:flex;align-items:center;gap:6px}
.hyc button{width:44px;height:44px;border-radius:50%;border:2px solid #3B4A3A;background:#fff;font:700 20px sans-serif;color:#3B4A3A;cursor:pointer}
.hyc output{min-width:24px;text-align:center;font:800 20px "Zen Maru Gothic",sans-serif}
.hyr{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:12px}
.hyr p{margin:0;background:#3B4A3A;color:#fff;border-radius:12px;padding:10px 12px;font-size:13px}
.hyr b{display:block;font:800 22px "Zen Maru Gothic",sans-serif;color:#fff}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.menu{background:#F3E6E1}
.job{border-top-color:#C9546B}.job b{color:#3B4A3A}
""",
 js="""(function(){const L=[...document.querySelectorAll(".hyl li")];
function u(){let s=0;L.forEach(li=>{s+=+li.querySelector("output").value*+li.dataset.p});document.getElementById("hyp").textContent=s.toLocaleString()+"円"}
L.forEach((li,i)=>{const o=li.querySelector("output");o.value=i===1?1:0;const[b1,b2]=li.querySelectorAll("button");b1.onclick=()=>{o.value=Math.max(0,+o.value-1);u()};b2.onclick=()=>{o.value=+o.value+1;u()}});u();})();""",
)

from sora_conf import add, apply_sora, PX
add("porc", hero=19140920, light_name=True, photos=[17558430, 34990301, 17558430, 34990301, 17558430],
    alt="花店の店頭に並ぶバラの花のイメージ写真", eyebrow="FLORIST — BOUQUET & GIFT", tate="花のある毎日を、気軽に。",
    wm={'scene': 'Welcome', 'hayami': 'Guide', 'menu': 'Menu', 'access': 'Welcome'},
    str=[("相談", "贈る相手を、<br>お聞かせください。", "お祝い・お礼・ご自宅用など、ご用途をうかがいます。<br>お電話・LINEでもどうぞ。", 2, "ラッピングした花束のイメージ写真"),
         ("料金", "料金の目安を、<br>仕上げる前に。", "ご予算に合わせてお花を選びます。<br>実際の金額はお店が決めます（サンプル）。", 3, "ブーケのイメージ写真"),
         ("ラッピング", "贈りものらしく、<br>きれいに包む。", "ラッピングやリボンの色もご相談ください。<br>メッセージカードも添えられます（表示例）。", 4, "包んだ花束のイメージ写真")])
apply_sora(globals(), "porc")

G["kata"] = dict(
 story={"title": "ご相談から、<br>お渡しまでの4つの流れです。", "lead": "ご来店から、お受け取りまでの流れを先にご覧ください。",
        "steps": [("ご来店", "贈る相手・ご用途・ご予算をお聞かせください。"), ("お花選び", "店頭の旬のお花から、いっしょに選びます。"),
                  ("仕上げ", "ご納得いただいてから、束ねてラッピングします。"), ("お渡し", "お花の飾り方・お手入れのコツをお伝えして、お渡しします。")]},
 slider={"title": "花束のイメージ", "lead": "写真はイメージです。横にスワイプできます。",
         "items": [(PX(17558430, 800, 1000), "ペーパーで包んだ白い花束のイメージ写真", "ペーパーで包んだブーケ（表示例）"), (PX(34990301, 800, 1000), "濃い緑のラッピングの花束のイメージ写真", "ギフト用の花束（表示例）"),
                   (PX(19140920, 800, 1000), "花店の店頭に並ぶバラのイメージ写真", "店頭に並ぶ花（表示例）")]},
 anshin={"title": "ご来店の前に", "lead": "仕上げる前に、料金の目安をお伝えします。",
         "tags": ["花束OK", "アレンジOK", "ギフトのご相談OK", "お一人でもOK", "ご予算のご相談OK", "お供えのご相談OK"],
         "rows": [("相談・見積もり", "無料（仕上げる前に料金の目安をお伝えします）"), ("取り扱い", "切り花・花束・アレンジ・鉢もの（表示例）"),
                  ("お支払い", "現金・各種決済（表示例）"), ("営業時間", "月・金・土・日（火・水・木は定休日）。下の「営業時間」をご覧ください"),
                  ("キャンセル規定", "ご予約の変更は、前日までにご連絡ください（表示例）。")],
         "notes": ["お花の種類・季節によって料金が変わります。", "仕上げる前に、お花の内容を一緒に確認します。", "ご予約の花束は、お渡しの目安をお伝えします。"]},
 people={"title": "ご相談をうかがうのは、<br>この人です。", "lead": "わからないことは、正直にお伝えします。",
         "items": [{"ini": "P", "role": "店主", "name": "（表示例）", "stats": [("1", "束", "ずつ、想いを聞きます"), ("3", "つ", "聞く・選ぶ・仕上げる"), ("0", "円", "お見積もり")],
                    "quals": ["花束・アレンジの販売（表示例）"], "msg": "お花のことは、まずお聞かせください。"}]},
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
SUBS = []
