"""飲食店／焼肉のお手本。架空店舗「炭火焼肉 うし匠」"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "food-yakiniku", "焼肉・ホルモン", "飲食店", 60
RESEARCH = ["焼肉 真和（Retty）", "博多 個室焼肉 牛光（ぐるなび）", "個室焼肉 イトーロイン（ぐるなび）", "個室焼肉 神戸牛官兵衛（ぐるなび）", "和牛焼肉 賽（ぐるなび）", "完全個室 焼肉雅 金山店（ぐるなび）"]

place = {
 "name": "炭火焼肉 うし匠", "name_kana": "すみびやきにく うししょう", "category": "焼肉店", "genre": "飲食店/焼肉",
 "address": "岐阜県大垣市高屋町0-0-0（テスト用の架空店舗）", "area": "大垣・高屋町",
 "phone": "0584-00-0000", "phone_digits": "0584000000",
 "hours": [{"day": d, "text": "定休日" if d == "火" else ("11:30〜14:00, 17:00〜23:00" if d in "土日" else "17:00〜23:00")} for d in "月火水木金土日"],
 "closed_days": "火曜日", "rating": 4.3, "review_count": 238,
 "review_points": ["精肉店の直営で、赤身がおいしいという声", "個室があり、家族の記念日に使ったという声", "店員さんが焼き方を教えてくれるという声"],
 "price_level": "4,000〜8,000円", "website": None,
 "google_maps_url": "https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E5%9E%A3%E9%A7%85",
 "business_status": "OPERATIONAL", "sources": ["test_fixture"], "notes": "お手本用の架空店舗。店名・住所・電話・価格はすべて架空",
}

def slice_(id_, c1, c2, marb=True, seed=1):
    m = "".join(f'<path d="M{10+i*14} {8+(i%3)*6}q8 6 16 2" stroke="#fff" stroke-opacity=".75" stroke-width="2" fill="none"/>' for i in range(6)) if marb else ""
    return (f'<symbol id="{id_}" viewBox="0 0 100 50"><linearGradient id="g{id_}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
            f'<path d="{blob(50,25,46,18,10,.08,seed,-.05)}" fill="url(#g{id_})"/>{m}</symbol>')
COW = "M40 70c10-20 40-30 90-30h90c20-14 40-14 52-4l18 12-6 14-18-2c-4 20-10 36-26 46l4 50h-18l-6-42c-30 6-70 6-104 0l-6 42h-18l2-50c-22-6-40-16-48-30-8 0-16-2-14-12z"
defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="7"/><feDisplacementMap in="SourceGraphic" scale="1.8"/></filter>'
 + slice_("m-karubi", "#C9373B", "#8E1F24", True, 1) + slice_("m-rosu", "#B83235", "#7E1A1E", True, 2) + slice_("m-harami", "#9E2A2C", "#6B1517", False, 3) + slice_("m-tan", "#E7A3A0", "#C97A77", False, 4)
 + '<radialGradient id="gCoal" cx=".5" cy=".4"><stop offset="0" stop-color="#FFB347"/><stop offset=".5" stop-color="#E2541F"/><stop offset="1" stop-color="#3a1a10"/></radialGradient>'
 '<symbol id="shichirin" viewBox="0 0 220 160"><path d="M20 60h180l-16 92H36z" fill="#C9A06A" stroke="#1A1514" stroke-width="3"/><path d="M28 80h164" stroke="#1A1514" stroke-width="2"/><ellipse cx="110" cy="60" rx="92" ry="22" fill="url(#gCoal)" stroke="#1A1514" stroke-width="3"/>'
 + "".join(f'<path d="M{24+i*14} {52-abs(i-6)*2}l0 {16+abs(i-6)*0}" stroke="#2a2a2a" stroke-width="2"/>' for i in range(13)) + '<path d="M22 60h176" stroke="#2a2a2a" stroke-width="2"/><path d="M40 52h140M34 68h152" stroke="#2a2a2a" stroke-width="1.5"/></symbol>'
 f'<symbol id="cow" viewBox="0 0 320 220"><path d="{COW}" fill="#2A2321" stroke="#C9A24A" stroke-width="3" stroke-linejoin="round"/><path d="M266 44q-10-16 4-28M290 44q14-10 26-4" stroke="#F4EFE8" stroke-width="6" fill="none" stroke-linecap="round"/><ellipse cx="300" cy="58" rx="12" ry="6" fill="#2A2321" stroke="#C9A24A" stroke-width="2" transform="rotate(20 300 58)"/><path d="M44 74q-22 14-18 56" stroke="#C9A24A" stroke-width="3" fill="none"/><path d="M22 128l8 8" stroke="#C9A24A" stroke-width="6" stroke-linecap="round"/><circle cx="282" cy="60" r="3" fill="#C9A24A"/>'
 '<path d="M110 40v94M170 40v96M220 46v80M80 96h170" stroke="#C9A24A" stroke-opacity=".4" stroke-dasharray="5 6" fill="none"/></symbol>'
 '<symbol id="sara" viewBox="0 0 200 100"><ellipse cx="100" cy="64" rx="94" ry="30" fill="#1A1514"/><ellipse cx="100" cy="58" rx="94" ry="30" fill="#2E2826" stroke="#C9A24A" stroke-width="2"/></symbol>'
)

def plate(label, items):
    u = "".join(f'<use href="#{it}" x="{24+i*(150/max(1,len(items)-1)):.0f}" y="{30+(i%2)*14}" width="62" height="31" transform="rotate({-12+i*6} {55+i*30} 50)"/>' for i, it in enumerate(items))
    return f'<svg viewBox="0 0 200 100" role="img" aria-label="{label}のイメージイラスト"><g filter="url(#rough)"><use href="#sara"/>{u}<path d="M150 40q8 10 0 20" stroke="#6E9A4E" stroke-width="5" fill="none"/></g></svg>'

hero = ('<svg class="hero-ill" viewBox="0 0 360 270" role="img" aria-label="炭火の七輪の網の上で焼ける肉のイメージイラスト"><circle cx="180" cy="120" r="112" fill="#3a1414"/><circle cx="180" cy="120" r="112" fill="none" stroke="#C9A24A" stroke-width="2"/><g filter="url(#rough)">'
        '<use href="#shichirin" x="50" y="100" width="260" height="189"/><use href="#m-karubi" x="86" y="120" width="90" height="45" transform="rotate(-8 130 140)"/><use href="#m-rosu" x="176" y="118" width="90" height="45" transform="rotate(10 220 140)"/><use href="#m-tan" x="140" y="146" width="80" height="40"/>'
        '<use href="#sara" x="250" y="210" width="110" height="55"/><use href="#m-harami" x="266" y="216" width="70" height="35"/></g>'
        '<g class="steam" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="3"><path d="M130 110q-8-12 0-24t0-24"/><path d="M190 104q-8-12 0-24t0-24"/><path d="M240 112q-8-12 0-24t0-24"/></g></svg>')

PARTS = [("タン", "舌", 90, 34, "薄切りはさっと、厚切りは表面に焼き色がつくまで。塩とレモンで。"),
         ("肩ロース", "肩", 66, 30, "赤身と脂のバランスがよく、焼きすぎないのがこつ。"),
         ("リブロース", "背中", 50, 26, "きめ細かいさし。片面をしっかり、裏はさっと。"),
         ("サーロイン", "腰", 37, 30, "脂の甘みが強い部位。タレより塩やわさびで。"),
         ("ハラミ", "横隔膜", 52, 52, "赤身のようでやわらか。タレでも塩でも。"),
         ("カルビ（バラ）", "あばら", 46, 62, "脂が多くジューシー。焼きすぎず、タレで。"),
         ("ランプ・イチボ", "おしり", 22, 40, "赤身のうまみが強い。中が少し赤いくらいで。"),
         ("ホルモン", "腸", 34, 66, "皮目からじっくり。脂が落ちて縮んできたら食べごろ。")]
sig = sec("buimap", "parts", h2("牛の、<br>どこを焼きますか。", "牛の絵の部位を押すと、特徴とおいしい焼き方が出ます。") +
  '<div class="bmap"><svg viewBox="0 0 320 220" aria-hidden="true"><use href="#cow"/></svg>' +
  "".join(f'<button type="button" style="left:{x}%;top:{y}%" data-n="{n}" data-p="{p}" data-d="{d}" aria-label="{n}（{p}）">{i+1}</button>' for i, (n, p, x, y, d) in enumerate(PARTS)) +
  '</div><p class="bout" id="bout" aria-live="polite">番号を押してください</p><p class="note">部位と焼き方は一般的な目安です。その日の部位はお店でお尋ねください。</p>')

plan_svg = ('<svg viewBox="0 0 340 220" role="img" aria-label="店内の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#1A1514" stroke-width="2"><rect x="8" y="8" width="324" height="190"/>'
            + "".join(f'<rect x="{x}" y="{y}" width="70" height="56" fill="#efe6d4"/><circle cx="{x+35}" cy="{y+28}" r="10" fill="#E2541F" opacity=".5"/>' for x, y in [(24,24),(104,24),(24,100)]) +
            '<rect x="190" y="24" width="126" height="70" fill="#f3e1d6"/><path d="M253 24v70" stroke-dasharray="4 4"/><rect x="190" y="110" width="126" height="70" fill="#f3e1d6"/><path d="M110 198v-14h50v14" stroke="#B8302F"/></g>'
            '<g font-family="Zen Kaku Gothic New,sans-serif" font-size="12" fill="#1A1514"><text x="90" y="176" text-anchor="middle">テーブル 4名×3</text><text x="253" y="64" text-anchor="middle">個室 4名×2</text><text x="253" y="150" text-anchor="middle">個室（〜12名）</text><text x="135" y="182" text-anchor="middle" fill="#B8302F">入口</text></g></svg>')

C = dict(main="#1A1514", main2="#2A2321", paper="#F4EFE8", wood="#E7DCCB", acc="#B8302F", ink="#1A1514", gold="#C9A24A", line="#d9cdb9", on="#F4EFE8", sub="#62574e")
G = dict(
 place=place, title_genre="焼肉・個室", description="大垣・高屋町の「炭火焼肉 うし匠」。精肉店直営の黒毛和牛を炭火で。家族の記念日や会食に個室もあります。",
 fonts_href="https://fonts.googleapis.com/css2?family=Zen+Antique&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap",
 font_head='"Zen Antique",serif', font_body='"Zen Kaku Gothic New",sans-serif', name_weight=400, colors=C,
 tex=dict(paper=noise(.4,.3,.2,.08,".8",3), wood=noise(.4,.3,.2,.1,".7",6), main=noise(1,.8,.5,.05,".6",9), alt=noise(.4,.3,.2,.08,".8",3)),
 defs=defs, ticker=["精肉店直営　その日の部位は黒板で（表示例）", "個室は2名様から。記念日のケーキの持ち込みはご相談ください（表示例）"],
 area_line="大垣・高屋町　精肉店直営の炭火焼肉", name_small="炭火焼肉", name_big="うし匠",
 catch="精肉店が選んだ黒毛和牛を、<br>炭火でひと切れずつ。", hero=hero, btn2=("#reserve", "個室を予約する"),
 nav=[("#menu", "お品書き", "menu"), ("#parts", "部位と焼き方", "first"), ("#reserve", "ご予約", "cal"), ("#access", "営業時間", "pin")],
 share_title="炭火焼肉 うし匠（大垣の焼肉）", schema="Restaurant",
 sections=[
  scene("どんな日の<br>焼肉ですか。", "家族の記念日から、会社の会食まで。", [("家族で", "個室で<br>ゆっくり", "#seats"), ("記念日に", "特選の<br>盛り合わせ", "#menu"), ("会食・接待", "個室<br>〜12名", "#seats"), ("昼に", "土日の<br>焼肉ランチ", "#menu")]),
  menu_tiers("盛り合わせ", "迷ったら、その日の部位を盛り合わせで。二人前からです。", [
   ("並", "うし匠盛り", "3,980", "円（2人前）", None, "カルビ・ロース・ハラミ・タン", plate("うし匠盛り", ["m-karubi", "m-rosu", "m-harami", "m-tan"]), False),
   ("上", "上盛り", "5,980", "円（2人前）", "人気", "上カルビ・上ロース・厚切りタン・希少部位", plate("上盛り", ["m-karubi", "m-rosu", "m-tan", "m-harami", "m-rosu"]), False),
   ("特選", "特選盛り", "8,800", "円（2人前）", "看板", "サーロイン・シャトーブリアンなど、その日いちばんの部位", plate("特選盛り", ["m-rosu", "m-karubi", "m-rosu", "m-tan", "m-karubi", "m-harami"]), True)],
   [("上タン塩", "1,980円"), ("ハラミ", "1,480円"), ("ホルモン盛り", "1,280円"), ("冷麺", "990円"), ("土日の焼肉ランチ", "1,650円")]),
  sig,
  work("切り方で、<br>味が変わる。", f'<svg viewBox="0 0 340 200" role="img" aria-label="まな板の上の肉と包丁のイメージイラスト"><rect width="340" height="200" fill="#2A2321"/><g filter="url(#rough)"><rect x="20" y="40" width="300" height="140" rx="6" fill="#C9A06A"/><path d="{blob(140,110,100,44,12,.06,5)}" fill="#A92A2E"/>' + "".join(f'<path d="M{70+i*24} 74q6 36 0 72" stroke="#F4EFE8" stroke-opacity=".7" stroke-width="2" fill="none"/>' for i in range(6)) + '<use href="#m-rosu" x="230" y="70" width="80" height="40"/><use href="#m-rosu" x="236" y="110" width="80" height="40"/></g></svg>',
       [("選ぶ", "精肉店の目で、その日いちばんの一頭を選びます。"), ("切る", "部位ごとに厚さと向きを変えて切り分けます。"), ("焼く", "炭火の網で。焼き方は店員がお伝えします。")], "内容は、お店の実際のやり方に合わせて書き直します。"),
  space("席のご案内", plan_svg, [("テーブル", "4名様×3卓。"), ("個室", "4名様×2室、12名様まで1室。全席に煙を吸う焼き台。"), ("お子様", "お子様用のいすと取り皿があります。")]),
  greeting("ごあいさつ", ["祖父の代からの精肉店の隣に、", "焼肉の店を開きました。", "肉屋だからこそ、", "いい肉をいい厚さで出せると思っています。", "どうぞ、焼きたてを。"], "店主", "うし匠", "牛<br>匠"),
  review(place, ["赤身がおいしい", "記念日に使える", "焼き方を教えてくれる"]),
  flow("kinen", "記念日のご予約", "誕生日や結婚記念日に。", None, "", [("個室を予約", "ネットかお電話で。記念日であることをお伝えください。"), ("メッセージプレート", "デザートにお名前を入れられます（要予約）。"), ("当日", "記念写真もお撮りします。")]),
  reserve("席・個室のご予約", line_text="今日の希少部位や、空いている個室をお知らせ。"),
  news([("12月01日", "年末年始のご予約を承ります。"), ("11月20日", "土日の焼肉ランチを始めました。"), ("11月01日", "希少部位「ザブトン」が入りました。")], "店休日（毎週火曜）"),
  faq([("定休日はいつですか？", "毎週火曜日です。"), ("個室は何名から使えますか？", "2名様からご利用いただけます。"), ("子ども連れでも大丈夫ですか？", "はい、お子様用のいすがあります。"),
       ("食べ放題はありますか？", None), ("ケーキの持ち込みはできますか？", None), ("駐車場はありますか？", None), ("カードや電子マネーは使えますか？", None)]),
  access(place, "JR大垣駅から車で8分", "%E5%A4%A7%E5%9E%A3%E9%A7%85"),
 ],
 css="""
