"""整体・整骨院／鍼灸のお手本。架空店舗「はり・きゅう 灯（あかり）」"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "seitai-shinkyu", "鍼灸", "整体・整骨院", 30
RESEARCH = ["やの鍼灸治療院（美容鍼・はじめての方へ の構成）", "日本鍼灸師会 はじめての鍼灸Q&A", "全日本鍼灸学会 鍼灸の安全性（使い捨て鍼）",
            "エキテン 鍼灸院の口コミ傾向（痛くなかった・説明が丁寧）", "厚生労働省 はり・きゅうの療養費（同意書）"]

place = {
 "name": "はり・きゅう 灯", "name_kana": "はりきゅう あかり", "category": "鍼灸院", "genre": "整体・整骨院/鍼灸",
 "address": "香川県高松市瓦町0-0-0（テスト用の架空店舗）", "area": "高松・瓦町",
 "phone": "087-000-0000", "phone_digits": "0870000000",
 "hours": [{"day": d, "text": "定休日" if d in "水日" else ("9:00〜15:00" if d == "土" else "10:00〜20:00")} for d in "月火水木金土日"],
 "closed_days": "水曜日・日曜日", "rating": 4.9, "review_count": 52,
 "review_points": ["はじめてでも痛くなかったという声", "鍼の前に、使う鍼を見せて説明してくれるという声", "女性の鍼灸師で相談しやすいという声"],
 "price_level": "4,000〜7,000円", "website": None,
 "google_maps_url": "https://www.google.com/maps/search/?api=1&query=%E7%93%A6%E7%94%BA%E9%A7%85",
 "business_status": "OPERATIONAL", "sources": ["test_fixture"], "notes": "お手本用の架空店舗。店名・住所・電話・価格はすべて架空",
}

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".05" numOctaves="2" seed="11"/><feDisplacementMap in="SourceGraphic" scale="1"/></filter>'
 '<symbol id="hari" viewBox="0 0 20 120"><rect x="6" y="4" width="8" height="36" rx="2" fill="#C9A15B" stroke="#3B2F2A" stroke-width="1.5"/><path d="M10 40v76" stroke="#3B2F2A" stroke-width="1.2"/></symbol>'
 '<symbol id="mogusa" viewBox="0 0 60 50"><path d="M10 44q0-20 20-36q20 16 20 36z" fill="#D8CDB8" stroke="#3B2F2A" stroke-width="2"/><path d="M30 8q-4-6 2-8q2 4-2 8" fill="#E07A3C"/><path d="M24 2q8-6 4-12M34 0q6-6 0-12" stroke="#b9b0a4" stroke-width="2" fill="none" opacity=".7"/></symbol>'
 '<symbol id="pack" viewBox="0 0 50 80"><rect x="4" y="4" width="42" height="72" rx="6" fill="#fff" stroke="#3B2F2A" stroke-width="2"/><path d="M4 22h42" stroke="#3B2F2A"/><rect x="12" y="32" width="26" height="36" rx="4" fill="#F2E9DA"/><use href="#hari" x="18" y="34" width="14" height="32"/></symbol>'
)

hero = ('<svg class="hero-ill" viewBox="0 0 360 250" role="img" aria-label="鍼とお灸、使い捨ての鍼のパックのイメージイラスト"><rect width="360" height="250" rx="125" fill="#F2E9DA"/><g filter="url(#rough)">'
        '<circle cx="180" cy="125" r="96" fill="none" stroke="#C9A15B" stroke-width="1.5" stroke-dasharray="2 6"/>'
        '<use href="#hari" x="120" y="40" width="22" height="130"/><use href="#hari" x="150" y="30" width="22" height="130"/><use href="#hari" x="180" y="46" width="22" height="130"/>'
        '<use href="#mogusa" x="214" y="120" width="70" height="58"/><use href="#pack" x="72" y="120" width="44" height="70"/><path d="M60 196h240" stroke="#3B2F2A" stroke-width="2"/></g></svg>')

QA = [("itai", "痛くないですか？", "髪の毛くらいの細い鍼を使います。刺す時にチクッとすることはありますが、多くの方が「思ったより平気だった」と言われます。痛い時はすぐにやめます。", 0),
      ("hari", "鍼は使いまわしですか？", "1回ごとに使い捨ての鍼を使います。施術の前に、封を開けるところをお見せします。", 1),
      ("fuku", "服は脱ぐのですか？", "施術着をお貸しします。必要なところだけ出して、ほかはタオルでおおいます。", 2),
      ("atsui", "お灸は熱くないですか？", "じんわり温かい程度の、台座つきのお灸を使います。熱いと感じたらすぐに外します。", 3)]
qa = sec("hajime", "qa", h2("はじめての鍼、<br>気になることから。", "よく聞かれる4つです。押すと答えが出ます。") +
  '<div class="hq"><div class="hqb" role="tablist">' + "".join(f'<button type="button" role="tab" aria-selected="{"true" if i==0 else "false"}" data-i="{i}">{q}</button>' for k, q, a, i in QA) + '</div>'
  '<div class="hqa" aria-live="polite"><svg viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="56" fill="#F2E9DA"/><g id="hqi"></g></svg><p id="hqt"></p></div></div>')

C = dict(main="#3B2F2A", main2="#4B3E37", paper="#FBF8F2", wood="#F2E9DA", acc="#B5583A", ink="#2E2622", gold="#C9A15B", line="#e6dccb", on="#FBF8F2", sub="#6d625a")
G = dict(
 place=place, title_genre="鍼灸・美容鍼", description="高松・瓦町の鍼灸院「灯（あかり）」。使い捨ての鍼、女性鍼灸師、はじめての方にていねいに説明します。",
 fonts_href="https://fonts.googleapis.com/css2?family=Shippori+Mincho+B1:wght@600;800&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap",
 font_head='"Shippori Mincho B1",serif', font_body='"Zen Kaku Gothic New",sans-serif', name_weight=800, colors=C, radius="8px", rv_menu=True,
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs=defs, area_line="高松・瓦町　はり師・きゅう師（国家資格）", name_small="はり・きゅう", name_big="灯",
 catch="はじめての鍼は、<br>だれでも少しこわいものです。<br>ゆっくり説明してから始めます。", hero=hero, btn2=("#reserve", "ネットで予約する"), fixed2=("#reserve", "予約"),
 nav=[("#qa", "はじめて", "first"), ("#menu", "料金", "bag"), ("#first", "流れ", "talk"), ("#access", "アクセス", "pin")],
 share_title="はり・きゅう 灯（高松）", schema="HealthAndBeautyBusiness",
 sections=[
  scene("こんな時に、<br>来られる方が多いです。", "", [("肩こり", "長く続く<br>肩のはり", "#menu", ICONS["seat"]), ("冷え", "手足が<br>冷えやすい", "#menu", ICONS["house"]), ("眠り", "寝つきが<br>気になる", "#menu", ICONS["cal"]), ("美容鍼", "顔のはりを<br>整えたい", "#menu", ICONS["first"])], style="tile"),
  qa,
  price_table("料金", "すべて税込です。初回はカウンセリングの時間を長めにとります。", [
    ("はじめての方", [("初回（カウンセリング込み）", "75分", "4,950円")]),
    ("鍼灸", [("全身の鍼灸", "50分", "5,500円"), ("鍼灸＋お灸たっぷり", "70分", "6,600円")]),
    ("美容鍼", [("美容鍼（顔）", "50分", "6,600円"), ("美容鍼＋全身", "80分", "9,900円")])],
    note="病院の同意書があると、健康保険が使える場合があります。くわしくはお問い合わせください。"),
  flow("first", "はじめての日の流れ", "", None, "",
       [("カウンセリング", "気になること、病院に通っているかなどを伺います。"), ("鍼を見ていただく", "使い捨ての鍼の封を、目の前で開けます。"), ("施術", "痛い・熱いと感じたら、すぐに伝えてください。"), ("おやすみ", "終わったら、少しベッドで休んでください。")]),
  work("1回ずつ、<br>新しい鍼で。", '<svg viewBox="0 0 340 200" role="img" aria-label="使い捨ての鍼のパックとお灸のイメージイラスト"><rect width="340" height="200" rx="16" fill="#F2E9DA"/><g filter="url(#rough)"><use href="#pack" x="40" y="40" width="70" height="112"/><use href="#pack" x="120" y="40" width="70" height="112"/><use href="#mogusa" x="210" y="80" width="90" height="75"/><path d="M30 170h280" stroke="#3B2F2A" stroke-width="2"/></g></svg>',
       [("清潔", "鍼は1回ごとの使い捨てです。"), ("国家資格", "はり師・きゅう師の資格をもつ者が担当します。"), ("相談", "病院の治療と並行している方も、まずご相談ください。")]),
  greeting("ごあいさつ", ["鍼灸院は、入りにくい場所かもしれません。", "灯という名前には、", "帰り道がすこし明るくなるように、という思いをこめました。", "まずはお話を聞かせてください。"], "鍼灸師", "高木 あかり", None, vertical=False),
  space("院内のご案内", '<svg viewBox="0 0 340 200" role="img" aria-label="院内の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#3B2F2A" stroke-width="2"><rect x="8" y="8" width="324" height="170" rx="8"/><path d="M140 8v170"/><rect x="160" y="30" width="150" height="56" rx="6" fill="#F2E9DA"/><rect x="160" y="104" width="150" height="56" rx="6" fill="#F2E9DA"/><rect x="24" y="30" width="96" height="44" rx="6"/><path d="M50 178v-12h50v12" stroke="#B5583A"/></g>'
        '<g font-family="Zen Kaku Gothic New,sans-serif" font-size="12" fill="#2E2622"><text x="72" y="56" text-anchor="middle">受付・相談</text><text x="72" y="124" text-anchor="middle">更衣室</text><text x="235" y="62" text-anchor="middle">施術室1（個室）</text><text x="235" y="136" text-anchor="middle">施術室2（個室）</text><text x="75" y="162" fill="#B5583A" text-anchor="middle">入口</text></g></svg>',
        [("施術室", "扉のある個室が2つ。"), ("更衣室", "施術着とタオルをご用意しています。"), ("担当", "女性の鍼灸師が担当します。")]),
  review(place, ["痛くなかった", "鍼を見せてくれる", "女性の鍼灸師"]),
  reserve("ネット予約", "日にち・メニュー・時間を選ぶだけ。", mode="menu", menus=["初回", "全身の鍼灸", "美容鍼", "美容鍼＋全身"], line_text="空き状況や、季節のお灸の話をときどきお届けします。"),
  news([("12月01日", "年末は12月28日まで受け付けます。"), ("11月15日", "冬のお灸たっぷりコースを始めました。"), ("11月01日", "土曜日は15時までです。")], "定休日（水曜・日曜）"),
  faq([("健康保険は使えますか？", "病院の同意書があれば、使える場合があります。"), ("妊娠中でも受けられますか？", None), ("美容鍼で内出血することはありますか？", "まれに小さな内出血が出ることがあります。くわしくは施術前にご説明します。"),
       ("男性も受けられますか？", None), ("駐車場はありますか？", None), ("カードや電子マネーは使えますか？", None)]),
  access(place, "ことでん瓦町駅から歩いて4分", "%E7%93%A6%E7%94%BA%E9%A7%85", title="受付時間・アクセス"),
 ],
 css="""
