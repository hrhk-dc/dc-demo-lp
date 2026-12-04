"""実店舗デモ：demo-lp/2026-12-05/komaya-okonomiyaki-r4h8（お手本 genres/izakaya.py の全コピーから作成）
お手本の構造・全セクション・機能は削らない。書き換えるのは末尾の「店舗固有の差し替え」ブロックだけ。
トップ画像・メニュー写真など：お手本の img/ と同じ枚数・配置が自動でコピーされる（ジャンルに合う画像）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

def U(i, w=900, h=600):
    return f"https://images.unsplash.com/{i}?auto=format&fit=crop&w={w}&h={h}&q=70"
import illust_kit as K

SLUG, LABEL, GROUP, ORDER = "food-izakaya", "居酒屋・大衆酒場", "飲食店", 40
RESEARCH = ["元祖くし丸", "日本酒と肴 ふるさと", "いざ、居酒屋。", "焼鳥どん", "暖だん", "個室居酒屋 番屋", "大衆酒場 匠（ぐるなび）", "大衆酒場 天神大ホール（ぐるなび）",
            "大衆酒場はとば（ホットペッパー）", "大衆酒場アニトラ（ぐるなび）", "大衆酒場むに（ぐるなび）", "海浜幕張の大衆酒場（ホットペッパー）", "松本・浅草などの日本酒の居酒屋（Retty）"]

import json, pathlib
OUT = "demo-lp/2026-12-05/komaya-okonomiyaki-r4h8"
TEMPLATE = "izakaya"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

kd = "".join(K.defs)
def grab(sym):
    i = kd.index(f'<symbol id="{sym}"'); return kd[i:kd.index("</symbol>", i) + 9]
def grad(tag):
    i = kd.index(f'id="{tag}"'); st = kd.rfind("<", 0, i); en = kd.index("Gradient>", i) + 9; return kd[st:en]

defs = ("".join(grad(t) for t in ["gS", "gBowl", "gBroth", "gLan", "gBeer", "gPlate", "gK"]) +
 '<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="2"/></filter>'
 + grab("motsuni") + grab("beer") + grab("chochin").replace("やきとん", "こまや")
 + '<radialGradient id="gKara" cx=".4" cy=".35" r=".75"><stop offset="0" stop-color="#E9A24C"/><stop offset=".7" stop-color="#B8652A"/><stop offset="1" stop-color="#7A3A14"/></radialGradient>'
 + '<symbol id="karaage" viewBox="0 0 200 140"><ellipse cx="100" cy="112" rx="90" ry="22" fill="url(#gPlate)" stroke="#2a2a2a" stroke-opacity=".2"/>' + "".join(f'<path d="{blob(x,y,24,18,11,.2,s)}" fill="url(#gKara)"/>' for x, y, s in [(70,92,1),(110,96,2),(90,74,3),(132,80,4)]) + '<path d="M150 98l26-10-6 18z" fill="#F4E04D"/><path d="M40 104q14-10 28-2" stroke="#7FB24A" stroke-width="6" fill="none" stroke-linecap="round"/></symbol>'
 + '<symbol id="sashimi" viewBox="0 0 200 140"><path d="M14 100q86 40 172 0l-8 16q-78 30-156 0z" fill="#2a2a2a"/><ellipse cx="100" cy="98" rx="86" ry="28" fill="#3a3a3a"/>' + "".join(f'<path d="M{x} {y}l26-14 8 22-26 10z" fill="{c}" stroke="#fff" stroke-opacity=".3"/>' for x, y, c in [(40,92,"#D9443A"),(62,88,"#D9443A"),(96,84,"#F4C6B8"),(118,82,"#F4C6B8"),(140,90,"#E9A57A")]) + '<path d="M70 106q30 6 60 0" stroke="#fff" stroke-width="6" stroke-linecap="round"/><circle cx="160" cy="104" r="7" fill="#8DBF4A"/></symbol>'
 + '<symbol id="edamame" viewBox="0 0 200 140"><ellipse cx="100" cy="110" rx="70" ry="20" fill="#E9E1D0" stroke="#2a2a2a" stroke-opacity=".2"/>' + "".join(f'<path d="M{x} {y}q14-12 30-4q-4 14-30 4z" fill="#7FB24A" stroke="#4E7E2A" transform="rotate({a} {x} {y})"/>' for x, y, a in [(60,96,-20),(80,88,10),(100,98,-5),(118,86,15),(90,104,25),(124,100,-15),(70,106,5)]) + '</symbol>'
 + '<symbol id="noren2" viewBox="0 0 300 90"><rect x="0" y="0" width="300" height="10" fill="#5a3a20"/>' + "".join(f'<path d="M{6+i*74} 10h70v70q-35 8-70 0z" fill="#23332B"/>' for i in range(4)) + '<text x="150" y="62" text-anchor="middle" font-family="Yusei Magic,sans-serif" font-size="34" fill="#F3EEE4" letter-spacing="40">酒肴処</text></symbol>'
)

hero = ('<svg class="hero-ill" viewBox="0 0 360 280" role="img" aria-label="赤提灯の下がった店先のイメージイラスト"><rect x="0" y="0" width="360" height="280" fill="#16201B"/>'
        '<radialGradient id="glow" cx=".5" cy=".4" r=".6"><stop offset="0" stop-color="#E0A526" stop-opacity=".45"/><stop offset="1" stop-color="#E0A526" stop-opacity="0"/></radialGradient><rect width="360" height="280" fill="url(#glow)"/>'
        '<g filter="url(#rough)"><use href="#noren2" x="30" y="10" width="300" height="90"/><use href="#chochin" x="0" y="0" width="60" height="114" class="sway"/><use href="#chochin" x="300" y="0" width="60" height="114" class="sway"/>'
        '<rect x="0" y="204" width="360" height="76" fill="#8B5A2B"/><path d="M0 204h360" stroke="#C9A06A" stroke-width="4"/>'
        '<use href="#motsuni" x="40" y="132" width="150" height="105"/><use href="#beer" x="214" y="112" width="80" height="116"/><use href="#edamame" x="250" y="190" width="110" height="77"/></g>'
        '<g class="steam" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="3"><path d="M96 136q-8-12 0-24t0-24"/><path d="M130 132q-8-12 0-24t0-24"/></g></svg>')

TANZ = [("豚玉", "880"), ("イカ玉", "950"), ("ミックス玉", "1100"), ("明太もちチーズ", "1200"), ("モダン焼き", "1000"), ("焼きそば", "850"), ("もんじゃ", "1050"), ("明太もんじゃ", "1150"), ("ソーセージ焼き", "500"), ("生ビール", "550")]
tanz_html = '<div class="tanz">' + "".join(f'<div class="tz"><b>{n}</b><span>{p}円</span></div>' for n, p in TANZ) + '</div>'
board = ('<div class="board"><h3>おすすめ</h3><ul><li>豚キムチ玉<span>1,050円</span></li><li>とろ〜りチーズ玉<span>1,100円</span></li><li>たこ焼き風 玉子焼き<span>650円</span></li></ul><p>※おすすめ表は表示例です。メニューが変わったらLINEの写真だけで差し替えられます</p></div>')
def dish(label, sym):
    return f'<svg viewBox="0 0 200 140" role="img" aria-label="{label}のイメージイラスト"><g filter="url(#rough)"><use href="#{sym}"/></g></svg>'
menu = sec("menu", "menu", h2("品書き", "お好み焼きともんじゃを、鉄板を囲んで自分で焼く。品書きの一例です。") +
  '<div class="mgrid"><div>' + tanz_html + '</div><div>' + board +
  '<div class="dishes"><figure>' + photo("img/m1.webp", "お好み焼きのイメージ写真", 600, 450) + '<figcaption>名物 お好み焼き</figcaption></figure><figure>' + photo("img/m2.webp", "お好み焼きのイメージ写真（別カット）", 600, 450) + '<figcaption>焼きそば</figcaption></figure><figure>' + photo("img/m3.webp", "お好み焼きのイメージ写真（別カット）", 600, 450) + '<figcaption>もんじゃ</figcaption></figure></div>' + PCAP +
  '</div></div><p class="cap">価格はすべて税込です。</p>', dark=True)

COURSES = [("竹", "竹コース", 3500, 7, 120), ("松", "松コース", 4500, 8, 150), ("特", "特選コース", 5500, 9, 150)]
planner = sec("planner", "enkai", h2("みんなで食べる、<br>見積もりをしてみる。", "人数とコースを選ぶと、合計とおすすめの席が出ます。幹事さんの下調べにどうぞ。") +
  '<div class="pl"><div class="plf"><label for="pn">人数　<output id="pno">10</output>名</label><input type="range" id="pn" min="2" max="40" value="10">'
  '<fieldset><legend>コース</legend>' + "".join(f'<label><input type="radio" name="crs" value="{p}" data-n="{n}" data-h="{h}" data-k="{k}"{" checked" if k == "松" else ""}><span><b>{nm}</b>{p:,}円・{n}品・お飲み物つき{h}分</span></label>' for k, nm, p, n, h in COURSES) +
  '</fieldset><label class="chk"><input type="checkbox" id="ext"><span>お飲み物つきを30分延長（+500円/人）</span></label></div>'
  '<div class="plr" aria-live="polite"><p class="sum"><small>合計（税込）</small><b id="tot">45,000</b>円</p><p id="room">掘りごたつ席・テーブル席（表示例）</p><p id="det"></p><p class="cap">金額は表示例です。実際のコース内容・料金はお店にご確認ください。</p></div></div>')

plan_svg = ('<svg viewBox="0 0 340 230" role="img" aria-label="席の配置のイメージイラスト" class="plan"><g fill="none" stroke="#23332B" stroke-width="2"><rect x="8" y="8" width="160" height="200"/><rect x="176" y="8" width="156" height="200"/>'
            '<path d="M30 30h110v40" stroke-width="10" stroke="#C9A06A"/><rect x="28" y="110" width="50" height="40" fill="#efe6d4"/><rect x="96" y="110" width="50" height="40" fill="#efe6d4"/><path d="M60 208v-12h44v12" stroke="#D2462B"/>'
            '<rect x="194" y="30" width="120" height="70" fill="#e5dcc6"/><rect x="194" y="120" width="120" height="66" fill="#e5dcc6"/><path d="M254 30v70M254 120v66" stroke-dasharray="4 4"/></g>'
            '<g font-family="Zen Kaku Gothic New,sans-serif" font-size="12" fill="#23332B"><text x="86" y="92" text-anchor="middle">カウンター席</text><text x="86" y="170" text-anchor="middle">テーブル席</text><text x="82" y="188" fill="#D2462B" text-anchor="middle">入口</text>'
            '<text x="254" y="70" text-anchor="middle">掘りごたつ席</text><text x="254" y="158" text-anchor="middle">掘りごたつ席</text><text x="254" y="202" text-anchor="middle">席は表示例です</text><text x="88" y="24" text-anchor="middle">店内</text></g></svg>')

C = dict(main="#1F2F45", main2="#2A3F5C", paper="#E7E0CE", wood="#D6CBB0", acc="#D2462B", ink="#1A1A18", gold="#E0A526", line="#d0c3a3", on="#F3EEE4", sub="#575a63")
# 写真（2026-11-22 方針：トップは写真、ほかもフリー写真。Gemini画像ができたら img/hero-*.webp を差し替える）
def U(i, w=900, h=600):
    return f"https://images.unsplash.com/{i}?auto=format&fit=crop&w={w}&h={h}&q=70"
_L = "Unsplash License（商用利用可・クレジット不要）"

IMAGES = [{'use':'トップ・こだわり・品書き・幹事さんへ（お好み焼き）','url':'img/hero-wide.webp, img/hero-tall.webp, img/work.webp, img/kanji.webp','source':'Cloudflare Workers AI (FLUX.1 schnell)','license':'Apache-2.0（AI生成）'}]
kanji_ph = photo("img/kanji.webp", "鉄板で焼いたお好み焼きのイメージ写真")

G = dict(
 place=place, hero_alt="鉄板の上で焼き上がったお好み焼きのイメージ写真", title_genre="お好み焼き・もんじゃ", description="板橋区志村のお好み焼き「お好み焼き こまや」。出汁の効いたお好み焼きともんじゃ焼き。",
 fonts_href="https://fonts.googleapis.com/css2?family=Yusei+Magic&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap",
 font_head='"Yusei Magic",sans-serif', font_body='"Zen Kaku Gothic New",sans-serif', name_weight=400, colors=C,
 tex=dict(paper=fibers(.55,.45,.33), wood=grain_wood(.5,.34,.16,.5), main=noise(1,1,1,.06,".6",11), alt=stripes("#D2462B", .05, 12)),
 defs=defs, ticker=["お好み焼きともんじゃ焼き　自分で焼くスタイル", "月曜・第3火曜は定休日"],
 area_line="板橋区志村　お好み焼き・もんじゃ焼き", name_small="お好み焼き", name_big="こまや",
 catch="出汁の効いたお好み焼きを、<br>自分で焼いて楽しむ。<br>志村三丁目駅から徒歩1分ほど。", hero=hero, btn2=("#enkai", "お食事の見積もり"),
 nav=[("#menu", "品書き", "menu"), ("#enkai", "見積もり", "talk"), ("#reserve", "ご予約", "cal"), ("#access", "営業時間", "pin")],
 share_title="お好み焼き こまや（板橋区志村のお好み焼き・もんじゃ）", schema="Restaurant",
 sections=[
  scene("今夜は、<br>どんな食事に。", "お一人でふらっと、から、グループまで。", [("一人で", "カウンターで<br>さくっと", "#seats"), ("仲間と", "テーブルで<br>わいわい", "#seats"), ("ゆったり", "掘りごたつ<br>の席", "#seats"), ("みんなで", "食べる量を<br>見積もり", "#enkai")]),
  menu, planner,
  space("席のご案内", plan_svg, [("カウンター席", "お一人でも入りやすい席です。"), ("テーブル席", "鉄板を囲んで、自分で焼けます。"), ("掘りごたつ席", "ゆったり座れる掘りごたつ。人数が増える時はご相談ください。")]),
  greeting("ごあいさつ", ["志村三丁目の駅の近くで、", "鉄板に火を入れてお待ちしています。", "出汁を効かせた生地を、", "ご自分のペースで焼いてください。", "気軽に寄ってもらえたら", "うれしいです。"], "店主", "お好み焼き こまや", None, vertical=False),
  review(place, ["生地に出汁が効いている", "自分で焼いて楽しい", "お好み焼きともんじゃ"]),
  flow("kanji", "幹事さんへ", "予約から当日までの流れです。分からないことはお電話でどうぞ。", kanji_ph, "",
       [("人数とコースを決める", "上の見積もりで目安を出して、お電話かネットでご予約ください。"), ("前日までに人数の確定", "人数の変更は前日までにご連絡ください。"), ("当日", "お会計はまとめても、個別でも。領収書も出せます。")]),
  reserve("席のご予約", "日にち・人数・時間を選ぶだけ。ネット予約のイメージです。", line_text="おすすめメニューや、臨時休業をお知らせ。"),
  news([], "店休日（毎週月曜・第3火曜）"),
  faq([("定休日はいつですか？", "毎週月曜日と、第3火曜日です。"), ("一人でも入れますか？", "カウンター席がございます（席の詳細はお店にご確認ください）。"), ("大人数で行けますか？", "人数が多い時は、事前にお電話でご相談ください。"),
       ("お好み焼きは自分で焼くのですか？", "自分で焼くスタイルです。焼き方が分からない場合はスタッフにお尋ねください。"), ("たばこは吸えますか？", None), ("子ども連れでも大丈夫ですか？", None), ("駐車場はありますか？", None), ("カードや電子マネーは使えますか？", None)]),
  access(place, "都営三田線 志村三丁目駅から歩いて1分ほど", "%E6%9D%BF%E6%A9%8B%E5%8C%BA%E5%BF%97%E6%9D%91%EF%BC%93%E4%B8%81%E7%9B%AE%EF%BC%99%E2%88%92%EF%BC%94"),
 ],
 css="""
