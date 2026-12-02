"""飲食店／焼き鳥のお手本。架空店舗「炭火やきとり 鳥久」"""
import random
from engine import *
import illust_kit as K

SLUG, LABEL, GROUP, ORDER = "food-yakitori", "焼き鳥・やきとん", "飲食店", 20
RESEARCH = ["鳥歐", "焼鳥どん", "やきとり大吉", "鳥貴族", "元祖くし丸", "七八（社内参考画像）", "焼き鳥ポスター（社内参考画像）", "旬肴和屋 美味（社内参考画像）", "やまとや（社内お手本）"]

place = {
 "name": "炭火やきとり 鳥久", "name_kana": "すみびやきとり とりきゅう", "category": "焼き鳥店", "genre": "飲食店/焼き鳥",
 "address": "埼玉県川越市新富町0-0-0（テスト用の架空店舗）", "area": "川越・新富町",
 "phone": "049-000-0000", "phone_digits": "0490000000",
 "hours": [{"day": d, "text": "定休日" if d == "月" else ("16:00〜22:00" if d == "日" else "17:00〜23:00")} for d in "月火水木金土日"],
 "closed_days": "月曜日", "rating": 4.1, "review_count": 203,
 "review_points": ["タレが濃すぎず、何本でも食べられるという声", "カウンターで焼き台が見えて楽しいという声", "仕事帰りに一人でも寄りやすいという声"],
 "price_level": "2,000〜4,000円", "website": None,
 "google_maps_url": "https://www.google.com/maps/search/?api=1&query=%E6%9C%AC%E5%B7%9D%E8%B6%8A%E9%A7%85",
 "business_status": "OPERATIONAL", "sources": ["test_fixture"], "notes": "お手本用の架空店舗。店名・住所・電話・価格・創業年はすべて架空",
}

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

C = dict(main="#1E1411", main2="#3A1F17", paper="#E9DFD0", wood="#D9CAB4", acc="#D2451E", ink="#1E1A17", gold="#E8A33A", line="#cdb48f", on="#F3EDE2", sub="#6a5546")
# 写真（2026-11-22 方針：トップは写真、ほかもフリー写真。Gemini画像ができたら img/hero-*.webp を差し替える）
def U(i, w=900, h=600):
    return f"https://images.unsplash.com/{i}?auto=format&fit=crop&w={w}&h={h}&q=70"
_L = "Unsplash License（商用利用可・クレジット不要）"

IMAGES = [{'use': 'トップ', 'url': 'img/hero-wide.webp, img/hero-tall.webp', 'source': 'Unsplash', 'page': 'https://unsplash.com/photos/a-plate-of-food-on-a-wooden-table-wklODYfFvmg', 'license': 'Unsplash License（商用利用可・クレジット不要）'},
          {'use': 'こだわり（焼き台）', 'url': 'img/work.webp', 'source': 'Unsplash', 'page': 'https://unsplash.com/photos/grilled-meat-skewers-on-a-serving-platter-z4MYbjYb5p0', 'license': 'Unsplash License（商用利用可・クレジット不要）'},
          {'use': 'お持ち帰り', 'url': 'img/takeout.webp', 'source': 'Unsplash', 'page': 'https://unsplash.com/photos/a-close-up-of-food-on-a-plate-on-a-table-t8GpZPPJkLk', 'license': 'Unsplash License（商用利用可・クレジット不要）'}]
IMAGES += [{"use": "品書き（五本盛り）", "url": "https://images.unsplash.com/photo-1775379995350-43098b52d8ed", "source": "Unsplash", "page": "https://unsplash.com/s/photos/yakitori（検索結果から選定）", "license": _L}, {"use": "品書き（七本盛り）", "url": "https://images.unsplash.com/photo-1766762462673-85a4dbfff363", "source": "Unsplash", "page": "https://unsplash.com/s/photos/yakitori（検索結果から選定）", "license": _L}, {"use": "品書き（十本盛り）", "url": "https://images.unsplash.com/photo-1783788357923-649e29b7b006", "source": "Unsplash", "page": "https://unsplash.com/s/photos/yakitori（検索結果から選定）", "license": _L}]
work_ph = photo("img/work.webp", "小さな焼き台の網の上で焼かれる串のイメージ写真")
takeout_ph = photo("img/takeout.webp", "ねぎをのせた焼き鳥の串のアップのイメージ写真")

