"""実店舗デモ：demo-lp/2026-12-05/junes-tea-rokugatsukyo-q4w7（お手本 genres/cafe.py の全コピーから作成）
お手本の構造・全セクション・機能は削らない。書き換えるのは末尾の「店舗固有の差し替え」ブロックだけ。
トップ画像・メニュー写真など：お手本の img/ と同じ枚数・配置が自動でコピーされる（ジャンルに合う画像）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "food-cafe", "カフェ・喫茶", "飲食店", 50
RESEARCH = ["44APARTMENT", "cafeRob", "CAFE CINNAMON", "カフェ・バッハ", "サラベス", "WASUGAZEN", "伊茶葉の華", "umie", "森の図書室", "ERIC ROSE",
            "ハスキージェラート", "ヤマとカワ紅茶店", "cafe neuf（時間帯別メニュー）", "カフェHPの必須6ページ（解説記事）"]

import json, pathlib
OUT = "demo-lp/2026-12-05/junes-tea-rokugatsukyo-q4w7"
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

hero = ('<svg class="hero-ill" viewBox="0 0 360 280" role="img" aria-label="朝の光が入る窓辺のテーブルに置かれた紅茶とタルトのイメージイラスト"><g filter="url(#rough)">'
        '<rect x="40" y="10" width="280" height="190" rx="140" ry="140" fill="url(#gSkyM)" stroke="#2F4A3A" stroke-width="4"/><path d="M180 10v190M40 110h280" stroke="#2F4A3A" stroke-width="4"/>'
        '<path d="M60 40l40 160M110 30l30 170" stroke="#fff" stroke-width="10" opacity=".35"/>'
        '<rect x="0" y="196" width="360" height="84" fill="#C9A06A"/><path d="M0 196h360" stroke="#2F4A3A" stroke-width="4"/><path d="M0 230h360M0 258h360" stroke="#b08a55" stroke-opacity=".5"/>'
        '<use href="#plant" x="250" y="96" width="80" height="120"/><use href="#cup" x="30" y="150" width="160" height="120"/><use href="#tart" x="170" y="176" width="140" height="96"/></g>'
        '<g class="steam" fill="none" stroke="#fff" stroke-width="3" stroke-opacity=".9"><path d="M96 168q-8-12 0-24t0-24"/><path d="M120 164q-8-12 0-24t0-24"/></g></svg>')

def ill(label, sym, w=160, h=110):
    return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}のイメージイラスト"><g filter="url(#rough)"><use href="#{sym}"/></g></svg>'

TIMES = [("asa", "朝", "9:00〜11:00", "モーニング", [("厚焼きトーストセット", "650円", "ドリンク代＋100円でも"), ("ゆで卵とサラダ", "＋150円", "")], "#CFE3E6"),
         ("hiru", "昼", "11:30〜14:00", "ランチ", [("キッシュプレート", "1,200円", "スープ・サラダ付き"), ("ナポリタン", "1,000円", "")], "#F7E3A6"),
         ("gogo", "午後", "14:00〜18:00", "カフェ", [("季節のタルト", "600円", "ドリンクとセットで1,000円"), ("焼き菓子の盛り合わせ", "700円", "")], "#F2C7A0")]
toki = sec("toki", "toki", h2("時間によって、<br>品書きが変わります。", "朝はトースト、昼はキッシュ、午後はタルト。いまの時間に合わせて開きます。") +
  '<div class="tabs" role="tablist">' + "".join(f'<button type="button" role="tab" id="t-{k}" aria-controls="p-{k}" aria-selected="false" data-c="{c}"><b>{n}</b><small>{t}</small></button>' for k, n, t, _, _, c in TIMES) + '</div>' +
  "".join(f'<div class="tpanel" role="tabpanel" id="p-{k}" aria-labelledby="t-{k}" hidden><h3>{lab}</h3><ul>' + "".join(f'<li><span>{a}</span><span class="dl"></span><span>{b}</span>' + (f'<small>{c2}</small>' if c2 else "") + '</li>' for a, b, c2 in items) + '</ul></div>' for k, n, t, lab, items, c in TIMES) +
  '<p class="note">時間帯と内容は表示例です。お店の実際の時間に合わせて書き直します。</p>')

work_svg = ('<svg viewBox="0 0 340 200" role="img" aria-label="店内の茶缶と茶葉のイメージイラスト"><rect width="340" height="200" fill="#F7F3EA"/><g filter="url(#rough)"><use href="#roaster" x="20" y="20" width="220" height="176"/><use href="#plant" x="250" y="70" width="80" height="120"/></g>'
            '<g class="steam" fill="none" stroke="#9a8f7c" stroke-width="3" stroke-opacity=".6"><path d="M110 24q-8-12 0-24"/></g></svg>')

plan_svg = ('<svg viewBox="0 0 340 220" role="img" aria-label="店内の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#2F4A3A" stroke-width="2"><rect x="8" y="8" width="324" height="190" rx="12"/>'
            '<path d="M20 20h300" stroke="#9fc6cc" stroke-width="8"/><rect x="230" y="120" width="90" height="66" fill="#efe6d4"/><path d="M40 198v-14h50v14" stroke="#D8A23A"/></g>'
            '<path d="M40 44h170" stroke="#2F4A3A" stroke-width="16" stroke-linecap="round" stroke-dasharray="0 34"/><path d="M40 44h170" stroke="#fff" stroke-width="12" stroke-linecap="round" stroke-dasharray="0 34"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="16" fill="#efe6d4" stroke="#2F4A3A" stroke-width="2"/>' for x, y in [(60,110),(130,110),(200,110),(60,160),(130,160)]) +
            '<g font-family="Zen Maru Gothic,sans-serif" font-size="12" fill="#2F4A3A"><text x="125" y="72" text-anchor="middle">窓ぎわカウンター 6席</text><text x="275" y="158" text-anchor="middle">焼き菓子の棚</text><text x="65" y="176" text-anchor="middle" fill="#B07A1E">入口</text><text x="275" y="40" text-anchor="middle">大きな窓</text></g></svg>')

C = dict(main="#2F4A3A", main2="#3C5C49", paper="#EEF0E0", wood="#DDE3C6", acc="#B5761C", ink="#22302A", gold="#D8A23A", line="#d6cfb4", on="#F7F3EA", sub="#5f6b62")
# 写真（2026-11-22 方針：トップは写真、ほかもフリー写真。Gemini画像ができたら img/hero-*.webp を差し替える）
IMAGES = [{'use': 'トップ', 'url': 'img/hero-wide.webp, img/hero-tall.webp', 'source': 'Unsplash', 'page': 'https://unsplash.com/photos/person-pouring-black-coffee-in-white-ceramic-mug-placed-on-brown-wooden-table-during-daytime-N3btvQ51dL0', 'license': 'Unsplash License（商用利用可・クレジット不要）'},
          {'use': 'こだわり（ポットで抽出）', 'url': 'img/work.webp', 'source': 'Unsplash', 'page': 'https://unsplash.com/photos/coffee-on-white-ceramic-mug-rwwMB7kTNes', 'license': 'Unsplash License（商用利用可・クレジット不要）'}]
def U(i, w=900, h=600):
    return f"https://images.unsplash.com/{i}?auto=format&fit=crop&w={w}&h={h}&q=70"
_L = "Unsplash License（商用利用可・クレジット不要）"
IMAGES += [{"use": u, "url": f"https://images.unsplash.com/{i}", "source": "Unsplash", "page": f"https://unsplash.com/s/photos/{q}（検索結果から選定）", "license": _L}
           for u, i, q in [("品書き（紅茶）", "photo-1484157239365-80e635261db7", "cafe-coffee-cup"), ("品書き（タルト）", "photo-1771556621626-353ce8ecb5e9", "fruit-tart"),
                           ("品書き（トースト）", "photo-1608100743854-decfbbea206e", "thick-toast-butter"), ("焼き菓子のお持ち帰り", "photo-1670819916757-e8d5935a6c65", "fruit-tart")]]
work_ph = photo("img/work.webp", "ティーポットの中でふくらむ茶葉のイメージ写真")

G = dict(
 place=place, hero_alt="窓から光が入る木のテーブルで、マグに紅茶を注ぐイメージ写真", title_genre="カフェ・焼き菓子", description="松本・中町の「紅茶と焼き菓子 六月居 JUNE’S TEA」。窓ぎわの席で自家ブレンドの紅茶と季節のタルトを。朝はトーストのモーニングも。",
 fonts_href="https://fonts.googleapis.com/css2?family=Klee+One:wght@600&family=Kaisei+Decol:wght@700&family=Zen+Maru+Gothic:wght@400;500;700&display=swap",
 font_head='"Klee One",serif', font_body='"Zen Maru Gothic",sans-serif', font_name='"Kaisei Decol",serif', name_weight=700, colors=C, radius="14px",
 tex=dict(paper=noise(.5,.45,.35,.06,".8",4), wood=noise(.5,.4,.25,.08,".7",6), main=dots("#fff", .06, 22, 1.6), alt=dots("#2F4A3A", .06, 20, 1.4)),
 defs=defs, area_line="松本・中町　自家ブレンドの紅茶と焼き菓子", name_small="紅茶と焼き菓子", name_big="六月居 JUNE’S TEA",
 catch="窓ぎわの席で、<br>紅茶と焼き菓子を。", hero=hero, btn2=("#toki", "今の品書きを見る"), fixed2=("#reserve", "取り置き"),
 nav=[("#toki", "品書き", "menu"), ("#reserve", "取り置き", "bag"), ("#seats", "お席", "seat"), ("#access", "営業時間", "pin")],
 share_title="紅茶と焼き菓子 六月居 JUNE’S TEA（松本のカフェ）", schema="CafeOrCoffeeShop",
 sections=[
  scene("どんなふうに<br>過ごしますか。", "朝ごはん、ひと休み、手土産に。", [("朝ごはんに", "9時から<br>モーニング", "#toki", ICONS["first"]), ("ひとりで", "窓ぎわの<br>カウンター", "#seats", ICONS["seat"]), ("友だちと", "タルトと<br>おしゃべり", "#menu", ICONS["talk"]), ("手土産に", "焼き菓子の<br>取り置き", "#reserve", ICONS["bag"])], style="tile"),
  toki,
  menu_cards("いつもの品書き", "どの時間でも頼めるものです。", [
    ("自家ブレンドブレンド", "550円", "人気", "店の奥の茶缶で、週に二度焼いています", photo(U("photo-1484157239365-80e635261db7"), "白いカップとソーサーに入った紅茶のイメージ写真", 900, 600)),
    ("季節のタルト", "600円", "看板", "いまは信州のぶどう。季節で果物が変わります", photo(U("photo-1771556621626-353ce8ecb5e9"), "赤いグレーズとミントを添えたベリータルトのイメージ写真", 900, 600)),
    ("厚焼きトースト", "450円", None, "4センチの厚切り。バターをたっぷり", photo(U("photo-1608100743854-decfbbea206e"), "バターを塗ったトーストのイメージ写真", 900, 600))],
    [("ケーキセット", "1,000円"), ("ミルクティー", "600円"), ("焼き菓子（1個）", "250円〜")], dark=False),
  work("茶葉を選んで、<br>お湯を注いで。", work_ph, [("選ぶ", "茶葉を産地ごとに選び、少しずつ仕入れています。"), ("仕込む", "焼き菓子は毎朝、その日の分を焼きます。"), ("淹れる", "一杯ずつ、ポットでゆっくりと蒸らします。")], "仕込みの内容は、お店の実際のやり方に合わせて書き直します。"),
  greeting("ごあいさつ", ["古い呉服屋だった建物を借りて、", "小さな喫茶店をはじめました。", "朝の光がいちばんきれいに入る窓に、", "カウンターを置いています。", "ひとりでも、ゆっくりしていってください。"], "店主", "六月居 JUNE’S TEA", None, vertical=False),
  space("お席のご案内", plan_svg, [("窓ぎわ", "カウンター6席。おひとりで本を読む方に。"), ("テーブル", "2〜4名様×5卓。"), ("その他", "ベビーカーのまま入れます。")]),
  review(place, ["長居しやすい", "焼き菓子が人気", "朝がお得"]),
  flow("takeout", "焼き菓子のお持ち帰り", "手土産にどうぞ。数が多い時は取り置きもできます。", photo(U("photo-1670819916757-e8d5935a6c65"), "テーブルに並んだフルーツタルトのイメージ写真", 900, 600), "",
       [("取り置きを予約", "受け取りの日と時間、焼き菓子を選んでください。"), ("お店で受け取り", "箱に詰めてお渡しします。のし紙も付けられます。"), ("日持ち", "焼き菓子は3〜5日が目安です。")]),
  reserve("焼き菓子の取り置き", "受け取りの日・時間・品を選ぶだけ。定休日は選べないようになっています。", mode="menu", menus=["焼き菓子6個箱", "焼き菓子12個箱", "季節のタルト ホール"], line_text="季節のタルトの入れ替えや、焼き上がりの時間をお知らせ。"),
  news([("11月20日", "季節のタルトが、ぶどうから洋梨に変わります。"), ("11月10日", "年末の焼き菓子ギフトの予約をはじめました。"), ("11月01日", "冬のあいだは18時閉店です。")], "店休日（毎週火曜）"),
  faq([("定休日はいつですか？", "毎週火曜日です。"), ("ひとりでも入れますか？", "はい、窓ぎわのカウンター席がございます。"), ("ベビーカーで入れますか？", "はい、そのままお入りいただけます。"),
       ("電源やWi-Fiはありますか？", None), ("ペットは連れて行けますか？", None), ("駐車場はありますか？", None), ("カードや電子マネーは使えますか？", None)]),
  access(place, "JR松本駅から歩いて12分", "%E6%9D%BE%E6%9C%AC%E9%A7%85"),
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

SORA = dict(labels={"toki": "BY THE HOUR"}, eyebrow="JUNE’S TEA — BLACK TEA & SWEETS", tate="窓ぎわの席で、一杯。", marquee=["焼きたて", "窓ぎわのカウンター席", "季節のタルト", "取り置きできます（表示例）", "自家ブレンドブレンド"], wm={"scene": "Morning", "toki": "Shinagaki", "menu": "Menu", "takeout": "Takeout", "access": "Welcome"}, dark="#22382C", card="#FEFCF4")


# --- 参考デモ（Cafe Sora）と同じ並びにする ---
from sora_struct import strengths as _st, restructure as _rs
G["sections"] = _rs(G["sections"] + [_st("六月居 JUNE’S TEAの強みは、<br>この3つです。", "派手なことはしません。代わりに、この3つを毎日続けています。", [('自家ブレンド', '茶葉は産地ごとに、<br>選んで揃える。', '少しずつ仕入れるので、いつも新しい茶葉。<br>看板のブレンドは、この茶葉です。', 'https://images.unsplash.com/photo-1484157239365-80e635261db7?auto=format&fit=crop&w=700&h=760&q=70', '白いカップに入った紅茶のイメージ写真'), ('一杯ずつ', '淹れるのは、<br>注文を受けてから。', 'ポットでゆっくりと。待つ時間も、<br>窓ぎわの席でどうぞ。', 'img/work.webp', 'ティーポットで紅茶を淹れるイメージ写真'), ('朝の光の窓', 'いちばん明るい窓に、<br>カウンターを置いた。', '朝の光がきれいに入る窓ぎわ6席。<br>おひとりでも長居しやすい席です。', 'img/hero-wide.webp', '窓から光が入る席のイメージ写真')])])
SORA["wm"] = {**SORA.get("wm", {}), "strengths": "Strengths", "seats": "Seats"}

SORA["css"] = 'body{background:#EEF0E0}.scene,.str,.demae{background:#F4F5E8}.seats{background:#E6EAD2}.s-band{background-image:repeating-linear-gradient(90deg,rgba(47,74,58,.14) 0 14px,transparent 14px 28px),repeating-linear-gradient(0deg,rgba(47,74,58,.14) 0 14px,transparent 14px 28px)}'
SORA["dark_sections"] = []
SORA["dark_sections"] = []

SORA["dark_sections"] = []
SORA["css"] += ".work,.rv{background:#E1E8CC}"

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 kanban={"title": "まずは、この3つを。", "lead": "産地ごとに選ぶ茶葉と、毎朝焼く焼き菓子です。",
         "items": [("自家ブレンドブレンド", "550円", "産地ごとに選んだ茶葉で淹れた紅茶です。", U("photo-1484157239365-80e635261db7", 900, 900), "ティーカップのイメージ写真"),
                   ("季節のタルト", "600円", "いまは信州のぶどう。季節で果物が変わります。", U("photo-1771556621626-353ce8ecb5e9", 900, 900), "赤いグレーズとミントを添えたタルトのイメージ写真"),
                   ("厚焼きトースト", "450円", "4センチの厚切りに、バターをたっぷりと。", U("photo-1608100743854-decfbbea206e", 900, 900), "バターを塗ったトーストのイメージ写真")],
         "more": ("#menu", "メニューをすべて見る")},
 story={"title": "季節のタルトは、<br>一口ずつ味が変わります。", "lead": "果物の甘さと、生地の香ばしさを順に。",
        "src": U("photo-1771556621626-353ce8ecb5e9", 900, 1100), "alt": "赤いグレーズとミントを添えたタルトのイメージ写真",
        "steps": [("起", "まずはフォークを入れた時の、さくっとした生地の音から。"),
                  ("承", "果物にのったグレーズを一口。季節の甘みが、ふわりと広がります。"),
                  ("転", "カスタードと一緒に。生地の香ばしさで、甘みがやわらかくなります。"),
                  ("結", "紅茶を一口。茶葉の渋みが、最後の甘さを引き締めます。")]},
 anshin={"title": "ご来店の前に", "lead": "ひとりでも、長居でも。",
         "tags": ["当日予約OK", "一人でもOK", "テイクアウトOK", "お子様連れOK", "貸切は小規模まで", "カード可・電子マネー可"],
         "rows": [("席数", "カウンター5席・テーブル席14席"), ("個室・貸切", "個室はございません。少人数の貸切は、ご予約時にご相談ください。"),
                  ("お支払い", "現金・クレジットカード・電子マネー・QR決済"), ("キャンセル規定", "予約の変更・キャンセルは、前日の夕方までにお電話でお願いします。"),
                  ("予約の締め切り", "17時まで（当日は空きがあればお電話で承ります）")],
         "notes": ["混み合う午前は、お席の時間を区切らせていただく場合があります。", "焼き菓子の取り置きは、前日までにご相談ください。", "お子様連れの方は、カウンターを避けてテーブル席へご案内します。"]},
 people={"title": "お店をひらいたのは、<br>この人です。", "lead": "一杯ずつ淹れて、焼き菓子を毎朝焼いています。",
         "items": [{"ini": "K", "role": "店主", "name": "店主", "stats": [("12", "年", "喫茶店での経験"), ("2", "回", "ご用意する茶葉の種類"), ("5", "時", "毎朝、焼き菓子を焼き始める時刻")],
                    "quals": ["喫茶店での修業", "製菓の修業"], "msg": "ひとりで来ても、ゆっくり過ごせる場所を目指しています。"}]},
 updates={"title": "最近の、<br>お店のこと。", "lead": "季節のタルトと、年末の予定です。",
          "items": [("12.01", "お知らせ", "年末の焼き菓子の取り置きを承ります", U("photo-1670819916757-e8d5935a6c65", 600, 600), "テーブルに並んだ焼き菓子のイメージ写真"),
                    ("11.20", "季節の新メニュー", "信州のぶどうのタルトを、この冬もお出ししています", U("photo-1771556621626-353ce8ecb5e9", 600, 600), "赤いグレーズとミントを添えたタルトのイメージ写真"),
                    ("11.03", "茶葉のこと", "茶葉を選んで、ブレンドの味を整えました", "img/work.webp", "ティーポットの中でふくらむ茶葉のイメージ写真")]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'linen', 'pat': 'dots', 'alt': 'leaves', 'dark': 'velvet', 'glow': '#fff6df', 'op': '.12'}


# =====================================================================
# 店舗固有の差し替え（ここだけ書き換える。上のお手本の中身は削らない）
#   差し替えてよいもの：店名・地域・ジャンル語・マップ/座標・分かっている住所/電話/営業時間
#   差し替えないもの  ：品書き・価格・店主紹介・強み等のサンプル内容（build が「表示例」注記を付ける）
# =====================================================================
G.update(
    area_line="板橋区・西台　紅茶とお茶の時間",
    name_small="西台駅徒歩1分　",
    name_big="六月居 JUNE’S TEA",
    title_genre="紅茶専門店・ティー",
    description="板橋区・西台の紅茶店「六月居 JUNE’S TEA」のご案内（営業用サンプル）。西台駅から徒歩1分、メトロード西台。紅茶と茶葉を。",
    share_title="六月居 JUNE’S TEA（板橋区・西台の紅茶）",
    hero_img={"wide": "img/hero-wide.webp", "tall": None, "alt": "湯気の立つ紅茶とティーポットのイメージ写真（生成画像）"},
    hero_alt="湯気の立つ紅茶とティーポットのイメージ写真",
)
SUBS = [
 ("https://images.unsplash.com/photo-1484157239365-80e635261db7?auto=format&fit=crop&w=900&h=600&q=70", "img/cup.webp"),
 ("img/work.webp", "img/work.webp"),
 ("白いカップとソーサーに入ったコーヒーのイメージ写真", "紅茶のカップとソーサーのイメージ写真"),
 ("ドリッパーの中でふくらむコーヒーの粉のイメージ写真", "ガラスのポットで茶葉にお湯を注ぐイメージ写真"),
 ("自家焙煎ブレンド", "ブレンドティー"), ("店の奥の焙煎機で、週に二度焼いています", "茶葉は産地ごとに、味と香りを見て選びます"),
 ("松本・中町　自家焙煎の喫茶と焼き菓子", "板橋区・西台　紅茶とお茶の時間"),
 ("自家焙煎のコーヒー", "香り高い紅茶"), ("コーヒーと焼き菓子を。", "紅茶と焼き菓子を。"),
 ("コーヒーカップ", "ティーカップ"), ("コーヒー豆", "茶葉"), ("コーヒーの粉", "茶葉"), ("コーヒー", "紅茶"), ("珈琲", "紅茶"),
 ("カフェオレ", "ミルクティー"), ("エスプレッソ", "アイスティー"),
 ("ハンドドリップ", "一杯ずつ丁寧に"), ("ドリッパー", "ティーポット"), ("ドリップ", "抽出"),
 ("焙煎機", "茶缶"), ("焙煎", "ブレンド"), ("豆を焼いて、", "茶葉を選んで、"), ("粉をふるって。", "お湯を注いで。"),
 ("豆", "茶葉"),
 ("喫茶と焼き菓子", "紅茶と焼き菓子"),
 ("毎週木曜日です。", "毎週火曜日です。"), ("店休日（毎週木曜）", "店休日（毎週火曜）"),
 ("JR松本駅から歩いて12分", "東武東上線・都営三田線の西台駅から歩いて1分"),
 ("松本・中町", "板橋区・西台"), ("松本駅", "西台駅"), ("松本", "板橋区"), ("中町", "西台"),
 ("かなざわ", "店主"), ("こもれび", "六月居 JUNE’S TEA"),
]
