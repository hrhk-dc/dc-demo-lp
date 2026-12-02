"""建築・土木／工務店・注文住宅のお手本。架空の会社「森下工務店」
木と和紙の落ち着いた建築系デザイン。施工事例を大きな写真で見せ、性能の説明をタブで、家づくりの流れを時間の線で見せる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "build-koumuten", "工務店・注文住宅・リフォーム", "建築・土木", 10
RESEARCH = ["平成建設", "無垢スタイル建築設計", "のぞみ工作所", "木族の家", "アイム・コラボレーション", "晃栄建設", "四季工房", "ひだまりほーむ",
            "コーミル（工務店HP解説）", "leapy（工務店・設計事務所HP事例30選）", "デジマケの教科書（注文住宅HP事例）", "Acsport construction（工務店HP参考デザイン40選）"]

def UP(pid, w=900, h=675, q=70):
    return f"https://images.unsplash.com/photo-{pid}?auto=format&fit=crop&w={w}&h={h}&q={q}"
def PXI(i, w=900, h=675):
    return f"https://images.pexels.com/photos/{i}/pexels-photo-{i}.jpeg?auto=compress&cs=tinysrgb&fit=crop&w={w}&h={h}"
_U = lambda use, pid, page: {"use": use, "url": UP(pid), "source": "Unsplash", "page": page, "license": "Unsplash License（商用利用可）"}
_P = lambda use, i: {"use": use, "url": PXI(i), "source": "Pexels", "page": f"https://www.pexels.com/photo/{i}/", "license": "Pexels License（商用利用可・クレジット不要）"}
IMAGES = [
 {"use": "トップ", "url": "img/hero-wide.webp, img/hero-tall.webp", "source": "Pexels", "page": "https://www.pexels.com/photo/8830259/", "license": "Pexels License（商用利用可・クレジット不要）"},
 _U("事例：平屋の家", "1704902949428-65e05241291a", "https://unsplash.com/photos/a-room-with-a-table-chairs-and-a-large-window-4CEj-n9CLdc"),
 _U("事例：二世帯の家", "1591825505254-45cf88639e38", "https://unsplash.com/photos/brown-wooden-staircase-near-white-sofa-7Wg_9Dq17_U"),
 _U("事例：キッチン", "1607582544956-a874e6740135", "https://unsplash.com/photos/white-and-brown-wooden-kitchen-cabinet-U74CPDcq5OY"),
 _U("事例：梁をいかした改装", "1715760374522-a609a0c2f65e", "https://unsplash.com/photos/an-empty-room-with-wooden-walls-and-beams-TtTOzMj75kE"),
 _U("事例：天窓", "1632164661434-505c7a17b228", "https://unsplash.com/photos/a-close-up-of-a-wooden-ceiling-with-a-skylight-MKXJ9kGDg-E"),
 _U("素材：木の骨組み", "1630825568715-1a4f9405aeeb", "https://unsplash.com/photos/brown-wooden-frame-on-brown-wooden-floor-bODg35n0vLU"),
 _P("こだわり：骨組み", 8829896), _P("こだわり：職人", 17410734),
]

place = {
 "name": "森下工務店", "name_kana": "もりしたこうむてん", "category": "工務店", "genre": "建築・土木/工務店",
 "address": "茨城県つくば市研究学園0-0-0（テスト用の架空の会社）", "area": "つくば・研究学園",
 "phone": "029-000-0000", "phone_digits": "0290000000",
 "hours": [{"day": d, "text": "定休日" if d == "水" else ("9:00〜17:00" if d == "日" else "9:00〜18:00")} for d in "月火水木金土日"],
 "closed_days": "水曜日", "rating": 4.7, "review_count": 52,
 "review_points": ["打ち合わせで何度も図面を書き直してくれたという声", "引き渡し後の点検にも来てくれるという声", "小さな修理でもすぐ来てくれたという声"],
 "price_level": None, "website": None,
 "google_maps_url": "https://www.google.com/maps/search/?api=1&query=%E7%A0%94%E7%A9%B6%E5%AD%A6%E5%9C%92%E9%A7%85",
 "business_status": "OPERATIONAL", "sources": ["test_fixture"], "notes": "お手本用の架空の会社。社名・住所・電話・事例・金額はすべて架空",
}


def _img(src, alt, w=900, h=675):
    return f'<img src="{src}" alt="{alt}" width="{w}" height="{h}" loading="lazy" decoding="async">'

defs = ('<symbol id="x" viewBox="0 0 1 1"/>')
hero = ""

CASES = [("shin", "新築", "光の入る平屋の家", "つくば市", "延床 28坪", "5か月", "2,800万円台", UP("1704902949428-65e05241291a"), "大きな窓のあるダイニングのイメージ写真"),
         ("shin", "新築", "階段のある二世帯の家", "土浦市", "延床 42坪", "6か月", "3,900万円台", UP("1591825505254-45cf88639e38"), "木の階段のあるリビングのイメージ写真"),
         ("reform", "リフォーム", "キッチンの入れ替え", "つくば市", "築28年", "2週間", "180万円", UP("1607582544956-a874e6740135"), "木目のキッチンのイメージ写真"),
         ("reform", "リフォーム", "梁をいかした改装", "牛久市", "築40年", "2か月", "650万円", UP("1715760374522-a609a0c2f65e"), "木の壁と梁のある部屋のイメージ写真"),
         ("small", "小さな工事", "天窓の取り付け", "つくば市", "築15年", "3日", "58万円", UP("1632164661434-505c7a17b228"), "木の天井と天窓のイメージ写真")]
jirei = sec("jirei", "works", h2("施工事例", "工事の種類で絞り込めます。地域・広さ・工期・費用の目安も一緒に。", "WORKS") +
  '<div class="ftabs" role="group" aria-label="工事の種類で絞り込む">' + "".join(f'<button type="button" aria-pressed="{"true" if k=="all" else "false"}" data-f="{k}">{n}</button>' for k, n in [("all", "すべて"), ("shin", "新築"), ("reform", "リフォーム"), ("small", "小さな工事")]) + '</div><p class="fcount" id="fcount" role="status"></p>'
  '<div class="cwrap"><button type="button" class="cnav prev" aria-label="前の事例へ">‹</button><div class="cases" tabindex="0" role="region" aria-label="施工事例（横にスライドできます）">' + "".join(f'<article class="case" data-k="{k}"><figure>{_img(src, alt)}<span class="ck">{kn}</span></figure><div class="cb"><h3>{t}</h3><dl><div><dt>地域</dt><dd>{a}</dd></div><div><dt>規模</dt><dd>{s}</dd></div><div><dt>工期</dt><dd>{w}</dd></div><div><dt>費用</dt><dd>{p}</dd></div></dl></div></article>' for k, kn, t, a, s, w, p, src, alt in CASES) + '</div><button type="button" class="cnav next" aria-label="次の事例へ">›</button></div><p class="swhint" aria-hidden="true">← 横にスワイプして事例を見られます →</p>' +
  '<p class="cap">※写真はイメージです。</p><p class="note">事例と金額は表示例です。ご契約後、実際の写真と内容に差し替えます。「地域・広さ・工期・費用」をそろえて載せると、お客様が自分の条件に近い例を探しやすくなります。</p>')

# 性能・素材のタブ
_wall = ('<svg viewBox="0 0 320 190" role="img" aria-label="壁の断面（外壁材・通気層・断熱材・柱・内装）のイメージ図"><rect width="320" height="190" fill="#F3EEE4"/>'
  '<rect x="30" y="30" width="34" height="130" fill="#8A7A66"/><rect x="64" y="30" width="22" height="130" fill="#C9D3C4"/><rect x="86" y="30" width="96" height="130" fill="#E9D9A8"/><rect x="86" y="30" width="96" height="130" fill="none" stroke="#B8996B" stroke-dasharray="3 5"/><rect x="182" y="30" width="14" height="130" fill="#D8C9AC"/><rect x="196" y="30" width="26" height="130" fill="#EFE7D6" stroke="#B8996B"/>'
  '<g font-size="11" fill="#2A2520" font-family="Zen Kaku Gothic New,sans-serif"><text x="47" y="22" text-anchor="middle">外壁材</text><text x="75" y="178" text-anchor="middle">通気層</text><text x="134" y="22" text-anchor="middle">断熱材（柱の間）</text><text x="189" y="178" text-anchor="middle">合板</text><text x="209" y="22" text-anchor="middle">内装</text></g>'
  '<path d="M250 95h-26" stroke="#8A5A33" stroke-width="2"/><text x="254" y="92" font-size="11" fill="#8A5A33" font-family="Zen Kaku Gothic New,sans-serif">室内</text><text x="254" y="106" font-size="11" fill="#8A5A33" font-family="Zen Kaku Gothic New,sans-serif">あたたかい</text></svg>')
_frame = ('<svg viewBox="0 0 320 190" role="img" aria-label="柱・梁・筋かいで組んだ骨組みのイメージ図"><rect width="320" height="190" fill="#F3EEE4"/>'
  '<g stroke="#8A5A33" stroke-width="9" fill="none" stroke-linecap="square"><path d="M50 160V40h220v120M50 100h220M160 40v120"/></g><g stroke="#B8996B" stroke-width="6"><path d="M54 156L156 104M164 96L266 44"/></g>'
  '<path d="M30 168h260" stroke="#2A2520" stroke-width="3"/><text x="160" y="186" text-anchor="middle" font-size="11" fill="#2A2520" font-family="Zen Kaku Gothic New,sans-serif">土台と基礎</text></svg>')
SPEC = [("dan", "断熱", "冬のあたたかさと、夏の涼しさ", "壁・床・天井をすき間なく包みます。断熱材の種類と厚みは、地域の気候とご予算に合わせて一緒に決めます。", ["UA値（家の断熱性能を表す数値）は、プランごとに計算してお渡しします", "施工中の断熱材は、写真に残してお見せします"], _wall),
        ("tai", "耐震", "地震に備える骨組み", "柱・梁・筋かい・基礎を、建物の形に合わせて計画します。耐震等級や構造計算の方法は、お選びの工法に合わせて説明します。", ["耐震等級の目安は、計画の段階で書面にしてご説明します", "リフォームでは、先に現状を調べてから補強をご提案します"], _frame),
        ("so", "素材", "地元の木と、長く使える仕上げ", "柱や梁は、できるだけ地元の製材所から仕入れた木を使います。床や壁は、手ざわりと手入れのしやすさで一緒に選びます。", ["無垢材と集成材は、場所に合わせて使い分けます", "サンプルを手に取って選べます"], '<img src="' + UP("1630825568715-1a4f9405aeeb", 640, 400) + '" alt="木の骨組みと床のイメージ写真" width="640" height="400" loading="lazy" decoding="async">')]
spec = sec("spec", "work", h2("見えないところを、<br>ていねいに。", "性能と素材のこだわりを、3つに分けてご説明します。", "QUALITY") +
  '<div class="stabs" role="tablist" aria-label="こだわりの種類">' + "".join(f'<button type="button" role="tab" id="t-{k}" aria-controls="p-{k}" aria-selected="{"true" if i==0 else "false"}">{n}</button>' for i, (k, n, *_r) in enumerate(SPEC)) + '</div>' +
  "".join(f'<div class="spanel" role="tabpanel" id="p-{k}" aria-labelledby="t-{k}"{"" if i==0 else " hidden"}><div class="sfig">{fig}</div><div class="stx"><h3>{ti}</h3><p>{tx}</p><ul>{"".join(f"<li>{x}</li>" for x in li)}</ul></div></div>' for i, (k, n, ti, tx, li, fig) in enumerate(SPEC)) +
  '<p class="cap">※図と写真はイメージです。内容は、会社の実際の工法・保証に合わせて書き直します。</p>')

STEPS = [("ご相談", "1か月目", "土地や予算、今の暮らしの困りごとを伺います。無料でお受けします。"), ("プランとお見積もり", "2〜3か月目", "間取りと内訳つきの見積もりを出します。納得いただけるまで書き直します。"),
         ("ご契約", "3〜4か月目", "内容と工程表を確認してご契約。仕様はこの時点で書面にします。"), ("着工", "4〜5か月目", "地鎮祭・基礎工事から。現場はいつでもご覧いただけます。"),
         ("お引き渡し", "8か月目ごろ", "検査をして、鍵をお渡しします。"), ("点検", "1年・5年・10年", "引き渡し後も、点検にうかがいます。")]
flowsec = sec("demae", "flow", h2("家づくりの流れ", "はじめてのご相談から、お引き渡しまで。おおよそ8か月〜1年です（目安）。", "FLOW") +
  '<ol class="tl">' + "".join(f'<li><span class="tm">{m}</span><div><b>{a}</b><p>{b}</p></div></li>' for a, m, b in STEPS) + '</ol>' +
  '<p class="cap">期間は目安です。土地の状況や工法で変わります。</p>')

area_svg = ('<svg viewBox="0 0 340 240" role="img" aria-label="会社を中心にした対応エリアの地図のイメージ図" class="plan"><rect width="340" height="240" fill="#F3EEE4"/>'
            '<circle cx="170" cy="120" r="104" fill="#8A5A33" opacity=".07" stroke="#8A5A33" stroke-dasharray="6 6"/><circle cx="170" cy="120" r="56" fill="#8A5A33" opacity=".1"/>'
            '<path d="M20 60q80 30 150 20t150 40M60 220q40-60 110-100t120-90" stroke="#B8996B" stroke-width="3" fill="none"/>'
            '<g font-family="Zen Kaku Gothic New,sans-serif" font-size="13" fill="#2A2520"><circle cx="170" cy="120" r="8" fill="#8A5A33"/><text x="170" y="146" text-anchor="middle" font-weight="700">森下工務店</text>'
            '<text x="110" y="70">土浦市</text><text x="230" y="90">牛久市</text><text x="80" y="180">つくばみらい市</text><text x="232" y="190">阿見町</text><text x="150" y="40">石岡市</text></g>'
            '<text x="330" y="232" text-anchor="end" font-size="11" fill="#8A5A33" font-family="Zen Kaku Gothic New,sans-serif">会社から車で30分圏内</text></svg>')

# ---- 第2ラウンド：簡易診断・標準仕様・つくる人 ----
_ic = lambda d: f'<svg viewBox="0 0 26 26" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6">{d}</svg>'
SPECS = [("構造", '<path d="M4 22V8l9-5 9 5v14M4 13h18M13 3v19"/>', "柱・梁は、地元の木を中心に計画します。"), ("断熱", '<path d="M4 4h18v18H4zM9 4v18M15 4v18"/>', "壁・床・天井を、すき間なく包む考え方です。"),
         ("窓", '<path d="M4 3h18v20H4zM13 3v20M4 13h18"/>', "方角と暮らし方に合わせて、大きさと位置を決めます。"), ("内装", '<path d="M3 22h20M6 22V9l7-5 7 5v13M10 22v-7h6v7"/>', "床・壁・建具の素材を、サンプルを見て選べます。"),
         ("水まわり", '<path d="M13 3C9 9 6 12 6 16a7 7 0 0 0 14 0c0-4-3-7-7-13z"/>', "キッチン・浴室は、使い方を伺ってから提案します。"), ("保証", '<path d="M13 3l9 4v6c0 5-4 8-9 10-5-2-9-5-9-10V7z"/>', "引き渡し後は、点検にうかがう想定です。")]
specs = sec("stdspec", "standard", h2("標準仕様", "家づくりの基本になる6つの項目です。選べる範囲は、ご相談の中でご説明します。", "STANDARD") +
  '<ul class="sgrid">' + "".join(f'<li><span class="sic">{_ic(d)}</span><b>{n}</b><p>{t}</p></li>' for n, d, t in SPECS) + '</ul>' +
  '<p class="note">内容は表示例です。性能の数値は載せていません。ご契約時に、会社の実際の標準仕様に書き直します。</p>')
PEOPLE = [("森", "代表・大工", "木の仕事ひと筋", "現場の確認と、最初のご相談を担当します。", "手すり一本でも、同じようにお話を伺います。"), ("下", "棟梁", "現場の責任者", "工事の進み方と、仕上がりを担当します。", "現場はいつでもご覧いただけます。"), ("田", "設計担当", "間取りとプラン", "間取りのご提案と、お見積もりを担当します。", "納得いただけるまで、描き直します。")]
people = sec("people", "people", h2("つくる人", "ご相談から引き渡しまで、顔の見えるメンバーでご案内します。", "MEMBERS") +
  '<ul class="pgrid">' + "".join(f'<li><span class="wood" aria-hidden="true">{c}</span><div><small>{r}</small><b>{t}</b><p>{d}</p><q>{q}</q></div></li>' for c, r, t, d, q in PEOPLE) + '</ul>' +
  '<p class="note">名前・役割・ひとことは表示例です。実際のメンバーに書き直します。</p>')
_Q = [("いつごろ建てたい（直したい）ですか？", ["1年以内", "2〜3年のうち", "まだ決めていない"]), ("いまの家の悩みは？", ["寒い・暑い", "古くなってきた", "狭い・使いにくい"]), ("気になることは？", ["間取りと暮らしやすさ", "素材・木の家", "進め方・費用の考え方"])]
diag = sec("diag", "diag", h2("家づくり相談の簡易診断", "3つの質問に答えると、おすすめの相談の入り口をお知らせします。", "CHECK") +
  '<form class="dg" onsubmit="return false">' + "".join(f'<fieldset><legend>Q{i+1}　{q}</legend><div class="opts">' + "".join(f'<label><input type="radio" name="q{i}" value="{j}"><span>{o}</span></label>' for j, o in enumerate(opts)) + '</div></fieldset>' for i, (q, opts) in enumerate(_Q)) +
  '<div class="dgres" id="dgres" role="status" aria-live="polite">3つ選ぶと、結果が表示されます。</div></form>' +
  '<p class="note">簡単な目安です。診断で金額や性能は決まりません。</p>')

def band(pid, alt, cap):
    return f'<div class="band" aria-hidden="false"><img src="{UP(pid, 1600, 560)}" alt="{alt}" width="1600" height="560" loading="lazy" decoding="async"><span>{cap}</span></div>'
B1 = band("1777613359399-d13a513aa571", "木のルーバー壁の明るい室内のイメージ写真", "木のぬくもりを、暮らしの真ん中に。")
B2 = band("1709746837880-f96b4f588ce5", "木の床のリビングのイメージ写真", "素材は、手に取って選べます。")
B3 = band("1777740718372-75b8d23d3cc0", "光が差す木の廊下のイメージ写真", "建てたあとも、同じ町で。")
IMAGES += [_U("写真帯1", "1777613359399-d13a513aa571", "https://unsplash.com/photos/modern-interior-with-wooden-slatted-walls-and-seating-areas-Vh-PU2TLZHE"),
 _U("写真帯2", "1709746837880-f96b4f588ce5", "https://unsplash.com/photos/a-living-room-filled-with-furniture-and-a-wooden-floor-4Qfr0FF_2m0"),
 _U("写真帯3", "1777740718372-75b8d23d3cc0", "https://unsplash.com/photos/sunlight-streams-down-a-wooden-hallway-in-an-old-building-4jAhqZRzsVI")]

def price_tabs(title, lead, groups, note, tag=None):
    """工事の種類ごとのタブで切り替える費用の目安（engine の price_table と同じ表の形・クラスを使う）"""
    tabs = "".join(f'<button type="button" role="tab" id="pt-{i}" aria-controls="pp-{i}" aria-selected="{"true" if i == 0 else "false"}"{"" if i == 0 else " tabindex=\"-1\""}>{g}</button>' for i, (g, _) in enumerate(groups))
    panels = "".join(f'<div class="pgroup" role="tabpanel" id="pp-{i}" aria-labelledby="pt-{i}"{"" if i == 0 else " hidden"}><h3>{g}の費用の目安</h3><table class="ptable">' + "".join(
        f'<tr><th>{m}</th><td class="tm">{tm}</td><td class="pp">{pr}</td></tr>' for m, tm, pr in rows) + '</table></div>' for i, (g, rows) in enumerate(groups))
    return sec("menu", "menu", h2(title, lead, tag) + f'<div class="ptabs" role="tablist" aria-label="工事の種類">{tabs}</div><div class="pgroups">{panels}</div><p class="cap">{note}</p>')

C = dict(main="#2B2A26", main2="#38352F", paper="#F3EEE4", wood="#E9E0CF", acc="#8A5A33", ink="#2A2520", gold="#B8996B", line="#D9CEB9", on="#F3EEE4", sub="#6B6254")
G = dict(
 place=place, title_genre="工務店・注文住宅・リフォーム", description="つくば市の工務店「森下工務店」。地元の木で建てる注文住宅から、水まわりのリフォーム、手すり一本の小さな工事まで。",
 fonts_href="", font_head='"Shippori Mincho",serif', font_body='"Zen Kaku Gothic New",sans-serif', name_weight=700, colors=C, radius="2px", rv_menu=True,
 tex=dict(paper="none", wood="none", main="none", alt="none"), defs=defs,
 area_line="つくば・土浦・牛久の工務店", name_small="地元の木で建てる家", name_big="森下工務店", hero=hero, hero_alt="木造住宅の骨組みのイメージ写真",
 hero_cap="※写真はイメージです。", est="Since 1978（表示例）",
 catch="地元の木で建てる注文住宅から、<br>手すり一本の小さな工事まで。", btn2=("#reserve", "無料相談・見学会"), fixed2=("#reserve", "相談予約"),
 nav=[("#works", "施工事例", "house"), ("#flow", "流れ", "first"), ("#reserve", "相談・見学会", "cal"), ("#access", "会社案内", "pin")],
 share_title="森下工務店（つくばの工務店）", schema="HomeAndConstructionBusiness",
 sections=[
  scene("どんなことを<br>お考えですか。", "大きな工事も、小さな修理も、まずはご相談ください。", [("家を建てる", "注文住宅<br>平屋・二世帯", "#works", ICONS["house"]), ("直したい", "キッチン<br>浴室・外壁", "#works", ICONS["menu"]), ("小さな工事", "手すり・段差<br>網戸・建具", "#works", ICONS["seat"]), ("まず話を聞きたい", "無料相談<br>見学会・資料請求", "#reserve", ICONS["talk"])], style="tile"),
  jirei,
  B1,
  price_tabs("工事の種類と費用の目安", "建物の状態で変わります。現地を見てから、内訳つきのお見積もりを出します。", [
    ("新築", [("注文住宅（木造2階建て）", "5〜6か月", "お問い合わせ"), ("平屋", "4〜5か月", "お問い合わせ")]),
    ("リフォーム", [("キッチンの入れ替え", "1〜2週間", "80万円〜"), ("浴室（ユニットバス）", "1週間", "100万円〜"), ("外壁の塗り替え", "2〜3週間", "120万円〜")]),
    ("小さな工事", [("手すりの取り付け", "半日", "2万円〜"), ("網戸・障子の張り替え", "1日", "3,000円〜")])],
    note="金額は表示例です（税込）。ご契約時に、会社の実際の目安を確認して記入します。", tag="PRICE"),
  spec,
  specs,
  diag,
  flowsec,
  B2,
  people,
  greeting("ごあいさつ", ["父が大工として始めた工務店を、二代目として継いでいます。", "建てたあとも、同じ町で顔を合わせる仕事です。", "大きな家でも、手すり一本でも、", "同じように話を聞くところから始めます。"], "代表", "森下工務店", None, vertical=False),
  B3,
  review(place, ["打ち合わせが丁寧", "建てたあとも安心", "小さな修理も"]),
  reserve("無料相談・見学会の予約", "日にち・内容・時間を選ぶだけ。定休日は選べないようになっています。資料請求もこちらから。", mode="menu", menus=["家づくりの相談", "リフォームの相談", "完成見学会", "資料請求", "小さな工事の相談"], line_text="見学会の日程や、施工事例の更新をお知らせ。"),
  news([("11月23日", "牛久市で平屋の完成見学会を行います（表示例）。"), ("11月10日", "年末の小さな修理の受付をはじめました（表示例）。"), ("11月01日", "施工事例に「二世帯の家」を追加しました（表示例）。")], "定休日（毎週水曜）"),
  faq([("見積もりは無料ですか？", "はい、現地調査とお見積もりは無料でお受けします。"), ("小さな工事だけでも頼めますか？", "はい、手すり一本から承ります。"), ("対応エリアはどこまでですか？", "会社から車で30分圏内です。"),
       ("住宅ローンの相談もできますか？", None), ("土地探しから相談できますか？", None), ("保証やアフター点検の内容は？", None), ("工事中の近所へのあいさつはしてもらえますか？", None)]),
  access(place, "つくばエクスプレス 研究学園駅から車で5分", "%E7%A0%94%E7%A9%B6%E5%AD%A6%E5%9C%92%E9%A7%85", title="会社案内・アクセス"),
 ],
 css="""
