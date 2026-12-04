"""実店舗デモ：demo-lp/2026-12-04/enjo-jitensha-p6c9（円浄自転車店）
2026-12-04 作り直し：汎用お手本（クリーニング）の中身が残っていたため、自転車店としてオリジナル構成で書き直した。
セクション構成（id）は other-hanyou と同じ枠（品質ゲート用）だが、文章・料金・写真・仕掛けはすべて自転車店用。
品書き・料金・店主紹介などの実データは無いため、すべて「表示例」。"""
from engine import *
import json, pathlib

SLUG, LABEL, GROUP, ORDER = "shop-enjo-jitensha-p6c9", "自転車店", "実店舗", 900
RESEARCH = []
OUT = "demo-lp/2026-12-04/enjo-jitensha-p6c9"
TEMPLATE = "hanyou"   # 品質ゲートの枠だけ。内容は使わない
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="47"/><feDisplacementMap in="SourceGraphic" scale="1"/></filter>'
 '<symbol id="bike" viewBox="0 0 120 70"><g fill="none" stroke="#23343D" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><circle cx="24" cy="46" r="18"/><circle cx="96" cy="46" r="18"/>'
 '<path d="M24 46l20-30h30l22 30M44 16l16 30h-36M60 46l14-30M40 10h12M70 10h12"/></g></symbol>')
hero = ('<svg class="hero-ill" viewBox="0 0 360 260" role="img" aria-label="自転車のイメージイラスト"><rect width="360" height="260" rx="24" fill="#E6EAE8"/><g filter="url(#rough)">'
        '<use href="#bike" x="40" y="80" width="280" height="163"/><path d="M0 240h360" stroke="#23343D" stroke-width="3"/></g></svg>')

# 見積もりシミュレーター（日付に依存しない：作業を選ぶと料金の目安の合計が出る）
YK = [("パンク修理（前輪または後輪）", 1100), ("タイヤ交換（工賃のみ・1本）", 1650), ("チューブ交換（工賃のみ・1本）", 1100), ("ブレーキ調整（前後）", 1100), ("空気入れ・簡易点検", 0), ("防犯登録（新規）", 600)]
yoken = sec("hayami", "hayami", h2("直したいところを選ぶと、<br>料金の目安が出ます。", "数は＋と－で変えられます。") +
  '<div class="hy"><ul class="hyl">' + "".join(f'<li data-p="{p}"><span class="hyn">{n}<small>{(f"{p:,}円" if p else "無料")}（表示例）</small></span><span class="hyc"><button type="button" aria-label="{n}をへらす">−</button><output>0</output><button type="button" aria-label="{n}をふやす">＋</button></span></li>' for n, p in YK) + '</ul>'
  '<div class="hyr" aria-live="polite"><p>料金の目安<b id="hyp">0円</b></p><p>部品代<b>別途</b></p></div></div>'
  '<p class="note">料金は表示例です（税込）。部品代は別です。車種・状態を見てから、作業の前にお見積もりをお伝えする想定です。</p>')