.fv{background:#FBF8F2;color:#2E2622}
.fv .area,.fv .catch{color:#2E2622}
.fv h1 .nm{font-size:clamp(110px,34vw,220px);color:#3B2F2A;line-height:1}
.fv h1 .nm::after{content:"";display:inline-block;width:.18em;height:.18em;border-radius:50%;background:#E07A3C;box-shadow:0 0 30px 10px rgba(224,122,60,.35);vertical-align:top;margin-left:.08em}
.fv .status{background:#fff;border-color:#e6dccb}.fv .btn.line{color:#2E2622;border-color:#2E2622}.fv .cap{color:#6d625a}
.tile a{background:#F2E9DA;border:none}
.hajime{background:#fff}
.hq{display:grid;gap:14px;margin-top:18px}
.hqb{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.hqb button{min-height:60px;padding:8px 10px;border:1.5px solid #3B2F2A;background:#fff;border-radius:8px;font:inherit;font-weight:700;line-height:1.4;cursor:pointer}
.hqb button[aria-selected="true"]{background:#3B2F2A;color:#FBF8F2}
.hqa{display:grid;grid-template-columns:90px 1fr;gap:14px;align-items:center;background:#fff;border:1px solid #e6dccb;border-radius:12px;padding:16px}
.hqa p{margin:0;line-height:1.9}
.menu{background:#F2E9DA}
.job{border-top-color:#C9A15B}.job b{color:#B5583A}
@media(min-width:760px){.hq{grid-template-columns:1fr 1fr;align-items:start}}
""",
 js="""(function(){const A=%s;const I=['<path d="M60 20v76" stroke="#3B2F2A" stroke-width="1.2"/><rect x="56" y="14" width="8" height="24" rx="2" fill="#C9A15B"/><circle cx="60" cy="98" r="10" fill="none" stroke="#B5583A" stroke-dasharray="2 3"/>','<use href="#pack" x="38" y="22" width="44" height="76"/>','<rect x="28" y="40" width="64" height="44" rx="10" fill="#fff" stroke="#3B2F2A" stroke-width="2"/><path d="M28 56h64" stroke="#C9A15B" stroke-width="6"/>','<use href="#mogusa" x="30" y="40" width="60" height="50"/>'];
const bs=[...document.querySelectorAll(".hqb button")];function s(b){const i=+b.dataset.i;bs.forEach(x=>x.setAttribute("aria-selected",x===b));document.getElementById("hqt").textContent=A[i];document.getElementById("hqi").innerHTML=I[i]}
bs.forEach(b=>b.onclick=()=>s(b));s(bs[0]);})();""" % (str([a for _, _, a, _ in QA]).replace("'", '"')),
)


from sora_conf import apply_sora
apply_sora(globals(), "shinkyu")

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 aki={"title": "直近の空き状況", "lead": "○ 空きあり　△ 残りわずか　× 満席。初回は時間を長めにとります。", "times": ["10:00", "12:00", "14:00", "17:00", "19:00"]},
 people={"title": "担当するのは、<br>この人です。", "lead": "はり・きゅうの経験を、数字でお伝えします。",
         "items": [{"ini": "タ", "role": "鍼灸師・院長", "name": "たかぎ", "stats": [("14", "年", "鍼灸の施術歴"), ("4", "万人", "施術した方"), ("75", "分", "初回のカウンセリング時間")],
                    "quals": ["はり師・きゅう師（国家資格）"], "msg": "使い捨ての鍼を、お客様の目の前で開けてからお使いします。"}]},
 anshin={"title": "ご来店の前に", "lead": "鍼が初めての方も、流れを先にご説明します。",
         "tags": ["初回はカウンセリング込み", "使い捨ての鍼", "着替え貸出", "予約優先", "駐車場あり", "カード可"],
         "rows": [("受付時間", "平日 10:00〜20:00（土曜は15:00まで）"), ("お支払い", "現金・クレジットカード・交通系IC・QR決済"), ("キャンセル", "前日までにお電話でご連絡ください"), ("予約の締め切り", "来院の1時間前まで")],
         "notes": ["体調がすぐれない時や、妊娠中の方は、事前にお伝えください。", "鍼が苦手な方は、お灸のみのコースも承ります。"]},
 updates={"title": "コラムと、<br>お知らせ。", "lead": "お灸や鍼の話、お知らせを載せています。",
          "items": [("12.01", "コラム", "冬の手足の冷えと、お灸の取り入れ方", PX(8313243, 600, 600), "お灸のイメージ写真"),
                    ("11.22", "コラム", "はじめての鍼で、よくいただく質問", PX(6193364, 600, 600), "鍼のイメージ写真"),
                    ("11.01", "お知らせ", "土曜日は15時までの営業です", PX(7795827, 600, 600), "院内のイメージ写真")]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'fiber', 'pat': 'ripple', 'alt': 'asanoha', 'dark': 'velvet', 'glow': '#ffffff', 'op': '.09'}
