"""実店舗デモ：demo-lp/2026-12-05/asukachan-toda-zxut（お手本 genres/izakaya.py の全コピーから作成）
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
OUT = "demo-lp/2026-12-05/asukachan-toda-zxut"
TEMPLATE = "izakaya"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

kd = "".join(K.defs)
def grab(sym):
    i = kd.index(f'<symbol id="{sym}"'); return kd[i:kd.index("</symbol>", i) + 9]
def grad(tag):
    i = kd.index(f'id="{tag}"'); st = kd.rfind("<", 0, i); en = kd.index("Gradient>", i) + 9; return kd[st:en]

defs = ("".join(grad(t) for t in ["gS", "gBowl", "gBroth", "gLan", "gBeer", "gPlate", "gK"]) +
 '<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="2"/></filter>'
 + grab("motsuni") + grab("beer") + grab("chochin").replace("やきとん", "大衆酒場")
 + '<radialGradient id="gKara" cx=".4" cy=".35" r=".75"><stop offset="0" stop-color="#E9A24C"/><stop offset=".7" stop-color="#B8652A"/><stop offset="1" stop-color="#7A3A14"/></radialGradient>'
 + '<symbol id="karaage" viewBox="0 0 200 140"><ellipse cx="100" cy="112" rx="90" ry="22" fill="url(#gPlate)" stroke="#2a2a2a" stroke-opacity=".2"/>' + "".join(f'<path d="{blob(x,y,24,18,11,.2,s)}" fill="url(#gKara)"/>' for x, y, s in [(70,92,1),(110,96,2),(90,74,3),(132,80,4)]) + '<path d="M150 98l26-10-6 18z" fill="#F4E04D"/><path d="M40 104q14-10 28-2" stroke="#7FB24A" stroke-width="6" fill="none" stroke-linecap="round"/></symbol>'
 + '<symbol id="sashimi" viewBox="0 0 200 140"><path d="M14 100q86 40 172 0l-8 16q-78 30-156 0z" fill="#2a2a2a"/><ellipse cx="100" cy="98" rx="86" ry="28" fill="#3a3a3a"/>' + "".join(f'<path d="M{x} {y}l26-14 8 22-26 10z" fill="{c}" stroke="#fff" stroke-opacity=".3"/>' for x, y, c in [(40,92,"#D9443A"),(62,88,"#D9443A"),(96,84,"#F4C6B8"),(118,82,"#F4C6B8"),(140,90,"#E9A57A")]) + '<path d="M70 106q30 6 60 0" stroke="#fff" stroke-width="6" stroke-linecap="round"/><circle cx="160" cy="104" r="7" fill="#8DBF4A"/></symbol>'
 + '<symbol id="edamame" viewBox="0 0 200 140"><ellipse cx="100" cy="110" rx="70" ry="20" fill="#E9E1D0" stroke="#2a2a2a" stroke-opacity=".2"/>' + "".join(f'<path d="M{x} {y}q14-12 30-4q-4 14-30 4z" fill="#7FB24A" stroke="#4E7E2A" transform="rotate({a} {x} {y})"/>' for x, y, a in [(60,96,-20),(80,88,10),(100,98,-5),(118,86,15),(90,104,25),(124,100,-15),(70,106,5)]) + '</symbol>'
 + '<symbol id="noren2" viewBox="0 0 300 90"><rect x="0" y="0" width="300" height="10" fill="#5a3a20"/>' + "".join(f'<path d="M{6+i*74} 10h70v70q-35 8-70 0z" fill="#23332B"/>' for i in range(4)) + '<text x="150" y="62" text-anchor="middle" font-family="Yusei Magic,sans-serif" font-size="34" fill="#F3EEE4" letter-spacing="40">酒肴処</text></symbol>'
)

hero = ('<svg class="hero-ill" viewBox="0 0 360 280" role="img" aria-label="赤提灯とのれんのかかった酒場の店先と、カウンターの煮込みとビールのイメージイラスト"><rect x="0" y="0" width="360" height="280" fill="#16201B"/>'
        '<radialGradient id="glow" cx=".5" cy=".4" r=".6"><stop offset="0" stop-color="#E0A526" stop-opacity=".45"/><stop offset="1" stop-color="#E0A526" stop-opacity="0"/></radialGradient><rect width="360" height="280" fill="url(#glow)"/>'
        '<g filter="url(#rough)"><use href="#noren2" x="30" y="10" width="300" height="90"/><use href="#chochin" x="0" y="0" width="60" height="114" class="sway"/><use href="#chochin" x="300" y="0" width="60" height="114" class="sway"/>'
        '<rect x="0" y="204" width="360" height="76" fill="#8B5A2B"/><path d="M0 204h360" stroke="#C9A06A" stroke-width="4"/>'
        '<use href="#motsuni" x="40" y="132" width="150" height="105"/><use href="#beer" x="214" y="112" width="80" height="116"/><use href="#edamame" x="250" y="190" width="110" height="77"/></g>'
        '<g class="steam" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="3"><path d="M96 136q-8-12 0-24t0-24"/><path d="M130 132q-8-12 0-24t0-24"/></g></svg>')

TANZ = [("もつ煮込み", "418"), ("ポテトサラダ", "330"), ("唐揚げ", "528"), ("刺身三点盛り", "880"), ("だし巻き玉子", "440"), ("枝豆", "308"), ("冷やしトマト", "330"), ("厚揚げ焼き", "385"), ("ハムカツ", "418"), ("〆の焼きおにぎり", "330")]
tanz_html = '<div class="tanz">' + "".join(f'<div class="tz"><b>{n}</b><span>{p}円</span></div>' for n, p in TANZ) + '</div>'
board = ('<div class="board"><h3>おすすめ</h3><ul><li>寒ぶりの刺身<span>時価</span></li><li>白子ポン酢<span>660円</span></li><li>牡蠣フライ<span>748円</span></li></ul><p>※黒板は表示例です。LINEで写真を送っていただければ毎日更新できます</p></div>')
def dish(label, sym):
    return f'<svg viewBox="0 0 200 140" role="img" aria-label="{label}のイメージイラスト"><g filter="url(#rough)"><use href="#{sym}"/></g></svg>'
menu = sec("menu", "menu", h2("品書き", "壁の短冊がそのまま品書き。一品300円台から、何品でも頼みやすく。") +
  '<div class="mgrid"><div>' + tanz_html + '</div><div>' + board +
  '<div class="dishes"><figure>' + photo(U("photo-1496113811466-78d040e80004"), "ソースをかけた肉料理のイメージ写真", 600, 450) + '<figcaption>名物 もつ煮込み</figcaption></figure><figure>' + photo(U("photo-1788931285595-d54b16c88cf4"), "かごに盛った唐揚げのイメージ写真", 600, 450) + '<figcaption>唐揚げ</figcaption></figure><figure>' + photo(U("photo-1758384075930-6e3835d22b1d"), "マグロ・サーモン・エビの刺身盛り合わせのイメージ写真", 600, 450) + '<figcaption>刺身三点盛り</figcaption></figure></div>' + PCAP +
  '</div></div><p class="cap">価格はすべて税込です。</p>', dark=True)

COURSES = [("竹", "竹コース", 3500, 7, 120), ("松", "松コース", 4500, 8, 150), ("特", "特選コース", 5500, 9, 150)]
planner = sec("planner", "enkai", h2("宴会の、<br>見積もりをしてみる。", "人数とコースを選ぶと、合計とおすすめの席が出ます。幹事さんの下調べにどうぞ。") +
  '<div class="pl"><div class="plf"><label for="pn">人数　<output id="pno">10</output>名</label><input type="range" id="pn" min="2" max="40" value="10">'
  '<fieldset><legend>コース</legend>' + "".join(f'<label><input type="radio" name="crs" value="{p}" data-n="{n}" data-h="{h}" data-k="{k}"{" checked" if k == "松" else ""}><span><b>{nm}</b>{p:,}円・{n}品・飲み放題{h}分</span></label>' for k, nm, p, n, h in COURSES) +
  '</fieldset><label class="chk"><input type="checkbox" id="ext"><span>飲み放題を30分延長（+500円/人）</span></label></div>'
  '<div class="plr" aria-live="polite"><p class="sum"><small>合計（税込）</small><b id="tot">45,000</b>円</p><p id="room">2階座敷（最大24名）</p><p id="det"></p><p class="cap">金額は表示例です。実際のコース内容・料金はお店にご確認ください。</p></div></div>')

plan_svg = ('<svg viewBox="0 0 340 230" role="img" aria-label="1階と2階の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#23332B" stroke-width="2"><rect x="8" y="8" width="160" height="200"/><rect x="176" y="8" width="156" height="200"/>'
            '<path d="M30 30h110v40" stroke-width="10" stroke="#C9A06A"/><rect x="28" y="110" width="50" height="40" fill="#efe6d4"/><rect x="96" y="110" width="50" height="40" fill="#efe6d4"/><path d="M60 208v-12h44v12" stroke="#D2462B"/>'
            '<rect x="194" y="30" width="120" height="70" fill="#e5dcc6"/><rect x="194" y="120" width="120" height="66" fill="#e5dcc6"/><path d="M254 30v70M254 120v66" stroke-dasharray="4 4"/></g>'
            '<g font-family="Zen Kaku Gothic New,sans-serif" font-size="12" fill="#23332B"><text x="86" y="92" text-anchor="middle">カウンター 9席</text><text x="86" y="170" text-anchor="middle">テーブル 4名×2</text><text x="82" y="188" fill="#D2462B" text-anchor="middle">入口</text>'
            '<text x="254" y="70" text-anchor="middle">座敷A（〜12名）</text><text x="254" y="158" text-anchor="middle">座敷B（〜12名）</text><text x="254" y="202" text-anchor="middle">2階・つなげて24名</text><text x="88" y="24" text-anchor="middle">1階</text></g></svg>')

C = dict(main="#1F2F45", main2="#2A3F5C", paper="#E7E0CE", wood="#D6CBB0", acc="#D2462B", ink="#1A1A18", gold="#E0A526", line="#d0c3a3", on="#F3EEE4", sub="#575a63")
# 写真（2026-11-22 方針：トップは写真、ほかもフリー写真。Gemini画像ができたら img/hero-*.webp を差し替える）
def U(i, w=900, h=600):
    return f"https://images.unsplash.com/{i}?auto=format&fit=crop&w={w}&h={h}&q=70"
_L = "Unsplash License（商用利用可・クレジット不要）"

IMAGES = [{'use': 'トップ', 'url': 'img/hero-wide.webp, img/hero-tall.webp', 'source': 'Unsplash', 'page': 'https://unsplash.com/photos/skewers-and-drinks-on-a-wooden-table-L57f63Hlldw', 'license': 'Unsplash License（商用利用可・クレジット不要）'},
          {'use': '幹事さんへ（宴会料理）', 'url': 'img/kanji.webp', 'source': 'Unsplash', 'page': 'https://unsplash.com/photos/a-white-plate-topped-with-meat-and-vegetables-EoB2StfEMvw', 'license': 'Unsplash License（商用利用可・クレジット不要）'}]
IMAGES += [{"use": "名物（もつ煮込みのイメージ）", "url": "https://images.unsplash.com/photo-1496113811466-78d040e80004", "source": "Unsplash", "page": "https://unsplash.com/s/photos/izakaya-food（検索結果から選定）", "license": _L}, {"use": "名物（唐揚げ）", "url": "https://images.unsplash.com/photo-1788931285595-d54b16c88cf4", "source": "Unsplash", "page": "https://unsplash.com/s/photos/karaage（検索結果から選定）", "license": _L}, {"use": "名物（刺身）", "url": "https://images.unsplash.com/photo-1758384075930-6e3835d22b1d", "source": "Unsplash", "page": "https://unsplash.com/s/photos/sashimi-platter（検索結果から選定）", "license": _L}]
kanji_ph = photo("img/kanji.webp", "白い器に盛った宴会料理（焼き魚と玉子焼き）のイメージ写真")

G = dict(
 place=place, hero_alt="酎ハイのジョッキと唐揚げ・焼き鳥の串が並ぶテーブルのイメージ写真", title_genre="居酒屋・宴会", description="浜松・千歳町の大衆酒場「まるよし」。名物のもつ煮込みと一品料理、2階座敷で最大24名様の宴会も。",
 fonts_href="https://fonts.googleapis.com/css2?family=Yusei+Magic&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap",
 font_head='"Yusei Magic",sans-serif', font_body='"Zen Kaku Gothic New",sans-serif', name_weight=400, colors=C,
 tex=dict(paper=fibers(.55,.45,.33), wood=grain_wood(.5,.34,.16,.5), main=noise(1,1,1,.06,".6",11), alt=stripes("#D2462B", .05, 12)),
 defs=defs, ticker=["ハッピーアワー　平日16時〜18時は生ビール半額（表示例）", "忘年会のご予約受付中（表示例）"],
 area_line="浜松・千歳町　一品300円台からの大衆酒場", name_small="大衆酒場", name_big="まるよし",
 catch="仕事帰りの一杯から、<br>会社の宴会まで。<br>赤提灯が目印です。", hero=hero, btn2=("#enkai", "宴会の見積もり"),
 nav=[("#menu", "品書き", "menu"), ("#enkai", "宴会", "talk"), ("#reserve", "ご予約", "cal"), ("#access", "営業時間", "pin")],
 share_title="大衆酒場 まるよし（浜松の居酒屋）", schema="Restaurant",
 sections=[
  scene("今夜は、<br>どんな飲み会に。", "一人でふらっと、から、40名様の宴会まで。", [("一人で", "カウンターで<br>さくっと", "#seats"), ("仲間と", "テーブルで<br>わいわい", "#seats"), ("会社の宴会", "2階座敷<br>最大24名", "#enkai"), ("早い時間に", "ハッピー<br>アワー", "#reserve")]),
  menu, planner,
  space("席のご案内", plan_svg, [("1階カウンター", "9席。一人飲みにどうぞ。"), ("1階テーブル", "4名様×2卓。"), ("2階座敷", "12名様×2部屋。つなげて最大24名様。貸切は40名様までご相談ください。")]),
  greeting("ごあいさつ", ["駅から少し歩いた路地で、", "毎晩、赤提灯を灯しています。", "煮込みは開店のときから同じ鍋で。", "仕事帰りにふらっと一杯、", "それくらいの気軽さで来てもらえたら", "うれしいです。"], "店主", "まるよし", None, vertical=False),
  review(place, ["名物がはっきり", "一品が手ごろ", "宴会にも使える"]),
  flow("kanji", "幹事さんへ", "予約から当日までの流れです。分からないことはお電話でどうぞ。", kanji_ph, "",
       [("人数とコースを決める", "上の見積もりで目安を出して、お電話かネットでご予約ください。"), ("前日までに人数の確定", "人数の変更は前日までにご連絡ください。"), ("当日", "お会計はまとめても、個別でも。領収書も出せます。")]),
  reserve("席のご予約", "日にち・人数・時間を選ぶだけ。当日のご予約は18時まで受け付けるイメージです。", line_text="おすすめの黒板や、臨時休業をお知らせ。"),
  news([("12月01日", "忘年会・新年会のご予約を承ります。"), ("11月15日", "牡蠣フライ、始めました。"), ("11月01日", "平日16時〜18時はハッピーアワー。")], "店休日（毎週火曜）"),
  faq([("定休日はいつですか？", "毎週火曜日です。"), ("一人でも入れますか？", "はい、カウンター席がございます。"), ("何名まで宴会できますか？", "2階座敷で最大24名様、貸切は40名様までご相談ください。"),
       ("飲み放題だけ頼めますか？", None), ("たばこは吸えますか？", None), ("子ども連れでも大丈夫ですか？", None), ("駐車場はありますか？", None), ("カードや電子マネーは使えますか？", None)]),
  access(place, "最寄り駅からの道順は、お店に確認して記入します", "%E5%9F%BC%E7%8E%89%E7%9C%8C%E6%88%B8%E7%94%B0%E5%B8%82%E4%B8%8A%E6%88%B8%E7%94%B0%EF%BC%91%E4%B8%81%E7%9B%AE%EF%BC%92%EF%BC%90%E2%88%92%EF%BC%91"),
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
document.getElementById("room").textContent=k<=8?"1階テーブル、またはカウンター":k<=12?"2階座敷（1部屋・最大12名）":k<=24?"2階座敷（2部屋つなげて最大24名）":"貸切でのご案内（最大40名・要相談）";
document.getElementById("det").textContent=`${c.dataset.k}コース ${c.dataset.n}品・飲み放題${+c.dataset.h+(ext.checked?30:0)}分 × ${k}名`;}
document.querySelector(".plf").addEventListener("input",upd);upd();})();""",
)