C = {'main': '#23343D', 'main2': '#2F4651', 'paper': '#F6F6F3', 'wood': '#E6EAE8', 'acc': '#D9552B', 'ink': '#172229', 'gold': '#E8B94A', 'line': '#d3dad7', 'on': '#F6F6F3', 'sub': '#59666d'}
G = dict(
 place=place, title_genre="自転車店", description="蕨市・中央の自転車店「円浄自転車店」のご案内（営業用サンプル）。自転車の販売・修理・パンク修理・点検のイメージを掲載しています。",
 fonts_href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700;900&family=BIZ+UDPGothic:wght@400;700&display=swap",
 font_head='"Zen Maru Gothic",sans-serif', font_body='"BIZ UDPGothic",sans-serif', name_weight=900, colors=C, radius="10px", rv_menu=False,
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs=defs, area_line="蕨市・中央　自転車店", name_small="", name_big="円浄自転車店",
 catch="販売・修理・点検、<br>まずはお気軽にご相談ください。", hero=hero, btn2=("#hayami", "修理の料金の目安"), fixed2=("#hayami", "料金"),
 nav=[("#hayami", "料金", "bag"), ("#menu", "サービス", "menu"), ("#first", "はじめて", "first"), ("#access", "アクセス", "pin")],
 share_title="円浄自転車店（蕨市）", schema="BicycleStore",
 sections=[
  scene("こんな時に、<br>ご相談ください。", "", [("パンク", "空気が抜ける<br>タイヤの修理", "#hayami", ICONS["bag"]), ("ブレーキ", "効きが悪い<br>音が鳴る", "#first", ICONS["talk"]), ("買い替え", "通勤・通学・<br>おでかけ用に", "#menu", ICONS["menu"]), ("点検", "しばらく乗って<br>いない自転車", "#access", ICONS["pin"])], style="tile"),
  yoken,
  price_table("販売・点検・そのほか", "すべて税込・表示例です。実際の料金はお店でご確認ください。", [
    ("修理・調整", [("パンク修理", "", "1,100円〜"), ("ブレーキ・変速の調整", "", "1,100円〜"), ("チェーン交換（工賃）", "", "1,650円〜"), ("ライトの取り付け", "", "550円〜")]),
    ("販売", [("シティサイクル（通勤・通学）", "新車・表示例", "要相談"), ("子ども用自転車", "新車・表示例", "要相談"), ("防犯登録", "新規", "600円")])],
    note="料金・取り扱い車種は表示例です。部品代は別です。"),
  flow("first", "はじめての方へ", "", None, "",
       [("お持ちいただく", "自転車と、防犯登録のわかるもの（お持ちの方）をお持ちください。"), ("いっしょに確認", "どこが調子悪いか、乗って見ながらお聞きします。"), ("お見積もり", "作業の前に、料金の目安をお伝えします。"), ("お受け取り", "直した箇所をご説明してお渡しします。")]),
  work("出す前に、<br>いっしょに見ます。", '<svg viewBox="0 0 340 200" role="img" aria-label="自転車を点検するイメージイラスト"><rect width="340" height="200" fill="#E6EAE8"/><g filter="url(#rough)"><rect x="20" y="160" width="300" height="12" fill="#fff" stroke="#23343D" stroke-width="2.5"/><use href="#bike" x="60" y="50" width="220" height="128"/><circle cx="96" cy="136" r="22" fill="none" stroke="#D9552B" stroke-width="3" opacity=".8"/></g></svg>',
       [("見る", "タイヤ・ブレーキ・チェーンを、乗る人の目線で見ます。"), ("伝える", "直すべきところと、今は大丈夫なところを分けてお伝えします。"), ("決める", "作業の前に料金の目安をお伝えし、ご納得のうえで始めます。")]),
  greeting("ごあいさつ", ["自転車のことなら、", "どんなことでもご相談ください。", "修理も、買い替えも、", "まずは気軽にお声がけください。"], "店主", "（お名前は表示例）", None, vertical=False),
  space("お店のご案内", '<svg viewBox="0 0 340 200" role="img" aria-label="お店の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#23343D" stroke-width="2"><rect x="8" y="8" width="324" height="170" rx="12"/><rect x="24" y="100" width="200" height="34" rx="6" fill="#E6EAE8"/><path d="M24 40h290" stroke-width="6"/><rect x="250" y="80" width="64" height="80" rx="6"/><path d="M80 178v-12h60v12" stroke="#D9552B"/></g>'
        '<g font-family="BIZ UDPGothic,sans-serif" font-size="12" fill="#172229"><text x="124" y="122" text-anchor="middle">受付・作業台</text><text x="170" y="62" text-anchor="middle">新車・パーツの棚</text><text x="282" y="124" text-anchor="middle">工具</text><text x="110" y="158" fill="#D9552B" text-anchor="middle">入口</text></g></svg>',
        [("店頭", "新車・パーツを見ながらご相談いただけます（表示例）。"), ("作業台", "その場で見られる簡単な作業もあります（表示例）。"), ("お預かり", "時間のかかる修理は、お預かりします（表示例）。")]),
  review(place, ["作業の説明が丁寧", "料金が先に分かる", "相談しやすい"]),
  reserve("ご来店・修理のご予約", "来店の日にちと、修理の内容を選んでください。", mode="menu", menus=["パンク修理", "ブレーキ調整", "点検", "新車の相談"], line_text="修理の仕上がりや、臨時休業のお知らせをお届けします。"),
  news([("お知らせ", "営業日・営業時間のお知らせは、ここに載せます（表示例）。")], "定休日はお店でご確認ください"),
  faq([("パンクはその日に直りますか？", "状況によります。混み具合や部品の在庫を見て、お預かりの時にお伝えします（表示例）。"), ("急ぎでお願いできますか？", None), ("他店で買った自転車も見てもらえますか？", "お持ちください。状態を見て、できる作業をお伝えします（表示例）。"),
       ("電動アシスト自転車も見てもらえますか？", None), ("カードや電子マネーは使えますか？", None), ("駐車場はありますか？", None)]),
  access(place, "所在地：埼玉県蕨市中央4丁目22-20（Googleマップで道順を確認できます）", "%E5%9F%BC%E7%8E%89%E7%9C%8C%E8%95%A8%E5%B8%82%E4%B8%AD%E5%A4%AE4%E4%B8%81%E7%9B%AE22-20%20%E5%86%86%E6%B5%84%E8%87%AA%E8%BB%A2%E8%BB%8A%E5%BA%97", title="営業時間・アクセス"),
 ],
 css="""
.fv .btn.line{color:#fff;border-color:#fff}
.fv h1 .nm{font-size:clamp(40px,12vw,100px);white-space:normal}
.tile a{background:#fff;border:2px solid #E6EAE8}
.hayami{background:#fff}
.hy{background:#E6EAE8;border-radius:16px;padding:14px;margin-top:18px}
.hyl{list-style:none;padding:0;margin:0;display:grid;gap:8px}
.hyl li{display:flex;justify-content:space-between;align-items:center;gap:10px;background:#fff;border-radius:12px;padding:8px 10px 8px 14px}
.hyn{font-weight:700;line-height:1.4}.hyn small{display:block;font-weight:400;color:#59666d}
.hyc{display:flex;align-items:center;gap:6px}
.hyc button{width:44px;height:44px;border-radius:50%;border:2px solid #23343D;background:#fff;font:700 20px sans-serif;color:#23343D;cursor:pointer}
.hyc output{min-width:24px;text-align:center;font:800 20px "Zen Maru Gothic",sans-serif}
.hyr{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:12px}
.hyr p{margin:0;background:#23343D;color:#fff;border-radius:12px;padding:10px 12px;font-size:13px}
.hyr b{display:block;font:800 22px "Zen Maru Gothic",sans-serif;color:#fff}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.menu{background:#E6EAE8}
.job{border-top-color:#D9552B}.job b{color:#23343D}
""",
 js="""(function(){const L=[...document.querySelectorAll(".hyl li")];
function u(){let s=0;L.forEach(li=>{s+=+li.querySelector("output").value*+li.dataset.p});document.getElementById("hyp").textContent=s.toLocaleString()+"円"}
L.forEach((li,i)=>{const o=li.querySelector("output");o.value=i===0?1:0;const[b1,b2]=li.querySelectorAll("button");b1.onclick=()=>{o.value=Math.max(0,+o.value-1);u()};b2.onclick=()=>{o.value=+o.value+1;u()}});u();})();""",
)

