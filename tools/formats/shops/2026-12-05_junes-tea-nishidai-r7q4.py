"""実店舗デモ：demo-lp/2026-12-05/junes-tea-nishidai-r7q4（お手本 genres/cafe.py の全コピーから作成）
お手本の構造・全セクション・機能は削らない。書き換えるのは末尾の「店舗固有の差し替え」ブロックだけ。
トップ画像・メニュー写真など：お手本の img/ と同じ枚数・配置が自動でコピーされる（ジャンルに合う画像）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "food-cafe", "カフェ・喫茶", "飲食店", 50
RESEARCH = ["44APARTMENT", "cafeRob", "CAFE CINNAMON", "カフェ・バッハ", "サラベス", "WASUGAZEN", "伊豆の華", "umie", "森の図書室", "ERIC ROSE",
            "ハスキージェラート", "ヤマとカワ珈琲店", "cafe neuf（時間帯別メニュー）", "カフェHPの必須6ページ（解説記事）"]

import json, pathlib
OUT = "demo-lp/2026-12-05/junes-tea-nishidai-r7q4"
TEMPLATE = "cafe"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="6"/><feDisplacementMap in="SourceGraphic" scale="1.6"/></filter>'
 '<linearGradient id="gCup" x1="0" x2="1"><stop offset="0" stop-color="#e6ded0"/><stop offset=".45" stop-color="#fffdf7"/><stop offset="1" stop-color="#d8cfbf"/></linearGradient>'
 '<radialGradient id="gCof" cx=".45" cy=".4"><stop offset="0" stop-color="#8a5a34"/><stop offset="1" stop-color="#3e2412"/></radialGradient>'
 '<linearGradient id="gTart" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E9B96A"/><stop offset="1" stop-color="#B9782E"/></linearGradient>'
 '<linearGradient id="gToast" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F2D08E"/><stop offset="1" stop-color="#C98A3E"/></linearGradient>'
 '<linearGradient id="gSkyM" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#CFE3E6"/><stop offset="1" stop-color="#F7EBCB"/></linearGradient>'
 '<symbol id="cup" viewBox="0 0 160 120"><ellipse cx="80" cy="108" rx="70" ry="10" fill="#d8cfbf"/><ellipse cx="80" cy="104" rx="62" ry="8" fill="#fffdf7" stroke="#2F4A3A" stroke-width="2"/>'
 '<path d="M118 50c22 0 22 30 0 30" fill="none" stroke="#2F4A3A" stroke-width="7"/><path d="M118 50c22 0 22 30 0 30" fill="none" stroke="#fffdf7" stroke-width="3"/>'
 '<path d="M30 34h96l-8 58q-40 14-80 0z" fill="url(#gCup)" stroke="#2F4A3A" stroke-width="2"/><ellipse cx="78" cy="34" rx="48" ry="9" fill="url(#gCof)" stroke="#2F4A3A" stroke-width="2"/>'
 '<path d="M56 32q22 6 44-2" stroke="#d9b48a" stroke-width="2" fill="none" opacity=".7"/><path d="M40 60h76" stroke="#D8A23A" stroke-width="5"/></symbol>'
 '<symbol id="tart" viewBox="0 0 160 110"><ellipse cx="80" cy="96" rx="72" ry="12" fill="#fffdf7" stroke="#2F4A3A" stroke-width="2"/><path d="M20 70l100-40 22 30-8 22-106 0z" fill="url(#gTart)" stroke="#2F4A3A" stroke-width="2"/>'
 '<path d="M20 70l100-40 22 30z" fill="#F6E6C2" stroke="#2F4A3A" stroke-width="2"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="#2F4A3A" stroke-width="1"/>' for x, y, r, c in [(64,58,7,"#C73B4A"),(82,52,6,"#C73B4A"),(100,46,7,"#5C3A7A"),(112,54,6,"#C73B4A"),(92,60,5,"#5C3A7A")]) + '<path d="M80 40l8-8 4 6" fill="#6E9A4E"/></symbol>'
 '<symbol id="toast" viewBox="0 0 160 110"><ellipse cx="80" cy="96" rx="72" ry="12" fill="#fffdf7" stroke="#2F4A3A" stroke-width="2"/><path d="M34 88V44q0-22 46-22t46 22v44z" fill="url(#gToast)" stroke="#2F4A3A" stroke-width="2"/>'
 '<path d="M44 84V48q0-16 36-16t36 16v36z" fill="#FBEBC6"/><rect x="64" y="50" width="30" height="18" rx="3" fill="#F7D96A" stroke="#d6b23a"/><path d="M50 60h20M90 76h18" stroke="#e6c992" stroke-width="2"/></symbol>'
 '<symbol id="plant" viewBox="0 0 80 120"><path d="M20 80h40l-6 36H26z" fill="#C9A06A" stroke="#2F4A3A" stroke-width="2"/>' + "".join(f'<path d="M40 82C{a} {b} {c} {d} {e} {f}" fill="none" stroke="#5E8A4A" stroke-width="3"/><ellipse cx="{e}" cy="{f}" rx="9" ry="5" fill="#7FAF62" transform="rotate({g} {e} {f})"/>' for a, b, c, d, e, f, g in [(36,60,20,50,14,36,-30),(42,56,56,40,64,26,30),(40,50,40,30,40,12,90),(38,70,24,70,16,62,-10),(44,70,58,66,66,56,20)]) + '</symbol>'
 '<symbol id="roaster" viewBox="0 0 200 160"><rect x="40" y="30" width="110" height="80" rx="40" fill="#2F4A3A" stroke="#1d2e24" stroke-width="3"/><circle cx="95" cy="70" r="22" fill="#D8A23A" stroke="#1d2e24" stroke-width="3"/><circle cx="95" cy="70" r="10" fill="#3e2412"/>'
 '<rect x="80" y="4" width="30" height="28" fill="#8f979c" stroke="#1d2e24" stroke-width="2"/><path d="M60 110v40M130 110v40" stroke="#1d2e24" stroke-width="6"/><ellipse cx="160" cy="130" rx="34" ry="10" fill="#8f979c" stroke="#1d2e24" stroke-width="2"/>'
 + "".join(f'<ellipse cx="{x}" cy="{y}" rx="5" ry="3.5" fill="#5a3418" transform="rotate({a} {x} {y})"/>' for x, y, a in [(146,126,20),(158,124,-10),(170,128,30),(152,132,-20),(166,133,10),(176,124,0)]) + '</symbol>'
)

hero = ('<svg class="hero-ill" viewBox="0 0 360 280" role="img" aria-label="テーブルに置かれたドリンクのイメージイラスト"><g filter="url(#rough)">'
        '<rect x="40" y="10" width="280" height="190" rx="140" ry="140" fill="url(#gSkyM)" stroke="#2F4A3A" stroke-width="4"/><path d="M180 10v190M40 110h280" stroke="#2F4A3A" stroke-width="4"/>'
        '<path d="M60 40l40 160M110 30l30 170" stroke="#fff" stroke-width="10" opacity=".35"/>'
        '<rect x="0" y="196" width="360" height="84" fill="#C9A06A"/><path d="M0 196h360" stroke="#2F4A3A" stroke-width="4"/><path d="M0 230h360M0 258h360" stroke="#b08a55" stroke-opacity=".5"/>'
        '<use href="#plant" x="250" y="96" width="80" height="120"/><use href="#cup" x="30" y="150" width="160" height="120"/><use href="#tart" x="170" y="176" width="140" height="96"/></g>'
        '<g class="steam" fill="none" stroke="#fff" stroke-width="3" stroke-opacity=".9"><path d="M96 168q-8-12 0-24t0-24"/><path d="M120 164q-8-12 0-24t0-24"/></g></svg>')

def ill(label, sym, w=160, h=110):
    return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}のイメージイラスト"><g filter="url(#rough)"><use href="#{sym}"/></g></svg>'

TIMES = [("asa", "ミルク系", "タピオカ", "ミルクティー系", [("黒糖タピオカミルク", "480円", "毎日数量限定の人気"), ("烏龍マキアート", "420円", "チーズフォームをのせて"), ("抹茶マキアート", "420円", "")], "#CFE3E6"),
         ("hiru", "フルーツ", "生の果物", "フルーツティー", [("生グレープフルーツティー", "460円", "旬のフルーツを生のまま"), ("丸ごとライムティー", "460円", "")], "#F7E3A6"),
         ("gogo", "ストレート", "紅茶・烏龍", "お茶とスムージー", [("芳醇紅茶", "370円", ""), ("炭焼き烏龍", "370円", ""), ("パールマンゴココナッツスムージー", "500円", "")], "#F2C7A0")]
toki = sec("toki", "toki", h2("お茶の種類で、<br>選べます。", "ミルクティー、フルーツティー、ストレートティー。気分に合わせて開きます。") +
  '<div class="tabs" role="tablist">' + "".join(f'<button type="button" role="tab" id="t-{k}" aria-controls="p-{k}" aria-selected="false" data-c="{c}"><b>{n}</b><small>{t}</small></button>' for k, n, t, _, _, c in TIMES) + '</div>' +
  "".join(f'<div class="tpanel" role="tabpanel" id="p-{k}" aria-labelledby="t-{k}" hidden><h3>{lab}</h3><ul>' + "".join(f'<li><span>{a}</span><span class="dl"></span><span>{b}</span>' + (f'<small>{c2}</small>' if c2 else "") + '</li>' for a, b, c2 in items) + '</ul></div>' for k, n, t, lab, items, c in TIMES) +
  '<p class="note">品名と価格は表示例です。お店の実際のメニューに合わせて書き直します。</p>')

work_svg = ('<svg viewBox="0 0 340 200" role="img" aria-label="店内の茶葉とポットのイメージイラスト"><rect width="340" height="200" fill="#F7F3EA"/><g filter="url(#rough)"><use href="#roaster" x="20" y="20" width="220" height="176"/><use href="#plant" x="250" y="70" width="80" height="120"/></g>'
            '<g class="steam" fill="none" stroke="#9a8f7c" stroke-width="3" stroke-opacity=".6"><path d="M110 24q-8-12 0-24"/></g></svg>')

plan_svg = ('<svg viewBox="0 0 340 220" role="img" aria-label="店内の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#2F4A3A" stroke-width="2"><rect x="8" y="8" width="324" height="190" rx="12"/>'
            '<path d="M20 20h300" stroke="#9fc6cc" stroke-width="8"/><rect x="230" y="120" width="90" height="66" fill="#efe6d4"/><path d="M40 198v-14h50v14" stroke="#D8A23A"/></g>'
            '<path d="M40 44h170" stroke="#2F4A3A" stroke-width="16" stroke-linecap="round" stroke-dasharray="0 34"/><path d="M40 44h170" stroke="#fff" stroke-width="12" stroke-linecap="round" stroke-dasharray="0 34"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="16" fill="#efe6d4" stroke="#2F4A3A" stroke-width="2"/>' for x, y in [(60,110),(130,110),(200,110),(60,160),(130,160)]) +
            '<g font-family="Zen Maru Gothic,sans-serif" font-size="12" fill="#2F4A3A"><text x="125" y="72" text-anchor="middle">カウンター席</text><text x="275" y="158" text-anchor="middle">受け渡し口</text><text x="65" y="176" text-anchor="middle" fill="#B07A1E">入口</text><text x="275" y="40" text-anchor="middle">メトロード西台</text></g></svg>')

C = dict(main="#2F4A3A", main2="#3C5C49", paper="#EEF0E0", wood="#DDE3C6", acc="#B5761C", ink="#22302A", gold="#D8A23A", line="#d6cfb4", on="#F7F3EA", sub="#5f6b62")
# 写真（2026-11-22 方針：トップは写真、ほかもフリー写真。Gemini画像ができたら img/hero-*.webp を差し替える）
IMAGES = [{"use": "トップ・メニュー・こだわり", "url": "img/hero-wide.webp, img/hero-tall.webp, img/m1.webp, img/m2.webp, img/m3.webp, img/work.webp", "source": "Cloudflare Workers AI (FLUX.1 schnell)", "license": "Apache-2.0（AI生成。同じ1枚を切り出して使用）"}]
def U(i, w=900, h=600):
    return f"https://images.unsplash.com/{i}?auto=format&fit=crop&w={w}&h={h}&q=70"
work_ph = photo("img/work.webp", "木のカウンターに並ぶドリンクのイメージ写真")

G = dict(
 place=place, hero_alt="木のカウンターに並ぶ、フルーツティーとタピオカミルクティーのイメージ写真", title_genre="台湾茶・フルーツティー・タピオカ", description="板橋区・西台のドリンクスタンド「六月居 JUNE'S TEA」のご案内（営業用サンプル）。台湾から取り寄せたお茶と旬のフルーツで仕上げるフルーツティー・タピオカミルクティー。西台駅から徒歩約1分、メトロード西台。",
 fonts_href="https://fonts.googleapis.com/css2?family=Klee+One:wght@600&family=Kaisei+Decol:wght@700&family=Zen+Maru+Gothic:wght@400;500;700&display=swap",
 font_head='"Klee One",serif', font_body='"Zen Maru Gothic",sans-serif', font_name='"Kaisei Decol",serif', name_weight=700, colors=C, radius="14px",
 tex=dict(paper=noise(.5,.45,.35,.06,".8",4), wood=noise(.5,.4,.25,.08,".7",6), main=dots("#fff", .06, 22, 1.6), alt=dots("#2F4A3A", .06, 20, 1.4)),
 defs=defs, area_line="板橋区・西台　台湾茶とフルーツティー", name_small="台湾ドリンク・", name_big="六月居",
 catch="台湾のお茶と、<br>旬のフルーツを、一杯に。", hero=hero, btn2=("#toki", "ドリンクを見る"), fixed2=("#reserve", "取り置き"),
 nav=[("#toki", "品書き", "menu"), ("#reserve", "取り置き", "bag"), ("#seats", "お席", "seat"), ("#access", "営業時間", "pin")],
 share_title="六月居 JUNE'S TEA（板橋区・西台のドリンクスタンド）", schema="CafeOrCoffeeShop",
 sections=[
  scene("どんなふうに<br>過ごしますか。", "お仕事帰りに、お買い物の合間に、おみやげに。", [("仕事帰りに", "ひと息の<br>一杯", "#menu", ICONS["first"]), ("ひとりで", "カウンターで<br>ひと休み", "#seats", ICONS["seat"]), ("友だちと", "おそろいの<br>タピオカ", "#menu", ICONS["talk"]), ("持ち帰りに", "ドリンクの<br>取り置き", "#reserve", ICONS["bag"])], style="tile"),
  toki,
  menu_cards("いつものメニュー", "どの時間でも頼めるものです（表示例）。", [
    ("生グレープフルーツティー", "460円", "人気", "旬のフルーツを生のまま使います", photo("img/m1.webp", "フルーツティーのイメージ写真", 900, 600)),
    ("黒糖タピオカミルク", "480円", "看板", "もちもちのタピオカと黒糖のミルクティー", photo("img/m2.webp", "タピオカミルクティーのイメージ写真", 900, 600)),
    ("烏龍マキアート", "420円", None, "チーズフォームをのせた烏龍茶", photo("img/m3.webp", "ドリンクのイメージ写真", 900, 600))],
    [("丸ごとライムティー", "460円"), ("芳醇紅茶", "370円"), ("パールマンゴココナッツスムージー", "500円")], dark=False),
  work("茶葉を選んで、<br>果物を切って。", work_ph, [("選ぶ", "お茶は台湾から取り寄せています。"), ("切る", "旬のフルーツを、生のまま使います。"), ("仕上げる", "ご注文ごとに、ドリンクを仕上げます。")], "仕込みの内容は、お店の実際のやり方に合わせて書き直します。"),
  greeting("ごあいさつ", ["西台駅のすぐそば、", "メトロード西台の小さなお店です。", "台湾から取り寄せたお茶と、旬のフルーツで、", "ドリンクをつくっています。", "お仕事帰りに、ひと息どうぞ。"], "店主", "六月居", None, vertical=False),
  space("お席のご案内", plan_svg, [("カウンター", "小さなカウンター席があります（表示例）。"), ("お持ち帰り", "カップで受け取って、そのままお帰りいただけます。"), ("その他", "ベビーカーのまま立ち寄れます。")]),
  review(place, ["駅から近い", "フルーツティーが人気", "種類が豊富"]),
  flow("takeout", "ドリンクのお持ち帰り", "帰り道に、サッと受け取れます。数が多い時は取り置きもできます。", photo("img/m3.webp", "ドリンクのイメージ写真", 900, 600), "",
       [("取り置きを予約", "受け取りの日と時間、ドリンクを選んでください。"), ("お店で受け取り", "できあがったドリンクをお渡しします。"), ("飲み頃", "氷が溶ける前に、お早めにどうぞ。")]),
  reserve("ドリンクの取り置き", "受け取りの日・時間・本数を選ぶだけ。定休日は選べないようになっています。", mode="menu", menus=["ドリンク2杯", "ドリンク4杯", "ドリンク6杯"], line_text="季節限定ドリンクのお知らせや、受け取り時間の連絡に。"),
  news([("TEA", "台湾から取り寄せたお茶を使っています。"), ("FRUIT", "旬のフルーツを、生のまま使います。"), ("SEASON", "季節限定のドリンクが登場します。")], "店休日（毎週火曜）"),
  faq([("定休日はいつですか？", "毎週火曜日です。"), ("お持ち帰りだけでも大丈夫ですか？", "はい、カップでお持ち帰りいただけます。"), ("ベビーカーで立ち寄れますか？", "はい、お気軽にお立ち寄りください。"),
       ("電源やWi-Fiはありますか？", None), ("ペットは連れて行けますか？", None), ("駐車場はありますか？", None), ("カードや電子マネーは使えますか？", None)]),
  access(place, "西台駅から歩いて約1分（メトロード西台）", "%E8%A5%BF%E5%8F%B0%E9%A7%85"),
 ],
 css="""