SORA = dict(eyebrow="ASUKACHAN — IZAKAYA", tate="赤提灯の、その先へ。", wm={"scene": "Sakaba", "menu": "Menu", "enkai": "Enkai", "kanji": "Kanji", "access": "Welcome"}, dark="#17243A", card="#FAF4E4")


# --- 参考デモ（Cafe Sora）と同じ並びにする ---
from sora_struct import strengths as _st, restructure as _rs
_w = work("仕込みは、<br>毎日、朝から。", photo("https://images.unsplash.com/photo-1496113811466-78d040e80004?auto=format&fit=crop&w=900&h=600&q=70", "小鉢と一品料理が並ぶ居酒屋のイメージ写真", 900, 600), [("仕入れ", "魚と野菜は、その日に入るものを。"), ("仕込む", "煮込みは前の日から、じっくり。"), ("出す", "注文を受けてから、一品ずつ。")], "仕込みの内容は、お店の実際のやり方に合わせて書き直します。")
G["sections"] = _rs(G["sections"] + [_w, _st("当店の強みは、<br>この3つです。", "派手なことはしません。代わりに、この3つを毎日続けています。", [('品数', '一品300円台から、<br>何品でも。', '壁の短冊がそのまま品書き。<br>少しずつ、いろいろ頼めます。', 'https://images.unsplash.com/photo-1496113811466-78d040e80004?auto=format&fit=crop&w=700&h=760&q=70', '居酒屋の料理のイメージ写真'), ('宴会', '人数が増えても、<br>席を組み替えます。', '6名から30名まで。<br>幹事さんのご相談もお電話でどうぞ。', 'https://images.unsplash.com/photo-1788931285595-d54b16c88cf4?auto=format&fit=crop&w=700&h=760&q=70', '居酒屋の料理のイメージ写真'), ('のれん', '仕事帰りに、<br>ふらっと一杯。', 'ひとりでも入りやすい、カウンター席があります。<br>赤提灯が目印です。', 'https://images.unsplash.com/photo-1758384075930-6e3835d22b1d?auto=format&fit=crop&w=700&h=760&q=70', '居酒屋のイメージ写真')])])
SORA["wm"] = {**SORA.get("wm", {}), "strengths": "Strengths", "seats": "Seats"}