:root{--main:#2B2A26;--main2:#38352F;--paper:#F3EEE4;--wood:#E9E0CF;--acc:#8A5A33;--ink:#2A2520;--gold:#B8996B;--line:#D9CEB9;--on:#F3EEE4;--sub:#6B6254;--r:2px;--card:#FBF8F2;--sh:none}
body{font-family:"Zen Kaku Gothic New",sans-serif;line-height:1.95;letter-spacing:.05em;background:var(--paper)}
h1,h2,h3,.fv .catch,.nm,.pr,.tile b,.info .tel,footer b,.aisatsu .yoko,.score .n{font-family:"Shippori Mincho",serif}
section{padding:96px 0}
h2{font-weight:700;letter-spacing:.08em}
.tag{border:0;border-radius:0;padding:0;font-family:"Zen Kaku Gothic New",sans-serif;letter-spacing:.4em;font-size:11px;display:flex;align-items:center;gap:12px;color:var(--acc)}
.tag::after{content:"";width:48px;height:1px;background:var(--acc)}
.btn,.alinks a,.alinks button,.lbtn,#rv-go{border-radius:2px}
.fv-photo{min-height:min(94svh,820px)}
.fv-photo::after{background:linear-gradient(180deg,rgba(30,24,16,.1) 0%,rgba(30,24,16,.15) 35%,rgba(30,24,16,.78) 100%)}
.fv-photo .wrap{padding-bottom:36px;text-shadow:0 1px 16px rgba(20,14,8,.5)}
.fv h1 small{font-family:"Zen Kaku Gothic New",sans-serif;font-size:13px;font-weight:500;letter-spacing:.5em}
.fv .area{letter-spacing:.4em}
.fv h1 .nm{font-weight:700;letter-spacing:.1em}
.fv .catch{font-size:clamp(17px,4.6vw,22px);line-height:1.9;font-weight:500}
.fv-photo .est{border:0;border-top:1px solid rgba(255,255,255,.6);border-radius:0;background:none;color:#fff;padding:8px 0 0;letter-spacing:.3em;font-size:11px;margin:0 0 4px}
.status{border-radius:2px;background:rgba(20,14,8,.35);backdrop-filter:blur(4px);border-color:rgba(255,255,255,.35)}
.btn.acc{background:#F3EEE4;color:#2B2A26}
.pnav{background:var(--card);border-bottom:1px solid var(--line)}
.pnav svg{color:var(--acc)}
.tile a{border:1px solid var(--line);border-radius:2px;box-shadow:none;background:var(--card)}
.tile svg{color:var(--acc)}
.works{background:var(--paper)}
.ftabs{display:flex;flex-wrap:wrap;gap:8px;margin-top:24px}
.ftabs button{min-height:44px;padding:0 20px;border:1px solid var(--ink);border-radius:2px;background:none;font:inherit;font-weight:500;cursor:pointer;color:var(--ink);letter-spacing:.1em}
.ftabs button[aria-pressed="true"]{background:var(--ink);color:var(--paper)}
.fcount{font-size:13px;color:var(--sub);margin-top:12px}
.cases{display:grid;grid-template-columns:1fr;gap:36px 24px;margin-top:20px}
.case{border:0;background:none;padding:0}
.case[hidden]{display:none}
.case figure{position:relative;overflow:hidden;background:var(--wood)}
.case figure img{display:block;width:100%;aspect-ratio:4/3;object-fit:cover;transition:transform .8s cubic-bezier(.2,.7,.2,1)}
.case:hover figure img{transform:scale(1.04)}
.ck{position:absolute;left:0;top:16px;background:var(--paper);color:var(--ink);font-size:12px;font-weight:700;letter-spacing:.2em;padding:3px 14px 3px 12px}
.cb{padding-top:14px}
.case h3{font-size:21px;font-weight:700;letter-spacing:.06em;line-height:1.5}
.case dl{display:grid;grid-template-columns:1fr 1fr;gap:0 16px;margin-top:10px;border-top:1px solid var(--line)}
.case dl div{display:flex;gap:10px;border-bottom:1px solid var(--line);padding:6px 0;font-size:14px}
.case dt{color:var(--sub);flex:0 0 2.8em}
.case dd{font-weight:700}
.note{font-size:13px;color:var(--sub);margin-top:14px;max-width:40em}
.menu{background:var(--wood)}
.pgroup h3{border-left:0;border-top:2px solid var(--acc);padding:10px 0 0}
.spec{background:var(--wood)}
.stabs{display:flex;gap:0;margin-top:28px;border-bottom:1px solid var(--ink)}
.stabs button{flex:1;min-height:52px;border:0;background:none;font:inherit;font-weight:700;letter-spacing:.3em;cursor:pointer;color:var(--sub);border-bottom:3px solid transparent;margin-bottom:-1px}
.stabs button[aria-selected="true"]{color:var(--ink);border-bottom-color:var(--acc)}
.spanel{display:grid;gap:20px;margin-top:28px}
.spanel[hidden]{display:none}
.sfig svg,.sfig img{display:block;width:100%;height:auto;aspect-ratio:16/10;object-fit:cover;background:var(--paper)}
.stx h3{font-size:22px;letter-spacing:.06em}
.stx p{margin-top:8px}
.stx ul{list-style:none;margin-top:14px}
.stx li{position:relative;padding:8px 0 8px 22px;border-top:1px solid var(--line);font-size:14px}
.stx li::before{content:"";position:absolute;left:2px;top:18px;width:10px;height:1px;background:var(--acc)}
.demae{background:var(--paper)}
.tl{list-style:none;margin-top:36px;position:relative;padding-left:0}
.tl::before{content:"";position:absolute;left:6px;top:8px;bottom:8px;width:1px;background:var(--gold)}
.tl li{position:relative;padding:0 0 30px 34px;display:grid;gap:2px}
.tl li::before{content:"";position:absolute;left:0;top:9px;width:13px;height:13px;border:1px solid var(--acc);background:var(--paper);transform:rotate(45deg);border-radius:0}
.tl li:last-child{padding-bottom:0}
.tl .tm{font-size:12px;letter-spacing:.25em;color:var(--acc);font-weight:700}
.tl b{font-family:"Shippori Mincho",serif;font-size:20px;letter-spacing:.06em}
.tl p{font-size:14px;color:var(--sub)}
.aisatsu{background:var(--main)!important}
.seats{background:var(--paper)}
.plan{border-radius:2px}
.rep{background:var(--main2)!important}
.rv{background:var(--wood)}
.rv-box,.line-box,.cal{border-radius:2px;box-shadow:none}
.chips button{border-radius:2px}
.cnt button{border-radius:2px}
.faq details{border-radius:2px}
.job,.flow li{border-radius:2px;box-shadow:none}
.map{border-radius:2px}
.fixed{background:var(--main)}
.fixed a.tel{background:var(--acc)}
@media(min-width:760px){.cases{grid-template-columns:repeat(2,1fr)}.spanel{grid-template-columns:1.1fr 1fr;gap:40px;align-items:center}.tl{max-width:640px}.fv-photo .wrap{padding-bottom:64px}}
@media(min-width:1000px){.cases{grid-template-columns:repeat(3,1fr)}.cases .case:nth-child(1){grid-column:span 2}.cases .case:nth-child(1) figure img{aspect-ratio:16/10}}
.sgrid,.pgrid{list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:28px}
.sgrid li{background:var(--card);border:1px solid var(--line);padding:16px 14px}
.sic svg{width:30px;height:30px;color:var(--acc)}
.sgrid b{display:block;font-family:"Shippori Mincho",serif;font-size:18px;margin-top:6px}
.sgrid p{font-size:13px;line-height:1.7;color:var(--sub);margin-top:4px}
.stdspec{background:var(--paper)}.people{background:var(--wood)}
.pgrid{grid-template-columns:1fr}
.pgrid li{display:grid;grid-template-columns:72px minmax(0,1fr);gap:16px;background:var(--card);border:1px solid var(--line);padding:16px;align-items:start}
.wood{width:72px;height:72px;border-radius:50%;display:grid;place-items:center;font-family:"Shippori Mincho",serif;font-size:30px;font-weight:700;color:#F3EEE4;background:repeating-linear-gradient(8deg,#9a6a3f 0 6px,#8a5a33 6px 11px,#a47548 11px 15px)}
.pgrid small{font-size:12px;letter-spacing:.2em;color:var(--acc);font-weight:700}
.pgrid b{display:block;font-family:"Shippori Mincho",serif;font-size:18px}
.pgrid p{font-size:14px;color:var(--sub)}.pgrid q{display:block;font-size:14px;margin-top:6px;quotes:"「" "」"}
.diag{background:var(--wood)}
.dg{margin-top:24px;display:grid;gap:18px;max-width:640px}
.dg fieldset{border:0;min-width:0}
.dg legend{font-weight:700;margin-bottom:8px}
.opts{display:flex;flex-wrap:wrap;gap:8px}
.opts label{cursor:pointer}.opts input{position:absolute;opacity:0;width:1px;height:1px}
.opts span{display:inline-flex;align-items:center;min-height:48px;padding:0 16px;border:1px solid var(--ink);background:var(--card)}
.opts input:checked+span{background:var(--ink);color:var(--paper)}
.opts input:focus-visible+span{outline:3px solid var(--acc);outline-offset:2px}
.dgres{background:var(--card);border:1px solid var(--line);padding:18px;color:var(--sub)}
.dgres b{display:block;font-family:"Shippori Mincho",serif;font-size:20px;color:var(--ink)}
.dgres a{display:inline-flex;min-height:48px;align-items:center;margin-top:10px;padding:0 20px;background:var(--acc);color:#fff;text-decoration:none;font-weight:700}
@media(min-width:760px){.sgrid{grid-template-columns:repeat(3,1fr)}.pgrid{grid-template-columns:repeat(3,1fr)}}
@media(max-width:380px){.sgrid{grid-template-columns:1fr}}
section{padding:76px 0}
body{background:var(--paper) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.8' numOctaves='2'/%3E%3CfeColorMatrix values='0 0 0 0 .5 0 0 0 0 .38 0 0 0 0 .22 0 0 0 .07 0'/%3E%3C/filter%3E%3Crect width='160' height='160' filter='url(%23n)'/%3E%3C/svg%3E")}
.works,.news,.faq{background:var(--card) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.8' numOctaves='2'/%3E%3CfeColorMatrix values='0 0 0 0 .5 0 0 0 0 .38 0 0 0 0 .22 0 0 0 .07 0'/%3E%3C/filter%3E%3Crect width='160' height='160' filter='url(%23n)'/%3E%3C/svg%3E")}
.scene{background:var(--paper) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.8' numOctaves='2'/%3E%3CfeColorMatrix values='0 0 0 0 .5 0 0 0 0 .38 0 0 0 0 .22 0 0 0 .07 0'/%3E%3C/filter%3E%3Crect width='160' height='160' filter='url(%23n)'/%3E%3C/svg%3E")}
.spec,.people{background:var(--wood) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.8' numOctaves='2'/%3E%3CfeColorMatrix values='0 0 0 0 .5 0 0 0 0 .38 0 0 0 0 .22 0 0 0 .07 0'/%3E%3C/filter%3E%3Crect width='160' height='160' filter='url(%23n)'/%3E%3C/svg%3E")}
.stdspec,.demae{background:var(--paper) linear-gradient(rgba(138,90,51,.09) 1px,transparent 1px) 0 0/32px 32px,linear-gradient(90deg,rgba(138,90,51,.09) 1px,transparent 1px) 0 0/32px 32px}
.diag{background:var(--wood) repeating-linear-gradient(90deg,rgba(138,90,51,.05) 0 2px,transparent 2px 14px)}
.band{position:relative;height:clamp(140px,26vw,300px);overflow:hidden}
.band img{width:100%;height:100%;object-fit:cover;display:block}
.band::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(30,24,16,.55),rgba(30,24,16,.05) 70%);pointer-events:none}
.band span{position:absolute;left:20px;bottom:18px;z-index:1;color:#fff;font-family:"Shippori Mincho",serif;font-size:clamp(16px,4.4vw,26px);letter-spacing:.12em;text-shadow:0 1px 10px rgba(0,0,0,.5)}
.works h2::before,.spec h2::before,.stdspec h2::before{content:"";display:block;width:120px;height:9px;margin-bottom:14px;border:solid var(--acc);border-width:0 1px;background:linear-gradient(var(--acc),var(--acc)) center/100% 1px no-repeat;opacity:.55}
@media(min-width:760px){.band span{left:max(20px,calc((100vw - 1080px)/2 + 20px))}}

/* 第4ラウンド：全セクションに見える背景・余白圧縮・見出し番号 */
body{counter-reset:sec}
section{padding:40px 0!important;counter-increment:sec}
@media(min-width:760px){section{padding:56px 0!important}}
section[id] h2::before{content:counter(sec,decimal-leading-zero);display:block;width:150px;padding-bottom:3px;margin:0 0 8px;font-family:"Shippori Mincho",serif;font-size:15px;letter-spacing:.25em;color:var(--acc);background:linear-gradient(var(--acc),var(--acc)) 0 100%/100% 1px no-repeat;border:0;opacity:1}
section .lead{margin-top:6px}
.tag{margin-bottom:6px}
.cards,.tiers,.pgroups,.mcards,.pgrid,.sgrid{margin-top:18px}
.stabs,.dg{margin-top:16px}.tl{margin-top:20px}.spanel{margin-top:18px}
.rv-box,.line-box{margin-top:16px}
.cases{gap:24px 20px}
.band{height:clamp(110px,22vw,240px)}
.scene{background:var(--paper) linear-gradient(rgba(138,90,51,0.2) 1px,transparent 1px) 0 0/28px 28px,linear-gradient(90deg,rgba(138,90,51,0.2) 1px,transparent 1px) 0 0/28px 28px!important}
#works{background:#FFFDF8 repeating-linear-gradient(90deg,rgba(138,90,51,.16) 0 1px,transparent 1px 18px)!important}
#menu{background:linear-gradient(rgba(138,90,51,.16) 1px,transparent 1px) 0 0/28px 28px,linear-gradient(90deg,rgba(138,90,51,.16) 1px,transparent 1px) 0 0/28px 28px,linear-gradient(160deg,#E9E0CF,#D9C8A6)!important}
#work{background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='140' height='140'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.7' numOctaves='2'/%3E%3CfeColorMatrix values='0 0 0 0 .45 0 0 0 0 .32 0 0 0 0 .18 0 0 0 .22 0'/%3E%3C/filter%3E%3Crect width='140' height='140' filter='url(%23n)'/%3E%3C/svg%3E"),linear-gradient(135deg,#EADFC8 0%,#DCCBA8 100%)!important}
#standard{background:var(--paper) linear-gradient(rgba(138,90,51,0.2) 1px,transparent 1px) 0 0/24px 24px,linear-gradient(90deg,rgba(138,90,51,0.2) 1px,transparent 1px) 0 0/24px 24px!important}
#diag{background:repeating-linear-gradient(8deg,rgba(138,90,51,.15) 0 3px,transparent 3px 11px),#E9E0CF!important}
#flow{background:linear-gradient(90deg,transparent 0 11px,rgba(138,90,51,.2) 11px 12px,transparent 12px),linear-gradient(180deg,#F3EEE4,#E6DAC0)!important}
#people{background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='140' height='140'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.7' numOctaves='2'/%3E%3CfeColorMatrix values='0 0 0 0 .45 0 0 0 0 .32 0 0 0 0 .18 0 0 0 .22 0'/%3E%3C/filter%3E%3Crect width='140' height='140' filter='url(%23n)'/%3E%3C/svg%3E"),#E4D8BE!important}
#area{background:var(--paper) linear-gradient(rgba(138,90,51,0.18) 1px,transparent 1px) 0 0/40px 40px,linear-gradient(90deg,rgba(138,90,51,0.18) 1px,transparent 1px) 0 0/40px 40px!important}
#review{background:linear-gradient(rgba(255,255,255,0.1) 1px,transparent 1px) 0 0/32px 32px,linear-gradient(90deg,rgba(255,255,255,0.1) 1px,transparent 1px) 0 0/32px 32px,linear-gradient(160deg,#2B2A26,#46392B)!important}
#reserve{background:repeating-linear-gradient(45deg,rgba(138,90,51,.13) 0 2px,transparent 2px 14px),linear-gradient(180deg,#EFE6D2,#DDCFAE)!important}
#news{background:#FFFDF8 linear-gradient(rgba(138,90,51,0.16) 1px,transparent 1px) 0 0/32px 32px,linear-gradient(90deg,rgba(138,90,51,0.16) 1px,transparent 1px) 0 0/32px 32px!important}
#faq{background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='140' height='140'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.7' numOctaves='2'/%3E%3CfeColorMatrix values='0 0 0 0 .45 0 0 0 0 .32 0 0 0 0 .18 0 0 0 .22 0'/%3E%3C/filter%3E%3Crect width='140' height='140' filter='url(%23n)'/%3E%3C/svg%3E"),#F3EEE4!important}
#access{background:linear-gradient(rgba(255,255,255,0.1) 1px,transparent 1px) 0 0/36px 36px,linear-gradient(90deg,rgba(255,255,255,0.1) 1px,transparent 1px) 0 0/36px 36px,linear-gradient(180deg,#3a2f22,#26221C)!important}
#review .score .n,#review h2,#access h2{color:#F3EEE4}
#review h2::before,#access h2::before{color:#E2C48F;background-image:linear-gradient(#E2C48F,#E2C48F)}
@media(max-width:380px){.case dl{grid-template-columns:1fr}}
.ptabs{display:flex;gap:4px 22px;overflow-x:auto;margin-top:14px;padding:2px 2px 6px;scroll-snap-type:x proximity;scrollbar-width:none}
.ptabs::-webkit-scrollbar{display:none}
.ptabs button{flex:0 0 auto;scroll-snap-align:start;min-height:44px;padding:0 4px;border:0;border-radius:0;background:none;color:rgba(43,36,30,.55);font:inherit;font-weight:700;font-size:16px;letter-spacing:.06em;cursor:pointer;box-shadow:none}
.ptabs button[aria-selected=true]{color:var(--acc);text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:8px}
.ptabs button:focus-visible{outline:2px solid var(--ink);outline-offset:2px}
#menu .pgroups{margin-top:6px!important;display:block}
#menu .pgroup[hidden]{display:none}
#menu .pgroup{background:rgba(255,255,255,.6);-webkit-backdrop-filter:blur(3px);backdrop-filter:blur(3px);border:1px solid rgba(138,90,51,.35);padding:14px 16px;animation:ptin .25s ease}
#menu .pgroup h3{font-size:16px}
@keyframes ptin{from{opacity:0;transform:translateY(4px)}to{opacity:1;transform:none}}
@media(prefers-reduced-motion:reduce){#menu .pgroup{animation:none}}
.cwrap{position:relative;margin-top:16px}
.cases{display:flex!important;grid-template-columns:none!important;gap:16px!important;overflow-x:auto;scroll-snap-type:x mandatory;scroll-padding-inline:20px;padding:4px 20px 14px;margin:0 -20px!important;scrollbar-width:thin;overscroll-behavior-x:contain;-webkit-overflow-scrolling:touch}
.cases .case{flex:0 0 84%;min-width:0;scroll-snap-align:start;grid-column:auto!important}
.cases .case figure img{aspect-ratio:4/3!important}
.cnav{display:none;position:absolute;top:28%;z-index:2;width:48px;height:48px;border-radius:50%;border:1px solid var(--line);background:#fff;color:var(--ink);font-size:26px;line-height:1;cursor:pointer;box-shadow:0 6px 18px -8px rgba(0,0,0,.35)}
.cnav.prev{left:-10px}.cnav.next{right:-10px}.cnav:disabled{opacity:.3;cursor:default}
.swhint{font-size:13px;color:var(--sub);margin-top:4px;text-align:center}
@media(min-width:760px){.cases .case{flex-basis:calc((100% - 32px)/2.3)}.cnav{display:grid;place-items:center}.swhint{display:none}}
@media(min-width:1000px){.cases{margin:0!important;padding:4px 0 14px;scroll-padding-inline:0}.cases .case{flex-basis:calc((100% - 32px)/3)}}

/* 第5ラウンド：上質化（書体・配色・写真・細部・表示・改行） */
:root{--brass:#A8854F;--hair:rgba(43,42,38,.16);--soft:0 18px 40px -26px rgba(43,32,20,.28)}
body{font-size:15.5px;line-height:1.95;letter-spacing:.04em;color:var(--ink);font-feature-settings:"palt" 1}
h1,h2,h3,p,li,dd,dt,.lead,.catch,.note,.cap,legend,summary{word-break:auto-phrase;overflow-wrap:anywhere;line-break:strict}
h2{font-size:clamp(23px,6.2vw,30px);line-height:1.6;font-weight:600;letter-spacing:.1em;text-wrap:balance}
h3{font-weight:600;letter-spacing:.06em;line-height:1.6}
p,li,dd{text-wrap:pretty}
.lead{font-size:14.5px;color:var(--sub);line-height:1.9;font-weight:400}
.tag{font-size:10.5px;letter-spacing:.42em;font-weight:500;color:var(--brass)}
.tag::after{background:var(--brass);width:40px}
.cap,.note,.fcount,.swhint{font-size:12.5px;color:var(--sub);letter-spacing:.05em;line-height:1.85}
b,.case dd,.tl .tm,.pgrid small{font-weight:600}
section[id] h2::before{color:var(--brass);background-image:linear-gradient(var(--brass),var(--brass));font-weight:500;width:120px}
.case h3,.stx h3,.tl b,.sgrid b,.pgrid b,.dgres b{font-size:19px;font-weight:600}
/* 配色：墨・生成り・真鍮に絞る */
.btn.acc,.dgres a,.fixed a.tel{background:var(--ink);color:#F3EEE4}
.fixed a.tel{background:#7A5B34}
.tl .tm,.pgrid small,.ptabs button[aria-selected=true]{color:#7A5B34}
.tl li::before{border-color:var(--brass)}
.stx li::before,.pgroup h3{border-color:var(--brass)}
.pgroup h3{border-top:1px solid var(--brass)}
.sic svg{color:var(--brass);width:28px;height:28px}
.sgrid svg,.tile svg,.pnav svg{stroke-width:1.4}
.wood{background:repeating-linear-gradient(8deg,#8e6a45 0 6px,#7f5c3a 6px 11px,#97754f 11px 15px);box-shadow:inset 0 0 0 1px rgba(255,255,255,.18),0 0 0 3px var(--card),0 0 0 4px var(--brass)}
.ck{background:rgba(243,238,228,.94);font-weight:500;letter-spacing:.22em;font-size:11px}
/* 写真：比率・角丸・色味を統一 */
.case figure,.sfig svg,.sfig img,.band,.plan{border-radius:2px}
.case figure img,.sfig img,.band img{filter:saturate(.9) contrast(1.02) sepia(.05)}
.case figure{box-shadow:var(--soft)}
.case figure img{transition:transform 1.2s cubic-bezier(.2,.7,.2,1)}
.case:hover figure img{transform:scale(1.025)}
.band::after{background:linear-gradient(90deg,rgba(28,22,15,.5),rgba(28,22,15,.04) 72%)}
.band span{font-weight:500;letter-spacing:.14em;border-left:1px solid rgba(255,255,255,.7);padding-left:14px;line-height:1.6}
/* 細部：罫線1px・影は薄く・ボタン統一 */
.btn,.alinks a,.alinks button,.lbtn,#rv-go,.dgres a,.opts span,.ftabs button{min-height:48px;border-radius:2px;letter-spacing:.12em;font-weight:500;transition:background-color .3s,color .3s,border-color .3s,opacity .3s}
.btn:hover,.alinks a:hover,.lbtn:hover,.dgres a:hover{opacity:.88}
.ftabs button{border-color:rgba(43,42,38,.5)}
.ftabs button:hover{border-color:var(--ink)}
.ftabs button[aria-pressed="true"]{background:var(--ink)}
.opts span{border-color:rgba(43,42,38,.45)}
.opts label:hover span{border-color:var(--ink)}
.tile a,.sgrid li,.pgrid li,.dgres,.rv-box,.line-box,.cal{border:1px solid var(--hair);box-shadow:none;background:rgba(251,248,242,.9)}
.tile a:hover,.sgrid li:hover,.pgrid li:hover{border-color:var(--brass)}
.tile a,.sgrid li,.pgrid li{transition:border-color .3s}
.cnav{box-shadow:0 8px 24px -14px rgba(43,32,20,.35);border-color:var(--hair);transition:background-color .3s}
.cnav:hover:not(:disabled){background:var(--paper)}
.case dl,.case dl div,.stx li,.stabs{border-color:var(--hair)}
.stabs{border-bottom:1px solid var(--hair)}
.stabs button{font-weight:500;letter-spacing:.24em;border-bottom-width:2px}
.stabs button[aria-selected="true"]{border-bottom-color:var(--brass)}
#menu .pgroup{border-color:rgba(168,133,79,.45)}
.faq details,.faq summary{border-color:var(--hair)}
.fv .catch{letter-spacing:.1em;font-weight:500}
.status{border-radius:2px}
/* 暗い面の金：やや落ち着いた真鍮 */
#review h2::before,#access h2::before{color:#CDB07C;background-image:linear-gradient(#CDB07C,#CDB07C)}
/* 控えめなスクロール表示（jsクラスがある時だけ隠す） */
html.js .rvl{opacity:0;transform:translateY(12px);transition:opacity .7s ease,transform .7s cubic-bezier(.2,.7,.2,1)}
html.js .rvl.in{opacity:1;transform:none}
@media(prefers-reduced-motion:reduce){html.js .rvl{opacity:1;transform:none;transition:none}.case figure img{transition:none}}
@media(max-width:380px){h2{font-size:22px}.ptabs button{font-size:15px}}
""",
 js="""(function(){const dg=document.querySelector(".dg"),rs=document.getElementById("dgres");if(dg)dg.onchange=()=>{const v=[0,1,2].map(i=>dg.querySelector('input[name=q'+i+']:checked'));if(v.some(x=>!x))return;const [a,b,c]=v.map(x=>+x.value);
let t,d;if(b===1&&a<2){t="リフォーム相談";d="いまの家を見せていただき、直す範囲を一緒に整理します。"}else if(a===0){t="家づくり相談";d="土地・予算・暮らし方を伺い、進め方の全体像をお伝えします。"}else if(c===1||c===0){t="完成見学会";d="実際の家を見ながら、素材や間取りの雰囲気を確かめられます。"}else{t="資料請求";d="まずは資料を見ながら、ゆっくり考えたい方におすすめです。"}
rs.innerHTML='<b>おすすめ：'+t+'</b>'+d+'<br><a href="#reserve">この内容で予約へ進む</a>'};
const bs=[...document.querySelectorAll(".ftabs button")],cs=[...document.querySelectorAll(".case")],ct=document.getElementById("fcount");
function up(){const n=cs.filter(c=>!c.hidden).length;ct&&(ct.textContent=n+"件の事例");}
const sc=document.querySelector(".cases"),pv=document.querySelector(".cnav.prev"),nx=document.querySelector(".cnav.next");
function st(){if(!sc||!pv||!nx)return;pv.disabled=sc.scrollLeft<=4;nx.disabled=sc.scrollLeft+sc.clientWidth>=sc.scrollWidth-4}
function mv(d){const c=cs.find(x=>!x.hidden),w=c?c.getBoundingClientRect().width+16:sc.clientWidth;sc.scrollBy({left:d*w,behavior:matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth"})}
if(sc&&pv&&nx){pv.onclick=()=>mv(-1);nx.onclick=()=>mv(1);sc.addEventListener("scroll",st,{passive:true});addEventListener("resize",st);}
bs.forEach(b=>b.onclick=()=>{bs.forEach(x=>x.setAttribute("aria-pressed",x===b));cs.forEach(c=>c.hidden=!(b.dataset.f==="all"||c.dataset.k===b.dataset.f));up();if(sc)sc.scrollLeft=0;st()});up();st();
const pts=[...document.querySelectorAll(".ptabs [role=tab]")];function pick(t,f){pts.forEach(x=>{const on=x===t;x.setAttribute("aria-selected",on);x.tabIndex=on?0:-1;document.getElementById(x.getAttribute("aria-controls")).hidden=!on});if(f)t.focus();t.scrollIntoView({block:"nearest",inline:"nearest"})}
pts.forEach((t,i)=>{t.onclick=()=>pick(t);t.onkeydown=e=>{const d=e.key==="ArrowRight"?1:e.key==="ArrowLeft"?-1:0;if(d){e.preventDefault();pick(pts[(i+d+pts.length)%pts.length],1)}}});
const ts=[...document.querySelectorAll(".stabs button")];ts.forEach(t=>t.onclick=()=>{ts.forEach(x=>{const on=x===t;x.setAttribute("aria-selected",on);document.getElementById(x.getAttribute("aria-controls")).hidden=!on})});})();
(function(){const els=[...document.querySelectorAll("section:not(.fv) .wrap>*,.band")];if(!("IntersectionObserver" in window)||matchMedia("(prefers-reduced-motion: reduce)").matches)return;els.forEach(e=>e.classList.add("rvl"));const io=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){x.target.classList.add("in");io.unobserve(x.target)}}),{rootMargin:"0px 0px -6% 0px",threshold:.05});els.forEach(e=>io.observe(e));setTimeout(()=>els.forEach(e=>e.classList.add("in")),6000)})();""",
)

def _cal_to_access(html):
    # お知らせ枠（#news）は作らない。店休日カレンダーだけアクセス欄の営業時間の下へ移す（セクション数を絞るため）
    import re
    m = re.search(r'<section class="news[^"]*" id="news"[^>]*>.*?</section>\s*', html, re.S)
    if not m:
        return html
    c = re.search(r'<div class="cal">.*?<p class="legend">.*?</p></div>', m.group(0), re.S)
    html = html.replace(m.group(0), "", 1)
    if c:
        html = re.sub(r'(<section class="access[^"]*" id="access".*?</table>)', lambda x: x.group(1) + c.group(0), html, count=1, flags=re.S)
    return html.replace("</style>", "#access .cal{margin-top:16px;color:#2B2A26}</style>", 1)


def THEME(html, G):
    html = _cal_to_access(html)
    html = re.sub(r'(<section[^>]*id="work".*?)(</div></section>)', lambda x: x.group(1) + '<p class="cap">※イラストはイメージです。</p>' + x.group(2), html, count=1, flags=re.S)
    html = html.replace('<p>つくばエクスプレス 研究学園駅から車で5分</p>', '<p>つくばエクスプレス 研究学園駅から車で5分</p><p>対応エリア：会社から車で30分圏内（つくば市・土浦市・牛久市・つくばみらい市・阿見町・石岡市）。圏外の新築はご相談ください。</p>', 1)
    # フォント：見出しは明朝（Shippori Mincho）、本文は Zen Kaku Gothic New
    html = html.replace("family=Noto+Serif+JP:wght@400;500;600;700&family=Shippori+Mincho:wght@600;700;800&display=swap",
                        "family=Shippori+Mincho:wght@500;700;800&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap")
    html = html.replace("</head>", '<script>document.documentElement.classList.add("js")</script></head>', 1)
    return html