.fv h1 .nm{font-size:clamp(64px,18vw,128px);letter-spacing:.04em;color:#F7F3EA}
.fv h1 small{font-family:"Klee One",serif;letter-spacing:.2em}
h2{font-weight:600;letter-spacing:.06em}
.fv{border-radius:0 0 40px 40px}
.tile a{border-radius:18px;border:none;box-shadow:0 8px 20px -12px rgba(47,74,58,.5)}
.tile svg{color:#B5761C}
.menu{background:var(--wood)}
.mcard{border:none;box-shadow:0 10px 24px -16px rgba(47,74,58,.6)}
.mill{background:#F7F3EA;border-radius:12px;padding:6px}
.toki{background:var(--paper)}
.tabs{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:22px}
.tabs button{min-height:64px;border:2px solid #2F4A3A;border-radius:14px;background:#fff;font:inherit;cursor:pointer;color:#22302A}
.tabs button b{display:block;font-family:"Klee One",serif;font-size:20px}
.tabs button small{font-size:12px}
.tabs button[aria-selected="true"]{background:#2F4A3A;color:#F7F3EA}
.tpanel{margin-top:14px;border-radius:18px;padding:18px;background:#fff;border:2px solid #2F4A3A;transition:background .4s}
.tpanel h3{font-size:22px}
.tpanel ul{list-style:none;margin-top:8px}
.tpanel li{display:flex;flex-wrap:wrap;gap:8px;align-items:baseline;padding:10px 0;border-bottom:1px dashed #d9cfba}
.tpanel li .dl{flex:1;border-bottom:1px dotted #9aa59c}
.tpanel li small{flex-basis:100%;color:#5f6b62;font-size:13px}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.job{border-top-color:#D8A23A;border-radius:12px}
.aisatsu{background:#2F4A3A!important}
.rep{background:#3C5C49!important}
""",
 js="""(function(){const tabs=[...document.querySelectorAll(".tabs button")];function sel(b){tabs.forEach(t=>{const on=t===b;t.setAttribute("aria-selected",on);document.getElementById(t.getAttribute("aria-controls")).hidden=!on});
document.getElementById(b.getAttribute("aria-controls")).style.background=b.dataset.c+"55"}
tabs.forEach(t=>t.onclick=()=>sel(t));const {m}=nowJST();sel(m<11*60?tabs[0]:m<14*60?tabs[1]:tabs[2]);})();""",
)

SORA = dict(labels={"toki": "BY TYPE"}, eyebrow="JUNE'S TEA — TAIWANESE TEA & FRUIT TEA", tate="一杯、台湾の味。", marquee=["台湾から取り寄せたお茶", "旬のフルーツティー", "タピオカ・チーズフォーム", "取り置きできます（表示例）", "西台駅から徒歩約1分"], wm={"scene": "Today", "toki": "Types", "menu": "Menu", "takeout": "Takeout", "access": "Welcome"}, dark="#22382C", card="#FEFCF4")


# --- 参考デモ（Cafe Sora）と同じ並びにする ---
from sora_struct import strengths as _st, restructure as _rs
G["sections"] = _rs(G["sections"] + [_st("六月居の強みは、<br>この3つです。", "派手なことはしません。代わりに、この3つを大切にしています。", [('台湾茶', '台湾から取り寄せた<br>お茶を使う。', 'お茶の香りと味わいを、<br>ミルクティーにもフルーツティーにも。', 'img/m2.webp', 'タピオカミルクティーのイメージ写真'), ('生フルーツ', '旬のフルーツを、<br>生のまま使う。', 'グレープフルーツやライムなど、<br>みずみずしさをそのままカップへ。', 'img/m1.webp', 'フルーツティーのイメージ写真'), ('駅から1分', 'メトロード西台の<br>小さなお店。', '西台駅から歩いて約1分。<br>帰り道の一杯にちょうどいい場所です。', 'img/hero-wide.webp', 'ドリンクのイメージ写真')])])
SORA["wm"] = {**SORA.get("wm", {}), "strengths": "Strengths", "seats": "Seats"}

SORA["css"] = 'body{background:#EEF0E0}.scene,.str,.demae{background:#F4F5E8}.seats{background:#E6EAD2}.s-band{background-image:repeating-linear-gradient(90deg,rgba(47,74,58,.14) 0 14px,transparent 14px 28px),repeating-linear-gradient(0deg,rgba(47,74,58,.14) 0 14px,transparent 14px 28px)}'
SORA["dark_sections"] = []
SORA["dark_sections"] = []

SORA["dark_sections"] = []
SORA["css"] += ".work,.rv{background:#E1E8CC}"

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
kanban={"title": "まずは、この3つを。", "lead": "台湾のお茶と、旬のフルーツで仕上げる定番です。",
         "items": [("生グレープフルーツティー", "460円", "旬のフルーツを生のまま使う、すっきり系の一杯です。", "img/m1.webp", "フルーツティーのイメージ写真"),
                   ("黒糖タピオカミルク", "480円", "もちもちのタピオカと、黒糖のやさしい甘さのミルクティーです。", "img/m2.webp", "タピオカミルクティーのイメージ写真"),
                   ("オレオココア", "480円", "チーズフォームとチョコチップをのせた、甘さ控えめの一杯です。", "img/m3.webp", "ドリンクのイメージ写真")],
         "more": ("#menu", "メニューをすべて見る")},
 story={"title": "フルーツティーは、<br>三口で味が変わります。", "lead": "香りから、果物の酸味、お茶の余韻まで。",
        "src": "img/m1.webp", "alt": "フルーツティーのイメージ写真",
        "steps": [("起", "まずはストローを挿す前に、立ちのぼる果物の香りを。"),
                  ("承", "一口目は、生のフルーツの酸味とみずみずしさが広がります。"),
                  ("転", "氷が少し溶けたころ、お茶の香りとまろやかさが出てきます。"),
                  ("結", "最後は底のタピオカやフルーツまで、残さず楽しめます。")]},
 anshin={"title": "ご来店の前に", "lead": "お仕事帰りの一杯も、お持ち帰りも。",
         "tags": ["予約なしでOK", "一人でもOK", "テイクアウトOK", "お子様連れOK", "駅から徒歩約1分", "お支払い方法は要確認"],
         "rows": [("席数", "カウンター席（表示例。実際の席数はお店に合わせます）"), ("個室・貸切", "個室はございません。"),
                  ("お支払い", "現金・電子マネー等（表示例。実際の対応はお店に合わせます）"), ("取り置き", "数が多い時は、前日までにご相談ください。"),
                  ("営業時間", "12:00〜19:00（火曜定休）")],
         "notes": ["混み合う時間は、お待ちいただく場合があります。", "季節限定のドリンクは、なくなり次第の場合があります。", "お子様連れの方も、お気軽にお立ち寄りください。"]},
 people={"title": "お店のこと、<br>数字で見ると。", "lead": "西台駅のすぐそばで、毎日ドリンクをつくっています。",
         "items": [{"ini": "六", "role": "店主", "name": "店主", "stats": [("1", "分", "西台駅から歩く時間の目安"), ("7", "時間", "毎日の営業時間（12時〜19時）"), ("6", "日", "週の営業日数（火曜定休）")],
                    "quals": ["台湾から取り寄せたお茶", "旬のフルーツを生のまま"], "msg": "お茶とフルーツの、いちばんおいしい組み合わせを、一杯ずつ。"}]},
 updates={"title": "お店の、<br>こだわり。", "lead": "お茶とフルーツへのこだわりです。",
          "items": [("TEA", "お茶", "台湾から取り寄せたお茶を使っています", "img/m3.webp", "ドリンクのイメージ写真"),
                    ("FRUIT", "フルーツ", "旬のフルーツを、生のまま使います", "img/m1.webp", "フルーツティーのイメージ写真"),
                    ("SEASON", "季節限定", "季節ごとのドリンクが登場します", "img/m2.webp", "タピオカミルクティーのイメージ写真")]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'linen', 'pat': 'dots', 'alt': 'leaves', 'dark': 'velvet', 'glow': '#fff6df', 'op': '.12'}


# =====================================================================
# 店舗固有の差し替え（ここだけ書き換える。上のお手本の中身は削らない）
#   差し替えてよいもの：店名・地域・ジャンル語・マップ/座標・分かっている住所/電話/営業時間
#   差し替えないもの  ：品書き・価格・店主紹介・強み等のサンプル内容（build が「表示例」注記を付ける）
# =====================================================================
G.update(
    area_line="板橋区・西台　台湾茶とフルーツティー",
    name_small="台湾ドリンク・",
    name_big="六月居",
    title_genre="台湾茶・フルーツティー・タピオカ",
    description="板橋区・西台のドリンクスタンド「六月居 JUNE'S TEA」のご案内（営業用サンプル）。台湾から取り寄せたお茶と旬のフルーツで仕上げるフルーツティー・タピオカミルクティー。西台駅から徒歩約1分。",
    share_title="六月居 JUNE'S TEA（板橋区・西台のドリンクスタンド）",
)
SUBS = []