.fv h1 .nm{font-size:clamp(80px,25vw,170px);color:#F4EFE8;letter-spacing:.02em}
.fv h1 small{color:#C9A24A}
h2{font-weight:400}
.buimap{background:var(--main)!important;color:var(--on)}
.bmap{position:relative;max-width:520px;margin:26px auto 0}
.bmap svg{width:100%;display:block}
.bmap button{position:absolute;transform:translate(-50%,-50%);width:36px;height:36px;border-radius:50%;border:2px solid #C9A24A;background:#B8302F;color:#fff;font-weight:700;cursor:pointer}
.bmap button[aria-pressed="true"]{background:#C9A24A;color:#1A1514}
.bout{max-width:520px;margin:14px auto 0;min-height:4.5em;background:#2A2321;border:1px solid #C9A24A;padding:12px 14px}
.bout b{font-family:"Zen Antique",serif;font-size:24px;margin-right:8px;color:#C9A24A}
.note{font-size:13px;opacity:.75;margin-top:10px;text-align:center}
.tier .rank{font-weight:400}
.job b{font-family:"Zen Antique",serif;font-weight:400}
.rep{background:#3a1414!important}
""",
 js="""(function(){const m=document.querySelector(".bmap"),o=document.getElementById("bout");m.addEventListener("click",e=>{const b=e.target.closest("button");if(!b)return;m.querySelectorAll("button").forEach(x=>x.setAttribute("aria-pressed","false"));b.setAttribute("aria-pressed","true");o.innerHTML=`<b>${b.dataset.n}</b><small>${b.dataset.p}</small><br>${b.dataset.d}`})})();""",
)


from sora_conf import apply_sora
apply_sora(globals(), "yakiniku")

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 kanban={"title": "まずは、この3つを。", "lead": "精肉店の隣だから、部位の選び方でお出しします。",
         "items": [("特選盛り", "8,800円（2人前）", "サーロインなど、その日いちばんの部位をそろえた看板の盛り合わせです。", PX(1212277, 900, 900), "厚切りのお肉のイメージ写真"),
                   ("上盛り", "5,980円（2人前）", "上カルビ・上ロースに、厚切りタンと希少部位を一つ。", PX(8477355, 900, 900), "網の上で焼くお肉のイメージ写真"),
                   ("上タン塩", "1,980円", "厚切りのタンを塩で。レモンを絞ってさっぱりと。", PX(8935365, 900, 900), "炭火で焼いた肉のイメージ写真")],
         "more": ("#menu", "品書きをすべて見る")},
 story={"title": "上タン塩は、<br>四つの順で味わいます。", "lead": "厚切りのタンを、焼き加減で味わいます。",
        "src": PX(8935365, 900, 1100), "alt": "炭火で焼いた肉のイメージ写真",
        "steps": [("起", "まずは、塩だけで。炭の香ばしさと、タンの歯ごたえから。"),
                  ("承", "レモンを絞って、さっぱりと。脂の甘さが引き立ちます。"),
                  ("転", "ごま油の香りを足して。焼き網の温度で、味がふくらみます。"),
                  ("結", "最後は冷麺で。さっぱりした後味で、次の一枚へ進めます。")]},
 anshin={"title": "ご来店の前に", "lead": "ご家族、記念日、会食まで。",
         "tags": ["当日予約OK", "個室あり（12名様まで）", "記念日の対応OK", "お子様連れOK", "個室は2名様から", "カード可"],
         "rows": [("席数", "テーブル4名様×3卓"), ("個室・貸切", "個室4名様×2室、12名様まで1室（個室は2名様から）"),
                  ("お支払い", "現金・クレジットカード・電子マネー・QR決済"), ("キャンセル規定", "個室は前日までにお電話でご連絡ください。当日のキャンセルはご相談ください。"),
                  ("予約の締め切り", "17時まで（当日の空きはお電話でご確認ください）")],
         "notes": ["記念日のケーキの持ち込みは、ご予約の時にご相談ください。", "お子様用のいすと取り皿を、ご用意しています。", "個室は、煙の少ない焼き台をご案内します。"]},
 people={"title": "肉を選んで、焼くのは<br>この人です。", "lead": "精肉店で育った目で、一頭ずつ選んでいます。",
         "items": [{"ini": "O", "role": "店主", "name": "おくだ", "stats": [("35", "年", "肉を見てきた年数"), ("2", "回", "週に肉を選ぶ回数"), ("3", "部位", "毎日、盛り合わせの部位を決める数")],
                    "quals": ["精肉店での修業", "食肉の目利き"], "msg": "いい肉を、いい厚さで出すことを大切にしています。"}]},
 updates={"title": "最近の、<br>お店のこと。", "lead": "年末の予定と、週末の新しいランチです。",
          "items": [("12.01", "お知らせ", "年末年始のご予約を承ります", PX(1212277, 600, 600), "厚切りのお肉のイメージ写真"),
                    ("11.20", "季節の新メニュー", "土日限定の焼肉ランチを始めました", PX(8477355, 600, 600), "網の上で焼くお肉のイメージ写真"),
                    ("11.03", "今日の仕入れ", "希少部位のザブトンが入りました", PX(3997609, 600, 600), "炭火の焼き台のイメージ写真")]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'kraft', 'pat': 'kikko', 'alt': 'none', 'dark': 'velvet', 'darkpat': 'kikko', 'glow': '#ffe9d2', 'op': '.08'}
