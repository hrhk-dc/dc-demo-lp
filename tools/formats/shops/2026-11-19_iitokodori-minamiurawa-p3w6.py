"""実店舗デモ：demo-lp/2026-11-19/iitokodori-minamiurawa-p3w6（お手本 genres/yakitori.py から作成）
文章はすべてお店に合わせて書き換えること。お手本の架空店舗の内容を残さない。"""
from engine import *
import illust_kit as K

SLUG, LABEL, GROUP, ORDER = "food-yakitori", "焼き鳥・やきとん", "飲食店", 20
RESEARCH = ["鳥歐", "焼鳥どん", "やきとり大吉", "鳥貴族", "元祖くし丸", "七八（社内参考画像）", "焼き鳥ポスター（社内参考画像）", "旬肴和屋 美味（社内参考画像）", "やまとや（社内お手本）"]

import json, pathlib
OUT = "demo-lp/2026-11-19/iitokodori-minamiurawa-p3w6"
TEMPLATE = "yakitori"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

kd = "".join(K.defs)
keep = []
for tag in ["gStick", "gK", "gT", "gN", "gL", "gS", "gEmber", "gSteel", "gLan", "gBeer", "gPlate"]:
    i = kd.index(f'id="{tag}"'); st = kd.rfind("<", 0, i); en = kd.index("</radialGradient>" if kd[st:].startswith("<radial") else "</linearGradient>", i)
    keep.append(kd[st:en + (17 if kd[st:].startswith("<radial") else 17)])
def grab(sym):
    i = kd.index(f'<symbol id="{sym}"'); return kd[i:kd.index("</symbol>", i) + 9]

def negi(y, sd):
    return f'<rect x="20" y="{y+13}" width="24" height="9" rx="4" fill="#7FA34B"/><rect x="22" y="{y+14}" width="20" height="3" rx="1.5" fill="#CFE3A0" opacity=".8"/>'
def kawa(y, sd):
    return f'<path d="M12 {y}q5-5 10 0t10 0t10 0t10 0" stroke="#7a4a20" stroke-width="1.4" fill="none" opacity=".55"/>'
defs = ("".join(keep) + '<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="2.2"/></filter>'
 + K.skewer("sk-momo", "gK", [44, 82, 120, 158], 20, 15, 11)
 + K.skewer("sk-negima", "gK", [40, 86, 132], 19, 14, 12, negi)
 + '<symbol id="sk-tsukune" viewBox="0 0 64 240"><path d="M30.5 6 32 0 33.5 6V236h-3z" fill="url(#gStick)"/>' + f'<path d="{blob(32,100,17,62,12,.06,5)}" fill="url(#gL)" opacity=".55"/><path d="{blob(32,100,16,60,12,.06,6)}" fill="url(#gK)"/><ellipse cx="25" cy="70" rx="4" ry="18" fill="#fff" opacity=".25"/><path d="M20 80q12 6 24 0M20 120q12 6 24 0" stroke="#3a160a" stroke-width="3" opacity=".35" fill="none"/></symbol>'
 + K.skewer("sk-kawa", "gS", [40, 70, 100, 130, 160], 22, 12, 14, kawa, spiky=.1, n=13)
 + grab("sk-reba") + grab("grill") + grab("beer")
 + grab("chochin").replace("やきとん", "やきとり")
 + '<symbol id="hand-chicken" viewBox="0 0 300 220">'
   '<g fill="#F7F0E2" stroke="#1E1A17" stroke-width="7" stroke-linejoin="round"><path id="ck-t" d="M78 122C40 96 34 46 58 26 62 56 74 78 96 94Z"/><path d="M84 126C36 120 18 80 26 52 40 80 62 96 100 104Z"/>'
   '<ellipse cx="142" cy="132" rx="86" ry="58"/><path d="M172 102 196 52 236 60 228 118Z"/><circle cx="216" cy="60" r="26"/></g>'
   '<g fill="#F7F0E2"><path d="M78 122C40 96 34 46 58 26 62 56 74 78 96 94Z"/><path d="M84 126C36 120 18 80 26 52 40 80 62 96 100 104Z"/><ellipse cx="142" cy="132" rx="86" ry="58"/><path d="M172 102 196 52 236 60 228 118Z"/><circle cx="216" cy="60" r="26"/></g>'
   '<path d="M196 40l6-16 7 11 7-15 7 13 7-9 1 17z" fill="#C93A2A" stroke="#1E1A17" stroke-width="2.5" stroke-linejoin="round"/><path d="M240 52l18 8-18 8z" fill="#E8B04A" stroke="#1E1A17" stroke-width="2.5" stroke-linejoin="round"/>'
   '<path d="M234 72c8 4 8 16 0 18-6-4-6-12 0-18z" fill="#C93A2A" stroke="#1E1A17" stroke-width="2"/><circle cx="224" cy="54" r="3.5" fill="#1E1A17"/>'
   '<path d="M112 122c16 34 70 42 104 14" fill="none" stroke="#1E1A17" stroke-width="3" stroke-linecap="round"/><path d="M126 142c18 14 48 14 66 2" fill="none" stroke="#1E1A17" stroke-width="2" opacity=".5"/>'
   '<path d="M120 186v24m-8 0h16M166 186v24m-8 0h16" stroke="#E8B04A" stroke-width="5" stroke-linecap="round"/></symbol>'
)