SORA["css"] = 'body{background:#E7E0CE}.scene,.str{background:#EDE6D4}.s-band{background-image:repeating-linear-gradient(90deg,rgba(23,36,58,.16) 0 14px,transparent 14px 28px)}'
SORA["dark_sections"] = ['work', 'seats', 'faq']
SORA["dark_sections"] = ['work', 'seats', 'faq']

SORA["dark_sections"] = []
SORA["css"] += ".work,.rv{background:#D9CDB0}"

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 kanban={"title": "まずは、この3つを。", "lead": "壁の短冊の中から、お店の名物をご紹介します。",
         "items": [("もつ煮込み", "418円", "開店のときから同じ鍋で炊く、名物の煮込みです。", U("photo-1496113811466-78d040e80004", 900, 900), "煮込み料理のイメージ写真"),
                   ("唐揚げ", "528円", "外はカリッと、中はジューシーに。ビールにも合います。", U("photo-1788931285595-d54b16c88cf4", 900, 900), "かごに盛った唐揚げのイメージ写真"),
                   ("刺身三点盛り", "880円", "その日に仕入れた、刺身の三点盛り合わせです。", U("photo-1758384075930-6e3835d22b1d", 900, 900), "刺身の盛り合わせのイメージ写真")],
         "more": ("#menu", "品書きをすべて見る")},
 story={"title": "もつ煮込みは、<br>四口で味が変わります。", "lead": "ひと鍋の味を、少しずつ楽しむ一品です。",
        "src": U("photo-1496113811466-78d040e80004", 900, 1100), "alt": "煮込み料理のイメージ写真",
        "steps": [("起", "まずは汁から。かつおと味噌の香りが、ふわりと立ちます。"),
                  ("承", "もつを一口。やわらかく煮えた食感と、甘辛い味が合わさります。"),
                  ("転", "ねぎをのせて、ひと口。ねぎの香りで、味がすっきり切り替わります。"),
                  ("結", "最後は〆の焼きおにぎりで。汁を残さず、ご飯にからめて締めます。")]},
 anshin={"title": "ご来店の前に", "lead": "一人飲みから、宴会まで。",
         "tags": ["当日予約OK", "一人飲みOK", "個室あり（2階座敷）", "貸切OK（40名様まで）", "飲み放題あり", "カード可"],
         "rows": [("席数", "1階カウンター9席・テーブル4名様×2卓・2階座敷12名様×2部屋"), ("個室・貸切", "2階座敷は、つなげて最大24名様。貸切は40名様までご相談ください。"),
                  ("お支払い", "現金・クレジットカード・電子マネー・QR決済"), ("キャンセル規定", "宴会・貸切は前日までにお電話でご連絡ください。"),
                  ("予約の締め切り", "18時まで（当日は空きがあればお電話で承ります）")],
         "notes": ["宴会は、人数と飲み放題の有無を、ご予約の時にお知らせください。", "当日の遅刻や変更は、お電話でご連絡ください。", "黒板のおすすめは、その日の仕入れで変わります。"]},
 people={"title": "煮込みを炊くのは、<br>この人です。", "lead": "開店からの鍋を、毎日ひとりで見ています。",
         "items": [{"ini": "N", "role": "店主", "name": "ながの", "stats": [("30", "年", "居酒屋での経験"), ("3", "時間", "煮込みを炊く時間"), ("1", "鍋", "開店から使い続ける煮込みの鍋")],
                    "quals": ["調理師", "食品衛生責任者"], "msg": "煮込みは、毎日少しずつ味を足して炊いています。"}]},
 updates={"title": "最近の、<br>お店のこと。", "lead": "宴会のご予約と、黒板の新しいおすすめです。",
          "items": [("12.01", "お知らせ", "忘年会の予約を、2階座敷で承っています", "img/kanji.webp", "白い器に盛った宴会料理（焼き魚と玉子焼き）のイメージ写真"),
                    ("11.20", "季節の新メニュー", "寒ぶりの刺身を、黒板の時価でお出ししています", U("photo-1758384075930-6e3835d22b1d", 600, 600), "刺身の盛り合わせのイメージ写真"),
                    ("11.03", "今日の仕入れ", "朝、もつを下処理して、煮込みの鍋を仕込みました", U("photo-1496113811466-78d040e80004", 600, 600), "煮込み料理のイメージ写真")]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'washi', 'pat': 'asanoha', 'alt': 'kikko', 'dark': 'wood', 'darkpat': 'asanoha', 'glow': 'transparent', 'op': '.09'}