.fv h1 .nm{font-size:clamp(70px,20vw,140px);color:#F3EEE4;text-shadow:0 0 18px rgba(224,165,38,.5)}
h2{font-weight:400}
.sway{transform-box:fill-box;transform-origin:top center;animation:swing 4s ease-in-out infinite}
@keyframes swing{50%{transform:rotate(3deg)}}
.menu.dark{background:#2a1d14!important}
.mgrid{display:grid;gap:22px;margin-top:24px}
.tanz{display:grid;grid-template-columns:repeat(5,1fr);gap:6px;background:#8B5A2B;padding:10px;border:3px solid #5a3a20}
.tz{background:#F8F3E6;color:#1A1A18;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:10px 2px 8px;min-height:170px;box-shadow:0 3px 0 rgba(0,0,0,.25)}
.tz b{writing-mode:vertical-rl;font-family:"Yusei Magic",sans-serif;font-weight:400;font-size:18px;letter-spacing:.08em}
.tz span{font-size:13px;font-weight:700;color:#D2462B;margin-top:6px}
.board{background:#23332B;border:10px solid #8B5A2B;padding:16px;box-shadow:inset 0 0 30px rgba(0,0,0,.4)}
.board h3{font-family:"Yusei Magic",sans-serif;font-weight:400;font-size:22px;color:#F3EEE4;border-bottom:2px dashed rgba(255,255,255,.4);padding-bottom:6px}
.board ul{list-style:none;margin-top:10px;font-family:"Yusei Magic",sans-serif;font-size:19px;color:#fff}
.board li{display:flex;justify-content:space-between;padding:4px 0}
.board li span{color:#E0A526}
.board p{font-size:12px;color:#cfd8cf;margin-top:8px}
.dishes{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:14px}
.dishes figcaption{text-align:center;font-size:13px}
.plan{background:#fff}
section.planner{background:var(--paper)}
.pl{display:grid;gap:18px;margin-top:22px}
.plf{background:#fff;border:2px solid #23332B;padding:16px;display:grid;gap:12px}
.plf input[type=range]{width:100%;accent-color:#D2462B;height:32px}
.plf output{font-size:24px;font-weight:700;color:#D2462B}
.plf fieldset{border:none}.plf legend{font-weight:700;margin-bottom:6px}
.plf fieldset label,.chk{display:block;margin-bottom:6px}
.plf input[type=radio],.chk input{position:absolute;opacity:0}
.plf fieldset span,.chk span{display:block;border:2px solid #d3c6a8;padding:10px 12px;cursor:pointer;background:#faf7f0}
.plf fieldset span b{font-family:"Yusei Magic",sans-serif;font-weight:400;font-size:18px;margin-right:8px}
.plf input:checked+span{border-color:#D2462B;background:#fbe9e4}
.plf input:focus-visible+span{outline:3px solid #23332B}
.plr{background:#23332B;color:#F3EEE4;padding:18px}
.sum b{font-family:"Yusei Magic",sans-serif;font-weight:400;font-size:52px;color:#E0A526;margin:0 4px}
.sum small{display:block}
#room{font-size:18px;font-weight:700;margin-top:6px}
.plr .cap{color:#cfd8cf}
@media(min-width:760px){.mgrid,.pl{grid-template-columns:1.1fr 1fr;align-items:start}}
@media(max-width:600px){.tanz{grid-template-columns:repeat(5,1fr)}.tz b{font-size:15px}.tz{min-height:150px}}
""",
 js="""(function(){const n=document.getElementById("pn"),o=document.getElementById("pno"),ext=document.getElementById("ext");
function upd(){const c=document.querySelector("input[name=crs]:checked"),k=+n.value,p=+c.value+(ext.checked?500:0);o.textContent=k;
document.getElementById("tot").textContent=(k*p).toLocaleString();
document.getElementById("room").textContent=k<=4?"テーブル席、またはカウンター":k<=12?"掘りごたつ席・テーブル席（表示例）":"席をつなげてご案内（要相談・表示例）";
document.getElementById("det").textContent=`${c.dataset.k}コース ${c.dataset.n}品・お飲み物つき${+c.dataset.h+(ext.checked?30:0)}分 × ${k}名`;}
document.querySelector(".plf").addEventListener("input",upd);upd();})();""",
)

SORA = dict(eyebrow="KOMAYA — OKONOMIYAKI", tate="鉄板の、その先へ。", wm={"scene": "Okonomiyaki", "menu": "Menu", "enkai": "Enkai", "kanji": "Kanji", "access": "Welcome"}, dark="#17243A", card="#FAF4E4")


# --- 参考デモ（Cafe Sora）と同じ並びにする ---
from sora_struct import strengths as _st, restructure as _rs
_w = work("生地は、<br>出汁から。", photo("img/m1.webp", "お好み焼きのイメージ写真", 900, 600), [("出汁", "生地に出汁を効かせています。"), ("具材", "キャベツやお好みの具を合わせて。"), ("鉄板", "自分で焼いて、できたてを。")], "こだわりの内容は、お店の実際のやり方に合わせて書き直します。")
G["sections"] = _rs(G["sections"] + [_w, _st("当店の強みは、<br>この3つです。", "派手なことはしません。代わりに、この3つを毎日続けています。", [('生地', '出汁の効いた、<br>お好み焼き。', '生地に出汁を効かせたお好み焼きと、<br>もんじゃ焼きをお出ししています。', 'img/m1.webp', 'お好み焼きのイメージ写真'), ('焼き方', '自分で焼く、<br>鉄板のお楽しみ。', 'テーブルの鉄板で、ご自分のペースで焼けます。<br>焼き方はスタッフにお尋ねください。', 'img/m2.webp', 'お好み焼きのイメージ写真'), ('席', 'テーブル、掘りごたつ、<br>カウンター。', '人数やお好みに合わせて席をお選びいただけます。<br>志村三丁目駅から徒歩1分ほどです。', 'img/m3.webp', 'お好み焼きのイメージ写真')])])
SORA["wm"] = {**SORA.get("wm", {}), "strengths": "Strengths", "seats": "Seats"}

SORA["css"] = 'body{background:#E7E0CE}.scene,.str{background:#EDE6D4}.s-band{background-image:repeating-linear-gradient(90deg,rgba(23,36,58,.16) 0 14px,transparent 14px 28px)}'
SORA["dark_sections"] = ['work', 'seats', 'faq']
SORA["dark_sections"] = ['work', 'seats', 'faq']

SORA["dark_sections"] = []
SORA["css"] += ".work,.rv{background:#D9CDB0}"

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 kanban={"title": "まずは、この3つを。", "lead": "お店の定番を、表示例としてご紹介します。",
         "items": [("豚玉", "880円", "定番の豚玉。出汁の効いた生地に、ソースとマヨネーズで。", "img/m1.webp", "お好み焼きのイメージ写真"),
                   ("もんじゃ", "1,050円", "自分で土手をつくって焼く、もんじゃ焼き。", "img/m2.webp", "お好み焼きのイメージ写真（別カット）"),
                   ("ミックス玉", "1,100円", "豚・イカ・えびなどを合わせた、ボリュームのある一枚。", "img/m3.webp", "お好み焼きのイメージ写真")],
         "more": ("#menu", "品書きをすべて見る")},
 story={"title": "お好み焼きは、<br>焼き方で味が変わります。", "lead": "鉄板の上で、ひと手間ずつ楽しむ一品です。",
        "src": "img/m1.webp", "alt": "お好み焼きのイメージ写真",
        "steps": [("起", "生地を鉄板に広げると、出汁の香りがふわりと立ちます。"),
                  ("承", "片面がこんがり焼けたら、ヘラでひっくり返します。"),
                  ("転", "ソースを塗って、マヨネーズをかけます。"),
                  ("結", "最後に青のりとかつお節をのせて、できあがりです。")]},
 anshin={"title": "ご来店の前に", "lead": "お一人から、グループまで。",
         "tags": ["自分で焼くスタイル", "お一人でもOK", "掘りごたつあり", "テーブル席あり", "カウンターあり"],
         "rows": [("席", "テーブル席・掘りごたつ・カウンター（席数はお店にご確認ください）"), ("焼き方", "自分で焼くスタイルです。"),
                  ("営業時間", "17:00〜23:30（L.O.23:00）"), ("定休日", "月曜・第3火曜"),
                  ("お支払い・ご予約", "お店にご確認ください")],
         "notes": ["人数が多い時は、ご予約の時にお知らせください。", "遅刻や変更は、お電話でご連絡ください。", "※ご来店の前に、営業時間・定休日をお店にご確認ください。"]},
 people={"title": "鉄板を守るのは、<br>この人です。", "lead": "店主の紹介（表示例）。実際の内容に差し替えます。",
         "items": [{"ini": "店", "role": "店主", "name": "（店主名）", "stats": [("—", "年", "経験年数（表示例）"), ("—", "枚", "1日に焼く枚数（表示例）"), ("1", "枚", "一枚一枚、心を込めて")],
                    "quals": ["調理師", "食品衛生責任者"], "msg": "出汁の効いた生地を、できたてで楽しんでください。（表示例）"}]},
 updates={"title": "お店の、<br>おすすめ。", "lead": "表示例のおすすめです。",
          "items": [("12.01", "おすすめ", "グループでのご来店は、事前にご相談ください", "img/kanji.webp", "鉄板で焼いたお好み焼きのイメージ写真"),
                    ("11.20", "定番", "出汁の効いた豚玉を、鉄板で", "img/m3.webp", "お好み焼きのイメージ写真"),
                    ("11.03", "定番", "もんじゃ焼きも、自分で焼いて", "img/m1.webp", "お好み焼きのイメージ写真")]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'washi', 'pat': 'asanoha', 'alt': 'kikko', 'dark': 'wood', 'darkpat': 'asanoha', 'glow': 'transparent', 'op': '.09'}


# =====================================================================
# 店舗固有の差し替え（ここだけ書き換える。上のお手本の中身は削らない）
#   差し替えてよいもの：店名・地域・ジャンル語・マップ/座標・分かっている住所/電話/営業時間
#   差し替えないもの  ：品書き・価格・店主紹介・強み等のサンプル内容（build が「表示例」注記を付ける）
# =====================================================================
G.update(
    area_line="板橋区志村　お好み焼き・もんじゃ焼き",      # FVの小さな地域行
    name_small="お好み焼き",                          # 店名を2行にする時の上の行（不要なら "" ）
    name_big="こまや",                      # 店名（一番目立たせる）
    title_genre="お好み焼き・もんじゃ焼き",
    description="板橋区志村のお好み焼き・もんじゃ焼き「お好み焼き こまや」のご案内（営業用サンプル）。",
    share_title="お好み焼き こまや（板橋区志村）",
)
# お手本の架空店舗の言葉 → この店の言葉（HTML全体を置換。長い語を先に）。名前・地域は build が自動でも置換する
SUBS = []
