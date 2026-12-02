"""美容院／ネイル・まつげのお手本。架空店舗「nail & eye Lumi」"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "beauty-nail", "ネイル・まつげ", "美容院", 30
RESEARCH = ["アンジェリカミッシェル 福岡天神店", "TRU NAIL & EYE 天神店", "Nail salon UNELMA 博多本店", "ditto 仙台クリスロード店", "Et toi mimi", "Nail&Eyelash NAILFY's",
            "アイラッシュ&ネイル eye eye 戸田店", "Plaisir（岐阜）", "Of HAIR 宮前平店", "miel 博多店", "ホットペッパービューティーのネイル特集（定額・オフ無料・同時施術）"]

place = {
 "name": "nail & eye Lumi", "name_kana": "ネイルアンドアイ ルミ", "category": "ネイルサロン", "genre": "美容院/ネイル",
 "address": "千葉県柏市柏0-0-0（テスト用の架空店舗）", "area": "柏",
 "phone": "04-0000-1111", "phone_digits": "0400001111",
 "hours": [{"day": d, "text": "定休日" if d == "水" else "10:00〜20:00"} for d in "月火水木金土日"],
 "closed_days": "水曜日", "rating": 4.8, "review_count": 96,
 "review_points": ["ネイルのもちがよく、3週間たっても欠けないという声", "定額デザインから選べて迷わないという声", "まつげパーマとネイルを同じ日にできて助かるという声"],
 "price_level": "5,000〜8,000円", "website": None,
 "google_maps_url": "https://www.google.com/maps/search/?api=1&query=%E6%9F%8F%E9%A7%85",
 "business_status": "OPERATIONAL", "sources": ["test_fixture"], "notes": "お手本用の架空店舗。店名・住所・電話・価格はすべて架空",
}

HAND = "M40 200V120q-2-16 10-18 12 0 12 14v10V40q0-14 12-14t12 14v60V26q0-14 12-14t12 14v74V36q0-14 12-14t12 14v80l10-20q8-12 18-6 8 6 2 18l-24 56q-10 26-36 30H64q-24-2-24-30z"
defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="5"/><feDisplacementMap in="SourceGraphic" scale="1"/></filter>'
 f'<symbol id="hand" viewBox="0 0 200 220"><path d="{HAND}" fill="#F3DCCB" stroke="#5B4A44" stroke-width="2.5" stroke-linejoin="round"/>'
 '<path d="M64 136v-10M88 108V96M112 108V96M136 116v-8" stroke="#5B4A44" stroke-width="1.5" opacity=".4"/></symbol>'
 '<symbol id="bottle2" viewBox="0 0 50 90"><rect x="18" y="0" width="14" height="30" rx="3" fill="#2E2A2A"/><path d="M8 34q0-8 8-8h18q8 0 8 8v48q0 6-6 6H14q-6 0-6-6z" fill="currentColor" stroke="#2E2A2A" stroke-width="2"/><path d="M14 40v36" stroke="#fff" stroke-width="3" opacity=".5"/></symbol>'
)
NAILS = [(52, 98), (76, 26), (100, 12), (124, 22), (156, 98)]
def nails(cls="nl", fill="#E8A0A8"):
    return "".join(f'<rect class="{cls}" x="{x-7}" y="{y+2}" width="14" height="20" rx="7" fill="{fill}" stroke="#5B4A44" stroke-width="1.5"/>' for x, y in NAILS)

hero = ('<svg class="hero-ill" viewBox="0 0 360 270" role="img" aria-label="ネイルを塗った手と、ネイルボトルのイメージイラスト"><circle cx="160" cy="130" r="118" fill="#F6E3E1"/><circle cx="290" cy="60" r="40" fill="#EBD9C2"/><g filter="url(#rough)">'
        f'<g transform="translate(60 30)"><use href="#hand" width="200" height="220"/>{nails("hn", "#C98089")}</g>'
        '<use href="#bottle2" x="270" y="150" width="50" height="90" color="#C98089"/><use href="#bottle2" x="310" y="170" width="40" height="72" color="#BFA6D9"/><use href="#bottle2" x="10" y="170" width="44" height="80" color="#E8C07A"/></g></svg>')

COLORS = [("#C98089", "ローズ"), ("#E8C07A", "ベージュゴールド"), ("#9FB8A8", "ピスタチオ"), ("#BFA6D9", "ラベンダー"), ("#2E2A2A", "ブラック"), ("#F2D7D9", "ミルクピンク")]
DESIGNS = [("one", "ワンカラー", "5,500円"), ("grad", "グラデーション", "6,600円"), ("french", "フレンチ", "6,600円"), ("art", "定額アート", "7,700円")]
sim = sec("sim", "sim", h2("色とデザインを、<br>えらんでみる。", "色とデザインを選ぶと、手の絵の爪が変わります。定額なので、料金もすぐ分かります。") +
  '<div class="sm"><div class="smv"><svg viewBox="0 0 200 220" aria-hidden="true"><defs><linearGradient id="gGrad" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" id="gs2" stop-color="#C98089"/></linearGradient></defs><use href="#hand"/>'
  + "".join(f'<g class="nail"><rect class="nb" x="{x-7}" y="{y+2}" width="14" height="20" rx="7" fill="#C98089" stroke="#5B4A44" stroke-width="1.5"/><rect class="nf" x="{x-7}" y="{y+2}" width="14" height="6" rx="3" fill="#fff" opacity="0"/><circle class="na" cx="{x}" cy="{y+14}" r="2.5" fill="#fff" opacity="0"/></g>' for x, y in NAILS) +
  '</svg>' + CAP + '</div><div class="smo"><p class="lb">色</p><div class="sw">' + "".join(f'<button type="button" style="--c:{c}" aria-label="{n}" data-c="{c}" data-n="{n}" aria-pressed="{"true" if i==0 else "false"}"></button>' for i, (c, n) in enumerate(COLORS)) + '</div>'
  '<p class="lb">デザイン</p><div class="dz">' + "".join(f'<button type="button" data-d="{k}" data-p="{p}" aria-pressed="{"true" if i==0 else "false"}">{n}<small>{p}</small></button>' for i, (k, n, p) in enumerate(DESIGNS)) + '</div>'
  '<p class="smr" aria-live="polite" id="smr"></p></div></div><p class="note">色とデザインは表示例です。サロンのサンプルに合わせて書き直します。</p>')

C = dict(main="#5B4A44", main2="#6B5852", paper="#FBF7F4", wood="#F6E3E1", acc="#B5606C", ink="#3A2E2B", gold="#E8C07A", line="#ecdcd6", on="#FBF7F4", sub="#7a6a64")
G = dict(
 place=place, title_genre="ネイル・まつげパーマ", description="柏のネイル＆まつげサロン「nail & eye Lumi」。定額デザインで料金が分かりやすく、初回オフ無料。ネイルとまつげパーマの同時施術も。",
 fonts_href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@1,500&family=Zen+Maru+Gothic:wght@400;500;700&display=swap",
 font_head='"Zen Maru Gothic",sans-serif', font_body='"Zen Maru Gothic",sans-serif', font_name='"Cormorant Garamond",serif', name_weight=500, colors=C, radius="999px", rv_menu=True,
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs=defs, ticker=["初回は他店オフ無料（表示例）", "ネイルとまつげパーマの同時施術ができます"],
 area_line="柏　ネイルとまつげのプライベートサロン", name_html='<small>nail &amp; eye</small><span class="nm">Lumi</span>',
 catch="定額のデザインから選ぶだけ。<br>指先とまつげを、同じ日に。", hero=hero, btn2=("#reserve", "ネットで予約する"), fixed2=("#reserve", "予約"),
 nav=[("#menu", "メニュー", "menu"), ("#sim", "デザイン", "seat"), ("#reserve", "ご予約", "cal"), ("#access", "アクセス", "pin")],
 share_title="nail & eye Lumi（柏のネイルサロン）", schema="NailSalon",
 sections=[
  scene("どれにしますか。", "", [("はじめて", "初回<br>オフ無料", "#first", ICONS["first"]), ("迷ったら", "定額<br>デザイン", "#sim", ICONS["menu"]), ("まつげも", "同時施術<br>できます", "#menu", ICONS["seat"]), ("持ち込み", "画像を<br>見せてね", "#faq", ICONS["talk"])], style="tile"),
  sim,
  price_table("メニューと料金", "すべて税込です。時間はおおよその目安です。", [
    ("ハンド（ジェル）", [("ワンカラー", "60分", "5,500円"), ("グラデーション・フレンチ", "75分", "6,600円"), ("定額アート", "90分", "7,700円"), ("他店オフ", "15分", "初回無料")]),
    ("まつげ・眉", [("まつげパーマ", "60分", "5,500円"), ("眉毛ワックス＋スタイリング", "45分", "4,400円"), ("ネイル＋まつげパーマ同時", "90分", "10,450円")])]),
  flow("first", "はじめての方へ", "", None, '<div class="sizes"><div><b>オフ</b>初回無料</div><div><b>持ち込み</b>画像OK</div><div><b>個室</b>あり</div></div>',
       [("ご予約", "ネットかお電話で。持ち込みデザインは画像を当日お見せください。"), ("カウンセリング", "爪の状態と、なりたいイメージを伺います。"), ("施術", "個室で、リクライニングチェアに座ってお待ちください。"), ("お手入れ", "長持ちさせるコツと、次の目安をお伝えします。")]),
  work("長持ちさせる、<br>下ごしらえ。", f'<svg viewBox="0 0 340 200" role="img" aria-label="ネイルボトルと手のイメージイラスト"><rect width="340" height="200" rx="20" fill="#F6E3E1"/><g filter="url(#rough)"><g transform="translate(40 0) scale(.9)"><use href="#hand" width="200" height="220"/>{nails("wn", "#9FB8A8")}</g><use href="#bottle2" x="230" y="80" width="50" height="90" color="#9FB8A8"/><use href="#bottle2" x="280" y="96" width="40" height="72" color="#E8C07A"/></g></svg>',
       [("整える", "甘皮を整えて、爪の表面をていねいに下ごしらえ。"), ("塗る", "薄く何度も重ねて、欠けにくく。"), ("仕上げる", "指の形に合わせて、長さと形を整えます。")]),
  greeting("ごあいさつ", ["一人でやっている小さなサロンです。", "人と話すのがにがてな方も、ゆっくり座っていてください。", "爪がうすい方、短い方のご相談も歓迎です。"], "オーナー", "Lumi", None, vertical=False),
  space("サロンのなか", '<svg viewBox="0 0 340 200" role="img" aria-label="サロンの見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#5B4A44" stroke-width="2"><rect x="8" y="8" width="324" height="170" rx="16"/><rect x="24" y="24" width="140" height="100" rx="12" fill="#F6E3E1"/><rect x="180" y="24" width="136" height="100" rx="12" fill="#FBF7F4"/><path d="M60 178v-12h50v12" stroke="#B5606C"/></g>'
        '<rect x="60" y="54" width="70" height="40" rx="8" fill="#fff" stroke="#5B4A44"/><rect x="210" y="40" width="40" height="70" rx="16" fill="#E8C07A" opacity=".6"/><rect x="260" y="40" width="40" height="70" rx="16" fill="#E8C07A" opacity=".6"/>'
        '<g font-family="Zen Maru Gothic,sans-serif" font-size="12" fill="#5B4A44"><text x="94" y="112" text-anchor="middle">ネイル（個室）</text><text x="248" y="118" text-anchor="middle">まつげ（2席）</text><text x="85" y="158" fill="#B5606C" text-anchor="middle">入口</text></g></svg>',
        [("ネイル", "個室1席。"), ("まつげ", "リクライニングチェア2席。"), ("同時施術", "ネイルとまつげパーマを同じ時間に受けられます。")]),
  review(place, ["もちがいい", "定額で迷わない", "同時施術が便利"]),
  reserve("ネット予約", "日にち・メニュー・時間を選ぶだけ。", mode="menu", menus=["ワンカラー", "定額アート", "まつげパーマ", "ネイル＋まつげ同時"], line_text="今月の定額デザインや、空いている時間をお知らせ。"),
  news([("12月01日", "冬の定額デザインを入れ替えました。"), ("11月15日", "年末の予約が埋まり始めています。"), ("11月01日", "眉毛ワックスを始めました。")], "定休日（毎週水曜）"),
  faq([("初めてでも大丈夫ですか？", "はい。他店のジェルのオフは初回無料です。"), ("持ち込みデザインはできますか？", "はい、画像を当日お見せください。料金はデザインを見てお伝えします。"), ("爪が短くてもできますか？", "はい、短い爪に合うデザインもあります。"),
       ("子連れでも大丈夫ですか？", None), ("駐車場はありますか？", None), ("キャンセルはいつまでにすればいいですか？", None), ("カードや電子マネーは使えますか？", None)]),
  access(place, "JR・東武線 柏駅から歩いて5分", "%E6%9F%8F%E9%A7%85", title="営業時間・アクセス"),
 ],
 css="""