def sk(id_, x, y, h=150):
    return f'<g transform="translate({x},{y}) rotate(-90)"><use href="#{id_}" width="{h*64/240:.0f}" height="{h}"/></g>'

hero = ('<svg class="hero-ill" viewBox="0 0 360 270" role="img" aria-label="赤い丸の前で、焼き台の上に並ぶ焼き鳥の串のイメージイラスト"><circle cx="180" cy="118" r="108" fill="#B8301E"/>'
        '<circle cx="180" cy="118" r="108" fill="none" stroke="#E8B04A" stroke-width="2" stroke-dasharray="2 7" opacity=".7"/><g filter="url(#rough)">'
        '<use href="#chochin" x="6" y="8" width="62" height="118"/><use href="#beer" x="286" y="104" width="66" height="96"/>'
        + sk("sk-negima", 34, 150, 250) + sk("sk-tsukune", 50, 180, 240) + sk("sk-kawa", 30, 208, 250) +
        '<use href="#grill" x="20" y="196" width="300" height="74"/></g>'
        '<g class="steam" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="3"><path d="M110 150q-8-12 0-24t0-24"/><path d="M170 146q-8-12 0-24t0-24"/><path d="M230 152q-8-12 0-24t0-24"/></g></svg>')

def mori(label, ids):
    n = len(ids); w = 300 / n
    u = "".join(f'<use href="#{i}" x="{20+k*w:.0f}" y="6" width="{min(w,40):.0f}" height="150"/>' for k, i in enumerate(ids))
    return f'<svg viewBox="0 0 340 170" role="img" aria-label="{label}のイメージイラスト"><ellipse cx="170" cy="150" rx="160" ry="16" fill="url(#gPlate)" stroke="#1E1A17" stroke-opacity=".2"/><g filter="url(#rough)">{u}</g></svg>'

work_svg = ('<svg viewBox="0 0 340 210" role="img" aria-label="炭火の焼き台で焼かれる串のイメージイラスト"><rect width="340" height="210" fill="#2A1D17"/><g filter="url(#rough)">'
            + sk("sk-momo", 30, 110, 150) + sk("sk-reba", 170, 104, 150) + sk("sk-negima", 30, 140, 150) + sk("sk-kawa", 170, 136, 150) +
            '<use href="#grill" x="10" y="128" width="320" height="80"/></g><g class="steam" fill="none" stroke="#fff" stroke-opacity=".4" stroke-width="3"><path d="M90 80q-8-12 0-24t0-24"/><path d="M240 76q-8-12 0-24t0-24"/></g></svg>')

box_svg = ('<svg viewBox="0 0 320 170" role="img" aria-label="持ち帰り用の折箱に入った焼き鳥のイメージイラスト"><g filter="url(#rough)"><path d="M10 50h300l-14 110H24z" fill="#C9A06A"/><path d="M10 50h300v10H10z" fill="#E2C38F"/>'
           + sk("sk-momo", 30, 96, 150) + sk("sk-negima", 160, 96, 150) + sk("sk-tsukune", 30, 128, 150) + sk("sk-kawa", 160, 128, 150) +
           '<path d="M10 50h300" stroke="#1E1A17" stroke-width="2"/><rect x="128" y="20" width="64" height="36" fill="#B8301E"/><text x="160" y="44" text-anchor="middle" font-family="Yuji Boku,serif" font-size="16" fill="#F3EDE2">鳥久</text></g></svg>')