G = dict(
 place=place, hero_alt="器に盛った、タレで焼いた焼き鳥の串のイメージ写真", title_genre="焼き鳥・持ち帰り", description="川越・新富町の炭火やきとり「鳥久」。備長炭で一本ずつ焼く焼き鳥と、仕事帰りの一杯に。お持ち帰りも承ります。",
 fonts_href="https://fonts.googleapis.com/css2?family=Yuji+Boku&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap",
 font_head='"Yuji Boku",serif', font_body='"Zen Kaku Gothic New",sans-serif', font_name='"Yuji Boku",serif', name_weight=400, colors=C,
 tex=dict(paper=fibers(.55,.45,.33), wood=noise(.45,.32,.18,.14,".7",5), main=grain_wood(.08,.04,.02,1.1), alt=asanoha("#B8301E", .08)),
 defs=defs, topper='<div class="lanterns" aria-hidden="true"><svg viewBox="0 0 90 170"><use href="#chochin"/></svg><svg viewBox="0 0 90 170"><use href="#chochin"/></svg></div>',
 area_line="川越・新富町　炭火やきとり", name_small="炭火やきとり", name_big="鳥久",
 catch="備長炭で、一本ずつ。<br>仕事帰りの一杯に、<br>焼きたてをどうぞ。", est="平成元年創業", hero=hero, btn2=("#reserve", "席を予約する"),
 nav=[("#menu", "串の品書き", "menu"), ("#takeout", "お持ち帰り", "bag"), ("#reserve", "ご予約", "cal"), ("#access", "営業時間", "pin")],
 share_title="炭火やきとり 鳥久（川越の焼き鳥）", schema="Restaurant",
 sections=[
  scene("今日は、<br>どんな一杯に。", "一人の晩酌から、仲間うちの飲み会まで。", [("カウンターで", "焼き台の<br>目の前で", "#seats"), ("仲間と", "小上がり<br>最大12名", "#seats"), ("おまかせで", "迷ったら<br>串盛りを", "#menu"), ("持ち帰りで", "ご家庭の<br>夕飯に", "#takeout")]),
  menu_tiers("串の<br>品書き", "迷ったら、その日のおすすめを盛り合わせる串盛りを。", [
    ("五", "五本盛り", "1,000", "円", None, "もも・ねぎま・つくね・かわ・レバー", photo(U("photo-1775379995350-43098b52d8ed"), "レモンを添えた焼き鳥の串のイメージ写真", 900, 600), False),
    ("七", "七本盛り", "1,400", "円", "人気", "五本に、その日のおすすめ二本", photo(U("photo-1766762462673-85a4dbfff363"), "木のテーブルに置かれた串焼きのイメージ写真", 900, 600), False),
    ("十", "十本盛り", "2,000", "円", "看板", "二人で分けるのにちょうどいい量", photo(U("photo-1783788357923-649e29b7b006"), "串焼きと卵黄のたれのイメージ写真", 900, 600), True)],
    [("もも・ねぎま（1本）", "200円"), ("つくね（1本）", "220円"), ("かわ・レバー（1本）", "180円"), ("生ビール（中）", "550円")]),
  sig,
  work("炭と、串と、<br>継ぎ足しのタレ。", work_ph, [("打つ", "朝のうちに一本ずつ串を打ちます。大きさをそろえると焼きむらが出ません。"), ("焼く", "備長炭の遠火で、返しながらじっくり焼きます。"), ("継ぐ", "タレは創業から継ぎ足し。塩とタレ、お好みで。")], "仕込みの内容は、お店の実際のやり方に合わせて書き直します。"),
  greeting("ごあいさつ", ["平成元年に、", "この新富町で焼き台に火を入れました。", "朝に串を打ち、夕方に炭をおこす。", "毎日同じことの繰り返しですが、", "それがいちばんの味だと思っています。", "一本からでも、どうぞ気軽に。"], "店主", "鳥久", "鳥<br>久"),
  space("席のご案内", plan_svg, [("カウンター", "10席。焼き台の目の前です。"), ("テーブル", "4名様×2卓。"), ("小上がり", "最大12名様。飲み会・歓送迎会に。")]),
  review(place, ["タレがちょうどいい", "焼き台が見える", "一人でも寄りやすい"]),
  flow("takeout", "お持ち帰り", "焼きたてを折箱に詰めてお渡しします。ご家庭の夕飯やおつまみに。", takeout_ph,
       '<div class="sizes"><div><b>五本</b>1人前</div><div><b>十本</b>2〜3人前</div><div><b>二十本</b>パーティーに</div></div>',
       [("お電話でご注文", "本数・種類・タレか塩かをお伝えください。"), ("焼き上がりの時間", "混み合う時間は少しお待たせします。目安をお伝えします。"), ("お店でお受け取り", "冷めてもおいしい焼き加減で詰めます。")]),
  reserve("席のご予約", "日にち・人数・時間を選ぶだけ。当日のご予約は17時まで受け付けるイメージです。", line_text="今日のおすすめ串や臨時休業をお知らせ。持ち帰りの注文もLINEで。"),
  news([("12月01日", "忘年会のご予約を承ります。"), ("11月20日", "冬限定の鶏スープを始めました。"), ("11月01日", "年末年始の営業日のご案内。")], "店休日（毎週月曜）"),
  faq([("定休日はいつですか？", "毎週月曜日です。"), ("一人でも入れますか？", "はい、カウンター席がございます。"), ("タレと塩は選べますか？", "選べます。迷ったらおまかせでもどうぞ。"),
       ("何人まで予約できますか？", "小上がりで最大12名様までです。"), ("持ち帰りは何本から頼めますか？", None), ("たばこは吸えますか？", None), ("駐車場はありますか？", None), ("カードや電子マネーは使えますか？", None)]),
  access(place, "西武新宿線 本川越駅から歩いて4分", "%E6%9C%AC%E5%B7%9D%E8%B6%8A%E9%A7%85"),
 ],
 css="""
.fv{border-bottom:6px solid var(--acc)}
.fv h1 .nm{font-size:clamp(84px,26vw,170px);letter-spacing:.02em;text-shadow:3px 3px 0 #B8301E}
.lanterns{position:absolute;top:0;right:10px;display:flex;gap:6px;z-index:1}
.lanterns svg{width:48px;height:92px;transform-origin:top center;animation:swing 4s ease-in-out infinite}
.lanterns svg:nth-child(2){animation-delay:-2s}
@keyframes swing{50%{transform:rotate(4deg)}}
h2{font-weight:400;letter-spacing:.06em}
.tier .rank{font-family:"Yuji Boku",serif;font-weight:400}
.menu.dark{background:var(--acc)!important}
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

SORA = dict(eyebrow="TORIKYU — CHARCOAL YAKITORI", tate="備長炭で、一本ずつ。", marquee=["備長炭で一本ずつ", "お持ち帰りもできます（表示例）", "仕事帰りの一杯に", "平成元年創業"], wm={"scene": "Sumibi", "menu": "Yakitori", "takeout": "Takeout", "access": "Welcome"}, dark="#1E1411", card="#FBF5EA")


# --- 参考デモ（Cafe Sora）と同じ並びにする ---
from sora_struct import strengths as _st, restructure as _rs
G["sections"] = _rs(G["sections"] + [_st("当店の強みは、<br>この3つです。", "派手なことはしません。代わりに、この3つを毎日続けています。", [('備長炭', '炭は、<br>火力の強い備長炭。', '遠赤外線でじっくり焼くから、<br>外は香ばしく、中はふっくら。', 'https://images.unsplash.com/photo-1775379995350-43098b52d8ed?auto=format&fit=crop&w=700&h=760&q=70', '焼き鳥のイメージ写真'), ('仕込み', '串打ちは、<br>毎日、店で。', '鶏は朝に届いたものを、その日のうちに串へ。<br>部位ごとに切り方を変えています。', 'https://images.unsplash.com/photo-1766762462673-85a4dbfff363?auto=format&fit=crop&w=700&h=760&q=70', '串のイメージ写真'), ('タレと塩', 'タレは、<br>継ぎ足しの味。', '塩とタレは、部位に合わせてお選びいただけます。<br>迷ったらお声がけください。', 'https://images.unsplash.com/photo-1783788357923-649e29b7b006?auto=format&fit=crop&w=700&h=760&q=70', '焼き鳥のイメージ写真')])])
SORA["wm"] = {**SORA.get("wm", {}), "strengths": "Strengths", "seats": "Seats"}

SORA["css"] = 'body{background:#E9DFD0}.scene,.str{background:#EFE6D8}.s-band{background-image:repeating-linear-gradient(90deg,rgba(210,69,30,.22) 0 14px,transparent 14px 28px)}'
SORA["dark_sections"] = ['work', 'seats', 'faq']
SORA["dark_sections"] = ['work', 'seats', 'faq']

SORA["dark_sections"] = []
SORA["css"] += ".work,.rv{background:#E0CDB0}"

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 kanban={"title": "まずは、この3つを。", "lead": "炭火で焼く、お店の定番です。",
         "items": [("つくね（1本）", "220円", "卵黄を落として食べる、ふっくらした練りつくね。", U("photo-1783788357923-649e29b7b006", 900, 900), "串焼きと卵黄のたれのイメージ写真"),
                   ("もも・ねぎま（1本）", "200円", "炭火で香ばしく焼いた、定番の二本。タレか塩で。", U("photo-1766762462673-85a4dbfff363", 900, 900), "木のテーブルに置かれた串焼きのイメージ写真"),
                   ("十本盛り", "2,000円", "二人で分けるのにちょうどいい、いちばん人気の盛り合わせ。", U("photo-1775379995350-43098b52d8ed", 900, 900), "レモンを添えた焼き鳥の串のイメージ写真")],
         "more": ("#menu", "お品書きをすべて見る")},
 story={"title": "つくねは、<br>味を変えながら楽しみます。", "lead": "最初はそのまま、途中で卵黄、最後は山椒で。",
        "src": U("photo-1783788357923-649e29b7b006", 900, 1100), "alt": "串焼きと卵黄のたれのイメージ写真",
        "steps": [("起", "まずはそのまま。炭の香りと、つくねのふっくらした食感から。"),
                  ("承", "次は卵黄をからめます。タレのこくがまろやかに変わります。"),
                  ("転", "途中で、ねぎまを一本。甘いねぎの香りで口の中をリセットします。"),
                  ("結", "最後は山椒を少しだけ。さっぱりと、もう一本が進む味です。")]},
 anshin={"title": "ご来店の前に", "lead": "お一人でも、ご家族やご友人とでも。",
         "tags": ["当日予約OK", "カウンター席あり", "小上がりあり（12名まで）", "お持ち帰りOK", "カード可", "お子様連れは小上がりへ"],
         "rows": [("席数", "カウンター10席・テーブル8席・小上がり12名"), ("個室・貸切", "個室はございません。小上がりは飲み会・歓送迎会で貸切にできます（要相談）"),
                  ("お支払い", "現金・クレジットカード・電子マネー・QR決済"), ("キャンセル規定", "前日までは無料。当日のキャンセルはお電話でご相談ください。"),
                  ("予約の締め切り", "17時まで（当日は空きがあればお電話で承ります）")],
         "notes": ["ご予約は、来店の時刻と人数をお電話でお知らせください。", "小上がりは貸切のご予約で、お料理の内容を事前にご相談いただけます。", "お持ち帰りは、焼き上がりまでお時間をいただく場合があります。"]},
 people={"title": "焼き台に立つのは、<br>この人です。", "lead": "串打ちから炭おこしまで、毎日ひとりで。",
         "items": [{"ini": "F", "role": "店主", "name": "ふじた", "stats": [("25", "年", "焼き台の経験"), ("300", "本", "朝に打つ串の目安"), ("37", "年", "お店の歴史")],
                    "quals": ["焼き鳥店での修業", "食品衛生責任者"], "msg": "朝に串を打ち、夕方に炭をおこします。"}]},
 updates={"title": "最近の、<br>お店のこと。", "lead": "年末の予定と、冬の限定のお知らせです。",
          "items": [("12.01", "お知らせ", "年末のお持ち帰りの予約を承ります", "img/takeout.webp", "焼きたての焼き鳥を折箱に詰めたイメージ写真"),
                    ("11.20", "季節の新メニュー", "冬限定の、ぼんじりと白ねぎの串を始めました", U("photo-1766762462673-85a4dbfff363", 600, 600), "木のテーブルに置かれた串焼きのイメージ写真"),
                    ("11.03", "今日の仕入れ", "朝、地鶏のもも肉を仕入れて、串を打ちました", "img/work.webp", "小さな焼き台の網の上で焼かれる串のイメージ写真")]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'kraft', 'pat': 'asanoha', 'alt': 'none', 'dark': 'velvet', 'darkpat': 'asanoha', 'glow': '#fff1d6', 'op': '.09'}
