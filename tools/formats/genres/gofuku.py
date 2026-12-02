"""アパレル／呉服・着物のお手本。架空店舗「呉服 かさね屋」"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "apparel-gofuku", "呉服・着物", "アパレル", 30
RESEARCH = ["iタウンページ 岡山の呉服店（販売・レンタル・無料着付け・お手入れの構成）", "濱上呉服店 LINE公式（染み抜き・仕立て直し・着付け教室）", "琉球新報：おやかわ呉服店（敷居が高いイメージを変える・浴衣レンタル）",
            "iタウンページ 呉服店のイベント（着物でお出かけ・お茶会）", "武蔵野市報：呉服店の仕事（たとう紙・手書き伝票）"]

place = {
 "name": "呉服 かさね屋", "name_kana": "ごふく かさねや", "category": "呉服店", "genre": "アパレル/呉服",
 "address": "石川県金沢市尾張町0-0-0（テスト用の架空店舗）", "area": "金沢・尾張町",
 "phone": "076-000-0000", "phone_digits": "0760000000",
 "hours": [{"day": d, "text": "定休日" if d == "火" else "10:00〜18:00"} for d in "月火水木金土日"],
 "closed_days": "火曜日", "rating": 4.7, "review_count": 36,
 "review_points": ["高いものを無理にすすめられないという声", "古い着物のお手入れの相談に乗ってくれるという声", "成人式のレンタルで着付けまでお願いできたという声"],
 "price_level": "3,000〜300,000円", "website": None,
 "google_maps_url": "https://www.google.com/maps/search/?api=1&query=%E5%B0%BE%E5%BC%B5%E7%94%BA",
 "business_status": "OPERATIONAL", "sources": ["test_fixture"], "notes": "お手本用の架空店舗。店名・住所・電話・価格はすべて架空",
}

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="17"/><feDisplacementMap in="SourceGraphic" scale="1"/></filter>'
 '<symbol id="kimono" viewBox="0 0 160 170"><path d="M50 6h60l44 34-14 26-20-12v110H40V54L20 66 6 40z"/><path d="M60 6l20 60 20-60" fill="none" stroke="#F3EBDD" stroke-width="5"/><rect x="40" y="84" width="80" height="22" fill="#C6A15B" stroke="#2B2A33" stroke-width="2"/><path d="M50 6h60l44 34-14 26-20-12v110H40V54L20 66 6 40z" fill="none" stroke="#2B2A33" stroke-width="2.5"/></symbol>'
 '<symbol id="tatou" viewBox="0 0 120 70"><rect x="4" y="10" width="112" height="56" fill="#F3EBDD" stroke="#2B2A33" stroke-width="2"/><path d="M4 10l56 24 56-24M60 34v32" stroke="#2B2A33" fill="none"/><path d="M50 4h20v12H50z" fill="#9E2E3A"/></symbol>'
)

hero = ('<svg class="hero-ill" viewBox="0 0 360 260" role="img" aria-label="衣桁にかけた着物と、たとう紙のイメージイラスト"><rect width="360" height="260" fill="#2B2A33"/>'
        '<g fill="none" stroke="#C6A15B" stroke-width="1" opacity=".35">' + "".join(f'<circle cx="{x}" cy="{y}" r="22"/>' for x in range(0, 380, 40) for y in (230, 250)) + '</g><g filter="url(#rough)">'
        '<path d="M40 40h280M50 30h260" stroke="#8A6A3A" stroke-width="8" stroke-linecap="round"/><path d="M60 40v190M300 40v190" stroke="#8A6A3A" stroke-width="7"/>'
        '<use href="#kimono" x="90" y="44" width="180" height="190" fill="#9E2E3A"/><use href="#tatou" x="250" y="190" width="90" height="52"/></g></svg>')

SCN = [("成人式", "振袖", "未婚の女性の、いちばん華やかな装いです。", "レンタル一式 98,000円〜"),
       ("結婚式", "訪問着・留袖", "親族は黒留袖、ご友人は訪問着が多いです。", "レンタル一式 33,000円〜"),
       ("七五三", "四つ身・被布", "3歳は被布、7歳は帯を結ぶ着物が一般的です。", "レンタル一式 16,500円〜"),
       ("卒業式", "二尺袖と袴", "動きやすく、ブーツを合わせることもできます。", "レンタル一式 22,000円〜"),
       ("ふだん", "小紋・紬", "食事や観劇、お茶会などに。", "仕立て上がり 55,000円〜")]
scn = sec("scene2", "tpo", h2("どこに、<br>着ていきますか。", "場面を選ぶと、ふさわしい着物の種類と目安が出ます。") +
  '<div class="sn"><div class="snb">' + "".join(f'<button type="button" aria-pressed="{"true" if i==0 else "false"}" data-k="{k}" data-d="{d}" data-p="{p}">{s}</button>' for i, (s, k, d, p) in enumerate(SCN)) + '</div>'
  '<div class="snr" aria-live="polite"><small>おすすめの種類</small><b id="snk"></b><p id="snd"></p><p class="snp" id="snp"></p></div></div>'
  '<p class="note">種類と金額は一般的な例です。お店の実際の品ぞろえと料金に合わせて書き直します。</p>')

C = dict(main="#2B2A33", main2="#3a3944", paper="#F3EBDD", wood="#E6D9C2", acc="#9E2E3A", ink="#2B2A33", gold="#C6A15B", line="#dccdb3", on="#F3EBDD", sub="#655f58")
G = dict(
 place=place, title_genre="呉服・着物レンタル・お手入れ", description="金沢・尾張町の呉服店「かさね屋」。着物の販売、成人式・七五三のレンタル、染み抜きや仕立て直しのご相談。",
 fonts_href="https://fonts.googleapis.com/css2?family=Shippori+Mincho+B1:wght@600;800&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap",
 font_head='"Shippori Mincho B1",serif', font_body='"Zen Kaku Gothic New",sans-serif', name_weight=800, colors=C, radius="2px", rv_menu=True,
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs=defs, area_line="金沢・尾張町　昭和二十八年から", name_small="呉服", name_big="かさね屋",
 catch="おばあさまの着物の相談から、<br>成人式のお支度まで。", hero=hero, btn2=("#tpo", "場面でえらぶ"), fixed2=("#reserve", "来店予約"),
 nav=[("#tpo", "場面", "first"), ("#menu", "料金", "bag"), ("#first", "お手入れ", "talk"), ("#access", "アクセス", "pin")],
 share_title="呉服 かさね屋（金沢）", schema="ClothingStore",
 sections=[
  scene("こんなご相談を、<br>よくいただきます。", "", [("レンタル", "成人式・<br>七五三など", "#tpo", ICONS["cal"]), ("お手入れ", "染み抜き・<br>丸洗い", "#menu", ICONS["bag"]), ("仕立て直し", "母の着物を<br>自分の寸法に", "#first", ICONS["menu"]), ("着付け", "当日の着付け・<br>教室", "#menu", ICONS["seat"])], style="tile"),
  scn,
  price_table("料金", "すべて税込です。お見積りは無料です。", [
    ("レンタル（着付け込み）", [("振袖一式", "", "98,000円〜"), ("訪問着一式", "", "33,000円〜"), ("七五三一式", "", "16,500円〜")]),
    ("お手入れ", [("丸洗い", "3週間ほど", "8,800円〜"), ("染み抜き", "見積り", "3,300円〜"), ("仕立て直し", "1か月半ほど", "33,000円〜")]),
    ("着付け", [("当日の着付け（持ち込み）", "45分", "6,600円"), ("着付け教室（全6回）", "", "13,200円")])]),
  flow("first", "お母さまの着物を、<br>着られるようにするまで", "", None, "",
       [("持ってくる", "たとう紙に入ったまま、お持ちください。"), ("見る", "汚れや寸法を一緒に見て、できることをお伝えします。"), ("見積り", "お手入れと仕立て直しの金額をお出しします。無料です。"), ("お渡し", "仕上がったら、羽織ってたしかめていただきます。")]),
  work("一枚ずつ、<br>状態を見てから。", '<svg viewBox="0 0 340 200" role="img" aria-label="たとう紙と反物のイメージイラスト"><rect width="340" height="200" fill="#E6D9C2"/><g filter="url(#rough)"><use href="#tatou" x="30" y="70" width="160" height="94"/>'
       '<rect x="210" y="60" width="40" height="110" rx="20" fill="#9E2E3A" stroke="#2B2A33" stroke-width="2"/><rect x="258" y="70" width="40" height="100" rx="20" fill="#2B2A33"/><path d="M220 70v90M268 80v80" stroke="#C6A15B" stroke-dasharray="3 6"/><path d="M20 168h300" stroke="#2B2A33" stroke-width="2"/></g></svg>',
       [("ひろげる", "まず広げて、シミや傷みをたしかめます。"), ("はかる", "着る方の寸法に合うか、測ります。"), ("つなぐ", "京都の職人さんと、手入れを分担しています。")]),
  greeting("ごあいさつ", ["呉服屋は、敷居が高いと言われます。", "うちでは、見るだけ、相談だけでもかまいません。", "たんすに眠っている着物も、", "もう一度着られるようにお手伝いします。"], "三代目", "重田 千代", None, vertical=True),
  space("店内のご案内", '<svg viewBox="0 0 340 200" role="img" aria-label="店内の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#2B2A33" stroke-width="2"><rect x="8" y="8" width="324" height="170"/><rect x="24" y="24" width="150" height="40" fill="#E6D9C2"/><rect x="190" y="24" width="126" height="90" fill="#F3EBDD"/><path d="M190 69h126" stroke-dasharray="4 4"/><rect x="40" y="96" width="110" height="50"/><path d="M50 178v-12h60v12" stroke="#9E2E3A"/></g>'
        '<g font-family="Zen Kaku Gothic New,sans-serif" font-size="12" fill="#2B2A33"><text x="99" y="49" text-anchor="middle">反物の棚</text><text x="253" y="52" text-anchor="middle">畳の間</text><text x="253" y="96" text-anchor="middle">着付け室</text><text x="95" y="125" text-anchor="middle">相談テーブル</text><text x="80" y="158" fill="#9E2E3A" text-anchor="middle">入口</text></g></svg>',
        [("畳の間", "着物を広げて、ゆっくり見られます。"), ("着付け室", "鏡と姿見のある個室です。"), ("駐車場", "店の裏に3台。")]),
  review(place, ["無理にすすめない", "お手入れの相談", "レンタルと着付け"]),
  reserve("来店予約", "ゆっくりご相談いただけるよう、日にちと時間をどうぞ。", mode="menu", menus=["レンタルの相談", "お手入れの相談", "仕立て直し", "着付け"], line_text="着物でのお出かけ会や、季節の展示会のお知らせ。"),
  news([("12月01日", "成人式（再来年）のご予約を受け付けています。"), ("11月15日", "七五三のレンタルは、まだ空きがあります。"), ("11月01日", "着物でお出かけ会（ひがし茶屋街）を開きます。")], "定休日（火曜）"),
  faq([("見るだけでも入っていいですか？", "もちろんです。相談だけでも歓迎です。"), ("ほかのお店で買った着物のお手入れもできますか？", "できます。まず見せてください。"), ("振袖は何年前から予約が必要ですか？", None),
       ("当日の着付けは何時から頼めますか？", None), ("カードや分割払いは使えますか？", None), ("駐車場はありますか？", "店の裏に3台あります。")]),
  access(place, "北鉄バス 尾張町バス停から歩いて2分", "%E5%B0%BE%E5%BC%B5%E7%94%BA", title="営業時間・アクセス"),
 ],
 css="""