plan_svg = ('<svg viewBox="0 0 340 230" role="img" aria-label="店内の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#1E1A17" stroke-width="2"><rect x="8" y="8" width="324" height="200"/>'
            '<rect x="30" y="30" width="180" height="40" fill="#E8B04A" opacity=".35"/><path d="M30 70h180"/><rect x="232" y="30" width="80" height="56" fill="#efe6d4"/><rect x="232" y="100" width="80" height="56" fill="#efe6d4"/><rect x="30" y="130" width="150" height="56" fill="#efe6d4"/><path d="M250 208v-16h40v16" stroke="#B8301E"/></g>'
            '<path d="M40 84h172" stroke="#1E1A17" stroke-width="16" stroke-linecap="round" stroke-dasharray="0 19"/><path d="M40 84h172" stroke="#fff" stroke-width="12" stroke-linecap="round" stroke-dasharray="0 19"/>' +
            '<g font-family="Zen Kaku Gothic New,sans-serif" font-size="12" fill="#1E1A17"><text x="120" y="54" text-anchor="middle">焼き台</text><text x="120" y="110" text-anchor="middle">カウンター 10席</text><text x="272" y="62" text-anchor="middle">テーブル</text><text x="272" y="132" text-anchor="middle">テーブル</text><text x="105" y="162" text-anchor="middle">小上がり（最大12名）</text><text x="270" y="186" text-anchor="middle" fill="#B8301E">入口</text></g></svg>')

PARTS = [("せせり", "首", 68, 42, "首まわりの肉。よく動く部分なので弾力があり、脂ものっています。"),
         ("むね・ささみ", "胸", 70, 62, "脂が少なくさっぱり。わさびや梅で食べるのも定番です。"),
         ("手羽", "羽", 52, 58, "皮と骨のまわりの旨み。手羽先は皮をパリッと焼きます。"),
         ("もも・ねぎま", "脚の付け根", 46, 80, "ジューシーで焼き鳥の定番。ねぎと交互に刺すとねぎまに。"),
         ("ぼんじり", "尾の付け根", 24, 50, "脂がのってやわらか。一羽から少ししか取れない部位です。"),
         ("かわ", "首や胸の皮", 42, 37, "じっくり焼いて脂を落とすと、外はカリッと中はもっちり。"),
         ("ハツ・レバー", "心臓・肝臓", 61, 76, "ハツはコリッとした歯ごたえ、レバーはとろっと濃厚。"),
         ("砂肝", "胃の筋肉", 33, 70, "コリコリの食感。塩でさっぱりと。")]
sig = sec("buimap", "parts", h2("どこの串か、<br>知っていますか。", "鶏の絵の印を押すと、その部位の串と特徴が出ます。") +
  '<div class="bmap"><svg viewBox="0 0 300 220" aria-hidden="true"><use href="#hand-chicken"/></svg>' +
  "".join(f'<button type="button" style="left:{x}%;top:{y}%" data-n="{n}" data-p="{p}" data-d="{d}" aria-label="{n}（{p}）">{i+1}</button>' for i, (n, p, x, y, d) in enumerate(PARTS)) +
  '</div><p class="bout" id="bout" aria-live="polite">番号を押してください</p><p class="note">部位の説明は一般的な内容です。その日の串はお店でお尋ねください。</p>')

def U(i, w=900, h=600):
    return f"https://images.unsplash.com/{i}?auto=format&fit=crop&w={w}&h={h}&q=70"
HERO = dict(wide=U("photo-1763604048392-18f8383a6542", 1600, 900), tall=U("photo-1763604048392-18f8383a6542", 900, 1200), alt="湯気の立つ焼き鳥の串焼きのイメージ写真")
SORA = dict(eyebrow="IITOKODORI — YAKITORI & SAKE", tate="串の香りと、一杯。",
            marquee=["大山鶏の焼き鳥", "げんこつ唐揚げ", "飲み放題つき宴会コース", "南浦和駅から徒歩3分"],
            wm={"scene": "Tonight", "menu": "Yakitori", "parts": "Parts", "access": "Welcome"}, dark="#2A1D17")

C = dict(main="#2A1D17", main2="#B8301E", paper="#F3EDE2", wood="#D9B98A", acc="#B8301E", ink="#1E1A17", gold="#E8B04A", line="#cbb796", on="#F3EDE2", sub="#6a5a4a")