# =====================================================================
# 店舗固有の差し替え（ここだけ書き換える。上のお手本の中身は削らない）
#   差し替えてよいもの：店名・地域・ジャンル語・マップ/座標・分かっている住所/電話/営業時間
#   差し替えないもの  ：品書き・価格・店主紹介・強み等のサンプル内容（build が「表示例」注記を付ける）
# =====================================================================
G.update(
    area_line="埼玉県戸田市上戸田　居酒屋・大衆酒場",      # FVの小さな地域行
    name_small="",                          # 店名を2行にする時の上の行（不要なら "" ）
    name_big="居酒屋あすかちゃん",                      # 店名（一番目立たせる）
    title_genre="居酒屋",
    description="埼玉県戸田市上戸田の居酒屋「居酒屋あすかちゃん」のご案内（営業用サンプル）。",
    share_title="居酒屋あすかちゃん（居酒屋）",
)
# お手本の架空店舗の言葉 → この店の言葉（HTML全体を置換。長い語を先に）。名前・地域は build が自動でも置換する
SUBS = [("MARUYOSHI — TAISHU SAKABA","ASUKACHAN — IZAKAYA"),('aria-hidden="true">N</span><div><small>店主</small><b>ながの</b>','aria-hidden="true">店</span><div><small>店主</small><b>店主（お名前は確認中）</b>')]