.fv{background:#2B2A33;color:#F3EBDD}
.fv .area,.fv .catch{color:#F3EBDD}
.fv h1 small{color:#C6A15B;letter-spacing:.5em}
.fv h1 .nm{font-size:clamp(58px,18vw,150px);color:#F3EBDD;letter-spacing:.04em;white-space:nowrap}
.fv .status{background:rgba(255,255,255,.08);border-color:#555;color:#F3EBDD}.fv .btn.line{color:#F3EBDD;border-color:#F3EBDD}.fv .cap{color:#bdb3a2}
.tile a{background:#fff;border:1px solid #dccdb3}
.scene2{background:#fff}
.sn{display:grid;gap:14px;margin-top:18px}
.snb{display:flex;flex-wrap:wrap;gap:8px}
.snb button{min-height:50px;padding:0 18px;border:1px solid #2B2A33;background:#fff;font:inherit;font-weight:700;cursor:pointer;flex:1 1 30%}
.snb button[aria-pressed="true"]{background:#9E2E3A;border-color:#9E2E3A;color:#fff}
.snr{border:1px solid #dccdb3;background:#F3EBDD;padding:18px;border-left:6px solid #9E2E3A}
.snr b{display:block;font-family:"Shippori Mincho B1",serif;font-size:28px}
.snp{font-weight:700;color:#9E2E3A;margin:0}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.menu{background:#E6D9C2}
.job{border-top-color:#9E2E3A}.job b{color:#9E2E3A}
""",
 js="""(function(){const bs=[...document.querySelectorAll(".snb button")];function s(b){bs.forEach(x=>x.setAttribute("aria-pressed",x===b));for(const k of["k","d","p"])document.getElementById("sn"+k).textContent=b.dataset[k]}
bs.forEach(b=>b.onclick=()=>s(b));s(bs[0]);})();""",
)

from sora_conf import apply_sora
apply_sora(globals(), "gofuku")

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 arrivals={"title": "今月の入荷", "lead": "反物、帯、小物を、季節に合わせて入れ替えています。",
           "items": [("まどか友禅", "小紋の訪問着（反物）", "38,500円", PX(10285563, 600, 750), "着物の反物のイメージ写真"),
                     ("うつぎ織物", "袋帯（金糸・秋の色）", "16,500円", PX(7300465, 600, 750), "帯のイメージ写真"),
                     ("なつめ帯工房", "名古屋帯（紬地・単衣）", "22,000円", PX(3011702, 600, 750), "和装の帯のイメージ写真"),
                     ("かさね染め工房", "博多織の帯揚げ・帯締めセット", "5,500円", PX(6460791, 600, 750), "和装小物のイメージ写真")],
           "btn": "取り置きを相談する"},
 brands={"title": "取り扱いの工房と、<br>コンセプト", "lead": "染めと織りの工房から、お客様に合う一枚を仕入れています。",
         "brands": ["まどか友禅", "うつぎ織物", "なつめ帯工房", "かさね染め工房", "しらさぎ紬", "やまぶき織", "つつじ小物"],
         "concept": ["着物は、着る場面と、着る人の体に合わせて選ぶものです。まずは、どんな場面で着たいかを教えてください。",
                     "たんすに眠っている着物も、お手入れや仕立て直しで、また着られることがあります。"],
         "origin": "かさねは、色を重ねて楽しむ和の装いのことです。何枚も重ねて、季節を楽しんでほしいという思いを込めました。"},
 updates={"title": "最近のこと", "lead": "入荷や催しを、Instagramから並べています。",
          "items": [("12.01", "入荷", "秋の色の小紋を、数点入荷しました", PX(10285563, 600, 600), "着物のイメージ写真"),
                    ("11.24", "催し", "着物でお出かけ会を開きました", PX(7300465, 600, 600), "和装のイメージ写真"),
                    ("11.10", "お知らせ", "七五三のレンタルは、まだ空きがあります", PX(3011702, 600, 600), "帯のイメージ写真")]},
 anshin={"title": "ご来店の前に", "lead": "お着物は、ご予約いただくとゆっくりご相談できます。",
         "tags": ["試着・着付けの相談OK", "取り置きOK", "お直し承ります", "レンタル・着付けあり", "駐車場あり", "カード可"],
         "rows": [("ご相談", "お電話でご予約いただくと、ゆっくりお話できます"), ("取り置き", "1週間、お電話で承ります"), ("お直し", "染み抜き・仕立て直しは、見積もりを出してから"), ("お支払い", "現金・クレジットカード・QR決済")]},
 people={"title": "お着物のことは、<br>店主にご相談ください。", "lead": "お着物の選び方から、お手入れの相談まで、ゆっくりお伺いします。",
         "items": [{"ini": "シ", "role": "三代目・店主", "name": "しげた", "stats": [("28", "年", "呉服の仕事"), ("2", "千件", "お手入れのご相談"), ("500", "回", "七五三・成人式の着付け")],
                    "quals": ["着付け師範"], "msg": "無理にすすめないことを、いちばん大切にしています。"}]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'fiber', 'pat': 'kikko', 'alt': 'seigaiha', 'dark': 'velvet', 'darkpat': 'asanoha', 'glow': '#fff8ee', 'op': '.10'}