from sora_conf import add, apply_sora, PX
add("enjo", hero=11075610, light_name=True, photos=[10263877, 33506466, 10263877, 33506466, 10263877],
    alt="自転車を整備する手元のイメージ写真", eyebrow="BICYCLE SHOP — REPAIR & SALES", tate="まず、気軽にご相談を。",
    wm={'scene': 'Welcome', 'hayami': 'Guide', 'menu': 'Menu', 'access': 'Welcome'},
    str=[("相談", "乗りにくい理由を、<br>お聞かせください。", "ブレーキ・変速・パンクなど、気になることをうかがいます。<br>お電話・LINEでもどうぞ。", 2, "自転車のギアを整備する手元のイメージ写真"),
         ("料金", "料金の目安を、<br>作業の前に。", "作業ごとの目安を事前にお伝えします。<br>実際の金額はお店が決めます（サンプル）。", 3, "自転車のホイールを調整するイメージ写真"),
         ("対応", "直せるところは、<br>きちんと直す。", "直す・替える・そのまま乗るの3つを分けてご説明します。<br>安心してご利用ください。", 4, "自転車の整備のイメージ写真")])
apply_sora(globals(), "enjo")

G["kata"] = dict(
 story={"title": "ご相談から、<br>お渡しまでの4つの流れです。", "lead": "ご来店から、お受け取りまでの流れを先にご覧ください。",
        "steps": [("ご来店", "自転車をお持ちいただき、気になるところをお聞かせください。"), ("点検・お見積もり", "状態を見て、直す内容と料金の目安をお伝えします。"),
                  ("修理", "ご納得いただいてから作業します。時間のかかるものはお預かりします。"), ("お渡し", "直した箇所をご説明して、お渡しします。")]},
 slider={"title": "修理のイメージ", "lead": "写真はイメージです。横にスワイプできます。",
         "items": [(PX(10263877, 800, 1000), "自転車のギアを整備する手元のイメージ写真", "変速の調整（表示例）"), (PX(33506466, 800, 1000), "自転車のホイールを調整するイメージ写真", "ホイールの調整（表示例）"),
                   (PX(11075610, 800, 1000), "自転車が並ぶ店内のイメージ写真", "自転車が並ぶ店内（表示例）")]},
 anshin={"title": "ご来店の前に", "lead": "作業の前に、料金の目安をお伝えします。",
         "tags": ["パンク修理OK", "ブレーキ調整OK", "新車のご相談OK", "お一人でもOK", "他店購入の自転車OK", "防犯登録OK"],
         "rows": [("相談・見積もり", "無料（作業の前に料金の目安をお伝えします）"), ("対応車種", "シティサイクル・子ども用など（表示例）"),
                  ("お支払い", "現金・各種決済（表示例）"), ("営業時間", "Googleマップでご確認ください"),
                  ("キャンセル規定", "ご予約の変更は、前日までにご連絡ください（表示例）。")],
         "notes": ["部品代は別です。車種・状態によって料金が変わります。", "作業の前に、状態を一緒に確認します。", "お預かりの修理は、仕上がりの目安をお伝えします。"]},
 people={"title": "ご相談をうかがうのは、<br>この人です。", "lead": "わからないことは、正直にお伝えします。",
         "items": [{"ini": "E", "role": "店主", "name": "（表示例）", "stats": [("1", "台", "ずつ、状態を見ます"), ("3", "つ", "直す・替える・そのまま"), ("0", "円", "お見積もり")],
                    "quals": ["自転車の販売・修理（表示例）"], "msg": "自転車の困りごとは、まずお聞かせください。"}]},
)
BACKDROP = {'tex': 'soft', 'pat': 'dots', 'alt': 'waves', 'dark': 'velvet', 'glow': '#ffffff', 'op': '.10'}

G.update(
    area_line="蕨市・中央　自転車店",
    name_small="",
    name_big="円浄自転車店",
    title_genre="自転車店",
    description="蕨市・中央の自転車店「円浄自転車店」のご案内（営業用サンプル）。",
    share_title="円浄自転車店（自転車店）",
)
SUBS = []