.fv{background:#FBF7F4;color:#3A2E2B}
.fv .area,.fv .catch{color:#3A2E2B}
.fv h1 .nm{font-size:clamp(100px,32vw,200px);font-style:italic;color:#B5606C;line-height:.9;letter-spacing:0}
.fv h1 small{font-family:"Cormorant Garamond",serif;font-style:italic;font-size:26px;letter-spacing:.2em}
.fv .status{background:#fff;border-color:#ecdcd6}.fv .btn.line{color:#3A2E2B;border-color:#3A2E2B}.fv .cap{color:#7a6a64}
.pnav{background:#fff}
.btn,.chips button,#rv-go,.alinks a,.alinks button,.cnt button{border-radius:999px}
.rv-box,.line-box,.cal,.faq details,.flow li,.tile a,.sizes div{border-radius:20px}
.tile a{border:none;box-shadow:0 8px 20px -12px rgba(91,74,68,.5)}
.sim{background:#F6E3E1}
.sm{display:grid;gap:16px;margin-top:20px}
.smv svg{width:100%;max-width:300px;display:block;margin:0 auto}
.smv .cap{text-align:center}
.smo{background:#fff;border-radius:20px;padding:16px}
.lb{font-weight:700;margin:6px 0}
.sw{display:flex;gap:10px;flex-wrap:wrap}
.sw button{width:44px;height:44px;border-radius:50%;background:var(--c);border:3px solid #fff;box-shadow:0 0 0 1px #ccc;cursor:pointer}
.sw button[aria-pressed="true"]{box-shadow:0 0 0 3px #5B4A44}
.dz{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.dz button{min-height:56px;border:2px solid #ecdcd6;background:#FBF7F4;border-radius:14px;font:inherit;font-weight:700;cursor:pointer}
.dz button small{display:block;font-weight:500;font-size:12px}
.dz button[aria-pressed="true"]{border-color:#B5606C;background:#fbeef0}
.smr{margin-top:12px;font-weight:700;background:#FBF7F4;border-radius:12px;padding:10px 12px}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.menu{background:#fff}
.job{border-top-color:#B5606C;border-radius:14px}
.aisatsu{background:#5B4A44!important}
@media(min-width:760px){.sm{grid-template-columns:1fr 1fr;align-items:center}}
""",
 js="""(function(){let col="#C98089",cn="ローズ",des="one",dp="5,500円",dn="ワンカラー";const nails=[...document.querySelectorAll(".smv .nail")];
function upd(){nails.forEach(g=>{const b=g.querySelector(".nb"),f=g.querySelector(".nf"),a=g.querySelector(".na");
b.setAttribute("fill",des==="grad"?"url(#gGrad)":col);document.getElementById("gs2").setAttribute("stop-color",col);
f.setAttribute("opacity",des==="french"?1:0);if(des==="french")b.setAttribute("fill","#F2D7D9");f.setAttribute("fill",col);a.setAttribute("opacity",des==="art"?1:0)});
document.getElementById("smr").textContent=`${cn}の${dn}　${dp}（税込）`}
document.querySelector(".sw").onclick=e=>{const b=e.target.closest("button");if(!b)return;document.querySelectorAll(".sw button").forEach(x=>x.setAttribute("aria-pressed",x===b));col=b.dataset.c;cn=b.dataset.n;upd()};
document.querySelector(".dz").onclick=e=>{const b=e.target.closest("button");if(!b)return;document.querySelectorAll(".dz button").forEach(x=>x.setAttribute("aria-pressed",x===b));des=b.dataset.d;dp=b.dataset.p;dn=b.firstChild.textContent;upd()};upd();})();""",
)


from sora_conf import apply_sora
apply_sora(globals(), "nail")

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 campaign={"title": "冬の定額デザイン", "period": "12月1日〜12月28日", "lead": "クリスマスと年末に向けた、人気のデザインを定額でまとめました。",
           "items": [("ワンカラー（冬の色）", "5,500円", "ツヤのある冬色から、お好きな1色を。", PX(5238012, 600, 600), "ネイルのイメージ写真"),
                     ("定額アート（雪の結晶）", "7,700円", "指先に冬の模様をワンポイントで。", PX(12653044, 600, 600), "ネイルアートのイメージ写真"),
                     ("まつげパーマ＋眉ワックス", "7,150円", "まつげと眉を同じ日に整えます。", PX(3997386, 600, 600), "まつげのイメージ写真")],
           "btn": ("#reserve", "このメニューで予約する")},
 anshin={"title": "ご来店の前に", "lead": "ネイルもまつげも、はじめての方に分かりやすく。",
         "tags": ["当日予約OK", "個室あり", "持ち込み画像OK", "初回オフ無料", "お子様連れOK", "カード可"],
         "rows": [("席数", "ネイル席4席・まつげ席2席"), ("お支払い", "現金・クレジットカード・電子マネー・QR決済"), ("キャンセル", "前日までにご連絡ください"), ("予約の締め切り", "来店の2時間前まで")]},
 updates={"title": "新着ネイル<br>と、お知らせ。", "lead": "新しいデザインを、Instagramから並べています。",
          "items": [("12.01", "新着", "ツヤのあるベリーに、ゴールドのライン", PX(5238012, 600, 600), "ネイルのイメージ写真"),
                    ("11.22", "新着", "淡いピンクのシアーグラデーション", PX(12653044, 600, 600), "グラデーションネイルのイメージ写真"),
                    ("11.10", "お知らせ", "冬季限定の、まつげパーマ＋眉のセットを始めました", PX(3997386, 600, 600), "まつげのイメージ写真")]},
 people={"title": "担当するのは、<br>この2人です。", "lead": "デザインの好みを聞いて、その方に合う形をご提案します。",
         "items": [{"ini": "F", "role": "ネイリスト・店長", "name": "ふじい", "stats": [("9", "年", "ネイル歴"), ("3", "千人", "施術したお客様"), ("120", "色", "手持ちのカラー")],
                    "quals": ["ネイリスト技能検定 1級"], "msg": "オフの時間を短くする施術も得意です。"},
                   {"ini": "H", "role": "アイリスト", "name": "はやし", "stats": [("5", "年", "まつげ施術歴"), ("1", "千人", "施術したお客様"), ("4", "種類", "まつげパーマの薬剤")],
                    "quals": ["まつげエクステ技術認定"], "msg": "目を閉じている時間が心地よいよう、やさしく施術します。"}]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'soft', 'pat': 'sparkle', 'alt': 'dots', 'dark': 'velvet', 'darkpat': 'sparkle', 'glow': '#fff0f4', 'op': '.16'}