def karaage(label):
    return (f'<svg viewBox="0 0 340 170" role="img" aria-label="{label}のイメージイラスト"><ellipse cx="170" cy="150" rx="160" ry="16" fill="url(#gPlate)" stroke="#1E1A17" stroke-opacity=".2"/><g filter="url(#rough)">'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.78:.0f}" transform="rotate({a} {x} {y})" fill="#C98A3E" stroke="#7a4a20" stroke-width="2"/><ellipse cx="{x-r*.3:.0f}" cy="{y-r*.3:.0f}" rx="{r*.35:.0f}" ry="{r*.2:.0f}" fill="#E8B96A" opacity=".7"/>' for x, y, r, a in [(108,112,44,-12),(180,92,52,8),(244,116,40,-20),(160,134,32,15)]) +
            '</g></svg>')

G = dict(
 place=place, title_genre="焼き鳥居酒屋", description="さいたま市南区・南浦和の「焼き鳥居酒屋 いいとこ鶏 南浦和店」。鳥取県産の大山鶏を使った焼き鳥と、げんこつ唐揚げ。南浦和駅から徒歩3分。",
 fonts_href="https://fonts.googleapis.com/css2?family=Yuji+Boku&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap",
 font_head='"Yuji Boku",serif', font_body='"Zen Kaku Gothic New",sans-serif', font_name='"Yuji Boku",serif', name_weight=400, colors=C,
 tex=dict(paper=fibers(.55,.45,.33), wood=noise(.45,.32,.18,.14,".7",5), main=grain_wood(.08,.04,.02,1.1), alt=asanoha("#B8301E", .08)),
 defs=defs, topper='<div class="lanterns" aria-hidden="true"><svg viewBox="0 0 90 170"><use href="#chochin"/></svg><svg viewBox="0 0 90 170"><use href="#chochin"/></svg></div>',
 area_line="南浦和店　駅から徒歩3分", name_small="焼き鳥居酒屋", name_big="いいとこ鶏",
 catch="大山鶏の焼き鳥を、<br>一本ずつ串打ち。<br>仕事帰りの一杯に。", hero=hero, hero_img=HERO, btn2=("#reserve", "席を予約する"),
 nav=[("#menu", "メニュー", "menu"), ("#parts", "部位マップ", "talk"), ("#reserve", "ご予約", "cal"), ("#access", "営業時間", "pin")],
 share_title="いいとこ鶏 南浦和店（南浦和の焼き鳥居酒屋）", schema="Restaurant",
 sections=[
  scene("今日は、<br>どんな一杯に。", "仕事帰りの一杯から、みんなでの宴会まで。", [("まずは", "焼き鳥を<br>一本ずつ", "#menu", ICONS["menu"]), ("名物を", "げんこつ<br>唐揚げ", "#menu", ICONS["first"]), ("みんなで", "飲み放題の<br>宴会コース", "#reserve", ICONS["seat"]), ("串の話を", "部位<br>マップ", "#parts", ICONS["talk"])], style="fuda"),
  menu_cards("メニュー", "グルメサイトなどで紹介されている、お店の看板です。", [
    ("焼き鳥（大山鶏）", "", "看板", "鳥取県産の大山鶏を、職人が一本ずつ串打ちして焼くという紹介があります", photo(U("photo-1766762462673-85a4dbfff363"), "木のテーブルに置かれた焼き鳥と飲み物のイメージ写真", 900, 600)),
    ("鶏のげんこつ唐揚げ", "", "推し", "「五感で味わう」唐揚げとして紹介されている名物", photo(U("photo-1788931285595-d54b16c88cf4"), "かごに盛られた唐揚げのイメージ写真", 900, 600)),
    ("飲み放題つき宴会コース", "4,000円〜", None, "送迎会などのご相談も。内容・料金は変わる場合があります", photo(U("photo-1783788357923-649e29b7b006"), "串焼きと卵黄のたれのイメージ写真", 900, 600))],
    [("レモンサワー", "種類が豊富"), ("半個室", "あり"), ("お支払い", "カード・QR決済")], note="価格は税込の目安です。実際のメニュー・料金は、店頭・お電話でご確認ください。"),
  sig,
  work("串を打ち、<br>焼き台へ。", photo(U("photo-1775379995350-43098b52d8ed"), "レモンを添えた焼き鳥の串のイメージ写真", 900, 600), [("産地", "鳥取県産の大山鶏を使っています。"), ("串打", "焼き鳥は、職人が一本ずつ串を打っていると紹介されています。"), ("酒", "レモンサワーの種類が豊富という紹介もあります。")], "内容は、お店の実際のやり方に合わせて書き直します。"),
  greeting("ごあいさつ", ["南浦和駅からすぐのこの場所で、", "焼き鳥と一杯を楽しんでもらえるお店です。", "仕事帰りにも、仲間とのお集まりにも、", "気軽にお立ち寄りください。"], "店主", "いいとこ鶏", None, vertical=False),
  reserve("席のご予約", "日にち・人数・時間を選ぶだけのイメージです。実際のご予約方法は、お店のご方針に合わせます。", line_text="今日のおすすめや、宴会コースのご案内をお届け。"),
  news([("12月01日", "忘年会・新年会のご予約を承ります。"), ("11月20日", "冬のおすすめメニューをお知らせします。"), ("11月01日", "年末年始の営業日をお知らせします。")], "店休日（要確認）"),
  faq([("営業時間を教えてください", "平日・祝前日は17:00〜24:00、土日祝は16:00〜24:00という掲載があります（ドリンクのラストオーダーは23:30）。"), ("宴会はできますか？", "飲み放題つきの宴会コースが4,000円（税込）からという掲載があります。送迎会のご予約も受け付けているとのことです。"),
       ("半個室はありますか？", "半個室があるという掲載があります。ご希望の人数は、お電話でご相談ください。"), ("駐車場はありますか？", "駐車場はないという掲載があります（要確認）。"), ("支払い方法は？", "クレジットカード・楽天ペイ・au PAY・PayPayなどに対応との掲載があります（要確認）。"),
       ("定休日はいつですか？", None), ("ひとりでも入れますか？", None), ("持ち帰りはできますか？", None)]),
  access(place, "JR南浦和駅から歩いて3分（グルメサイトの掲載より）", "%E5%9F%BC%E7%8E%89%E7%9C%8C%E3%81%95%E3%81%84%E3%81%9F%E3%81%BE%E5%B8%82%E5%8D%97%E5%8C%BA%E5%8D%97%E6%B5%A6%E5%92%8C%EF%BC%92%E4%B8%81%E7%9B%AE%EF%BC%94%EF%BC%94%E2%88%92%EF%BC%98"),
 ],
 css="""
.fv{border-bottom:6px solid var(--acc)}
.fv h1 .nm{font-size:clamp(50px,16.5vw,130px);letter-spacing:.02em;text-shadow:3px 3px 0 #B8301E;white-space:nowrap}
.lanterns{position:absolute;top:0;right:10px;display:flex;gap:6px;z-index:1}
.lanterns svg{width:48px;height:92px;transform-origin:top center;animation:swing 4s ease-in-out infinite}
.lanterns svg:nth-child(2){animation-delay:-2s}
@keyframes swing{50%{transform:rotate(4deg)}}
h2{font-weight:400;letter-spacing:.06em}
.tier .rank{font-family:"Yuji Boku",serif;font-weight:400}
.menu.dark{background:var(--acc)!important}
.menu .mcard{background:rgba(0,0,0,.18);border:1px solid rgba(255,255,255,.35);color:#F3EDE2}
.rep{background:var(--ink) !important}
.menu .tier{background:rgba(0,0,0,.12);border-color:rgba(255,255,255,.35)}
.menu .tier.top .rank{background:var(--ink)}
.buimap{background:var(--paper);overflow:hidden}
.bmap{position:relative;max-width:460px;margin:26px auto 0}
.bmap svg{width:100%;display:block}
.bmap button{position:absolute;transform:translate(-50%,-50%);width:38px;height:38px;border-radius:50%;border:2px solid var(--ink);background:var(--acc);color:#fff;font-weight:700;font-size:16px;cursor:pointer;box-shadow:2px 2px 0 var(--ink)}
.bmap button[aria-pressed="true"]{background:var(--gold);color:var(--ink)}
.bout{max-width:460px;margin:14px auto 0;min-height:4.5em;background:#fff;border:2px solid var(--ink);padding:10px 14px;box-shadow:4px 4px 0 var(--acc)}
.bout b{font-family:"Yuji Boku",serif;font-size:24px;margin-right:8px}
.note{font-size:13px;color:var(--sub);margin-top:10px;text-align:center}
.job b{font-family:"Yuji Boku",serif;font-weight:400}
""",
 js="""(function(){const m=document.querySelector(".bmap"),o=document.getElementById("bout");m.addEventListener("click",e=>{const b=e.target.closest("button");if(!b)return;m.querySelectorAll("button").forEach(x=>x.setAttribute("aria-pressed","false"));b.setAttribute("aria-pressed","true");o.innerHTML=`<b>${b.dataset.n}</b><small>${b.dataset.p}</small><br>${b.dataset.d}`})})();""",
)
