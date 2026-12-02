"""美容院／エステ・脱毛のお手本。架空店舗「プライベートエステ 和花」"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "beauty-esthe", "エステ・脱毛", "美容院", 40
RESEARCH = ["大手エステの口コミ（勧誘への不満が多い：みん評 ジェイエステティック・TBC）", "群馬県 エステ・脱毛の契約トラブル注意", "ホットペッパービューティーアカデミー エステ利用実態調査",
            "やの鍼灸治療院（美容鍼のクーポン構成）", "ネイル・美容室の調査（beauty-nail・beauty-hair と共通）"]

place = {
 "name": "プライベートエステ 和花", "name_kana": "ぷらいべーとえすて のどか", "category": "エステサロン", "genre": "美容院/エステ",
 "address": "広島県福山市元町0-0-0（テスト用の架空店舗）", "area": "福山・元町",
 "phone": "084-000-0000", "phone_digits": "0840000000",
 "hours": [{"day": d, "text": "定休日" if d in "日月" else "10:00〜19:00"} for d in "月火水木金土日"],
 "closed_days": "日曜日・月曜日", "rating": 4.8, "review_count": 64,
 "review_points": ["勧誘がなく、気持ちよく帰れたという声", "完全個室で、ほかのお客さんと会わないという声", "料金が最初から分かっていて安心だったという声"],
 "price_level": "5,000〜12,000円", "website": None,
 "google_maps_url": "https://www.google.com/maps/search/?api=1&query=%E7%A6%8F%E5%B1%B1%E9%A7%85",
 "business_status": "OPERATIONAL", "sources": ["test_fixture"], "notes": "お手本用の架空店舗。店名・住所・電話・価格はすべて架空",
}

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="7"/><feDisplacementMap in="SourceGraphic" scale="1"/></filter>'
 '<symbol id="ebed" viewBox="0 0 300 120"><rect x="10" y="40" width="280" height="30" rx="14" fill="#fff" stroke="#6D7F73" stroke-width="2"/><rect x="20" y="30" width="190" height="16" rx="8" fill="#E9EFE9" stroke="#6D7F73" stroke-width="2"/><path d="M50 70v40M250 70v40" stroke="#B9C4BC" stroke-width="8"/></symbol>'
 '<symbol id="leaf2" viewBox="0 0 80 120"><path d="M40 118V40" stroke="#6D7F73" stroke-width="3"/>' + "".join(f'<path d="M40 {y}q{s*30} -20 {s*34} -46q{-s*30} 10 {-s*34} 46z" fill="#A9BFA8"/>' for y, s in [(100, 1), (80, -1), (60, 1), (44, -1)]) + '</symbol>'
 '<symbol id="jar" viewBox="0 0 60 60"><rect x="8" y="20" width="44" height="34" rx="8" fill="#fff" stroke="#6D7F73" stroke-width="2"/><rect x="6" y="10" width="48" height="12" rx="4" fill="#D9B7A6" stroke="#6D7F73" stroke-width="2"/></symbol>'
 '<symbol id="towel2" viewBox="0 0 120 60">' + "".join(f'<rect x="6" y="{6+i*16}" width="108" height="14" rx="7" fill="{c}" stroke="#6D7F73" stroke-width="1.5"/>' for i, c in enumerate(["#fff", "#E9EFE9", "#F3E3DA"])) + '</symbol>'
)

hero = ('<svg class="hero-ill" viewBox="0 0 360 260" role="img" aria-label="静かな個室のベッドとタオル、植物のイメージイラスト"><rect width="360" height="260" rx="130" ry="130" fill="#E9EFE9"/><g filter="url(#rough)">'
        '<path d="M60 50h120v80H60z" fill="#fff" stroke="#6D7F73" stroke-width="2"/><path d="M120 50v80M60 90h120" stroke="#6D7F73"/><circle cx="270" cy="70" r="26" fill="#F3E3DA"/>'
        '<use href="#ebed" x="30" y="120" width="260" height="104"/><use href="#towel2" x="200" y="104" width="90" height="45"/><use href="#leaf2" x="280" y="110" width="70" height="105"/><use href="#jar" x="60" y="114" width="40" height="40"/></g></svg>')

NAYAMI = [("kansou", "乾燥・くすみ", "保湿フェイシャル", "60分", "6,600円", "ゆっくり保湿して、肌をやわらかく整えるコースです。"),
          ("keana", "毛穴・ざらつき", "毛穴ケアフェイシャル", "75分", "8,800円", "汚れを落として、引きしめのパックで仕上げます。"),
          ("mukumi", "むくみ・疲れ", "リンパボディ", "60分", "7,700円", "脚や背中を中心に、オイルでゆっくり流します。"),
          ("datsumou", "ムダ毛", "光脱毛（両わき）", "15分", "2,200円", "1回ごとのお支払いです。回数券を無理にはすすめません。")]
shindan = sec("shindan", "nayami", h2("気になることを、<br>えらんでください。", "合いそうなコースと、時間・料金が出ます。料金はこれ以外にかかりません。") +
  '<div class="nd"><div class="ndb">' + "".join(f'<button type="button" aria-pressed="{"true" if i==0 else "false"}" data-c="{c}" data-t="{t}" data-p="{p}" data-d="{d}">{n}</button>' for i, (k, n, c, t, p, d) in enumerate(NAYAMI)) + '</div>'
  '<div class="ndr" aria-live="polite"><small>おすすめ</small><b id="ndc">保湿フェイシャル</b><p class="ndm"><span id="ndt">60分</span><span id="ndp">6,600円</span></p><p id="ndd"></p></div></div>'
  '<p class="note">コース内容と料金は表示例です。お店の実際のメニューに合わせて書き直します。</p>')

C = dict(main="#6D7F73", main2="#7D8F83", paper="#FAF8F4", wood="#E9EFE9", acc="#B07A62", ink="#3A3F3B", gold="#D9B7A6", line="#e2e4dc", on="#FAF8F4", sub="#6a706b")
G = dict(
 place=place, title_genre="エステ・フェイシャル・脱毛", description="福山・元町の完全個室エステ「和花」。料金はすべて先にお伝えし、勧誘はしません。フェイシャル・ボディ・光脱毛。",
 fonts_href="https://fonts.googleapis.com/css2?family=Zen+Old+Mincho:wght@600&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap",
 font_head='"Zen Old Mincho",serif', font_body='"Zen Kaku Gothic New",sans-serif', name_weight=600, colors=C, radius="999px", rv_menu=True,
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs=defs, area_line="福山・元町　完全個室のプライベートエステ", name_small="プライベートエステ", name_big="和花",
 catch="料金はぜんぶ、先にお伝えします。<br>勧誘はしません。<br>ゆっくり休んでいってください。", hero=hero, btn2=("#reserve", "ネットで予約する"), fixed2=("#reserve", "予約"),
 nav=[("#nayami", "コース", "menu"), ("#menu", "料金", "bag"), ("#first", "はじめて", "first"), ("#access", "アクセス", "pin")],
 share_title="プライベートエステ 和花（福山）", schema="BeautySalon",
 sections=[
  scene("はじめての方へ、<br>三つのお約束。", "", [("料金は先に", "その日の<br>料金だけ", "#menu", ICONS["menu"]), ("勧誘しない", "回数券は<br>すすめません", "#first", ICONS["talk"]), ("完全個室", "ほかの方と<br>会いません", "#seats", ICONS["house"]), ("ひとりで", "オーナーが<br>担当します", "#k-people", ICONS["seat"])], style="tile"),
  shindan,
  price_table("料金", "すべて税込です。表示している料金のほかにはかかりません。", [
    ("フェイシャル", [("保湿フェイシャル", "60分", "6,600円"), ("毛穴ケアフェイシャル", "75分", "8,800円")]),
    ("ボディ", [("リンパボディ（背中・脚）", "60分", "7,700円"), ("全身コース", "90分", "11,000円")]),
    ("光脱毛（1回ごと）", [("両わき", "15分", "2,200円"), ("ひざ下", "30分", "5,500円")])]),
  flow("first", "はじめての日の流れ", "", None, "",
       [("カウンセリング", "気になることと、その日のコースを決めます。料金もここでお伝えします。"), ("お着替え", "個室で、ガウンにお着替えください。"), ("施術", "途中で寒い・痛いなどあれば、いつでもどうぞ。"), ("お茶とお帰り", "ハーブティーを飲んでお帰りください。次の予約をすすめることはありません。")]),
  work("静かな部屋で、<br>ゆっくりと。", '<svg viewBox="0 0 340 200" role="img" aria-label="タオルとクリームの瓶と植物のイメージイラスト"><rect width="340" height="200" rx="100" fill="#E9EFE9"/><g filter="url(#rough)"><use href="#towel2" x="40" y="90" width="160" height="80"/><use href="#jar" x="210" y="110" width="56" height="56"/><use href="#leaf2" x="260" y="40" width="80" height="120"/></g></svg>',
       [("聞く", "その日の体調と、気になることを伺います。"), ("ほぐす", "手のぬくもりで、ゆっくりていねいに。"), ("休む", "終わったあとも、少し横になっていてかまいません。")]),
  greeting("ごあいさつ", ["大きなサロンで働いていたころ、", "勧誘がにがてだという声をたくさん聞きました。", "ここでは、その日の施術だけ。", "ゆっくり休みに来てください。"], "オーナー", "和花", None, vertical=False),
  space("お部屋のご案内", '<svg viewBox="0 0 340 200" role="img" aria-label="サロンの見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#6D7F73" stroke-width="2"><rect x="8" y="8" width="324" height="170" rx="16"/><rect x="24" y="24" width="190" height="140" rx="12" fill="#E9EFE9"/><rect x="230" y="24" width="86" height="60" rx="10" fill="#FAF8F4"/><path d="M250 178v-12h50v12" stroke="#B07A62"/></g><use href="#ebed" x="40" y="60" width="160" height="64"/>'
        '<g font-family="Zen Kaku Gothic New,sans-serif" font-size="12" fill="#3A3F3B"><text x="120" y="150" text-anchor="middle">施術室（完全個室）</text><text x="273" y="58" text-anchor="middle">パウダー</text><text x="275" y="162" fill="#B07A62" text-anchor="middle">入口</text></g></svg>',
        [("施術室", "完全個室1室。ほかのお客様と会いません。"), ("パウダールーム", "お化粧直しにどうぞ。"), ("お子様", "ご相談ください。")]),
  review(place, ["勧誘がない", "完全個室", "料金が明確"]),
  reserve("ネット予約", "日にち・コース・時間を選ぶだけ。", mode="menu", menus=["保湿フェイシャル", "毛穴ケア", "リンパボディ", "光脱毛"], line_text="空いている日や、季節のコースをお知らせ。勧誘のメッセージは送りません。"),
  news([("12月01日", "年末は12月27日まで営業します。"), ("11月15日", "冬の保湿フェイシャルを始めました。"), ("11月01日", "土曜日の空きが少なくなっています。")], "定休日（日曜・月曜）"),
  faq([("勧誘はありますか？", "ありません。その日の施術だけです。"), ("回数券は買わないといけませんか？", "いいえ、すべて1回ごとのお支払いです。"), ("男性も利用できますか？", None),
       ("生理中でも受けられますか？", None), ("駐車場はありますか？", None), ("カードや電子マネーは使えますか？", None)]),
  access(place, "JR福山駅から歩いて7分", "%E7%A6%8F%E5%B1%B1%E9%A7%85", title="営業時間・アクセス"),
 ],
 css="""
.fv{background:#FAF8F4;color:#3A3F3B}
.fv .area,.fv .catch{color:#3A3F3B}
.fv h1 .nm{font-size:clamp(90px,28vw,180px);color:#EEF3EE;text-shadow:0 2px 22px rgba(0,0,0,.4);letter-spacing:.1em}
.fv h1 small{font-size:16px;letter-spacing:.3em}
.fv .status{background:#fff;border-color:#e2e4dc}.fv .btn.line{color:#3A3F3B;border-color:#3A3F3B}.fv .cap{color:#6a706b}
.pnav{background:#fff}
.btn,.chips button,#rv-go,.alinks a,.alinks button,.cnt button{border-radius:999px}
.rv-box,.line-box,.cal,.faq details,.flow li,.tile a,.sizes div{border-radius:20px}
.tile a{border:none;background:#E9EFE9}
.shindan{background:#fff}
.nd{display:grid;gap:14px;margin-top:20px}
.ndb{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.ndb button{min-height:56px;border:1px solid #6D7F73;background:#fff;border-radius:999px;font:inherit;font-weight:700;cursor:pointer}
.ndb button[aria-pressed="true"]{background:#6D7F73;color:#fff}
.ndr{background:#E9EFE9;border-radius:24px;padding:18px}
.ndr b{display:block;font-family:"Zen Old Mincho",serif;font-size:24px}
.ndm{display:flex;gap:8px;margin:6px 0}
.ndm span{background:#fff;border-radius:999px;padding:2px 12px;font-weight:700}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.menu{background:#E9EFE9}
.job{border-top-color:#B07A62;border-radius:14px}.job b{color:#6D7F73}
.aisatsu{background:#3A3F3B!important}
@media(min-width:760px){.nd{grid-template-columns:1fr 1fr;align-items:center}}
""",
 js="""(function(){const bs=[...document.querySelectorAll(".ndb button")];function sel(b){bs.forEach(x=>x.setAttribute("aria-pressed",x===b));document.getElementById("ndc").textContent=b.dataset.c;document.getElementById("ndt").textContent=b.dataset.t;document.getElementById("ndp").textContent=b.dataset.p;document.getElementById("ndd").textContent=b.dataset.d}
bs.forEach(b=>b.onclick=()=>sel(b));sel(bs[0]);})();""",
)


from sora_conf import apply_sora
apply_sora(globals(), "esthe")

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 campaign={"title": "冬の定額フェイシャル", "period": "12月1日〜12月28日", "lead": "乾燥が気になる季節に、保湿のコースをお得な定額でご用意しました。",
           "items": [("保湿フェイシャル60分", "5,500円", "うるおいを入れて、ふっくらとした肌に。通常より1,100円お得です。", PX(35884499, 600, 600), "フェイシャルエステのイメージ写真"),
                     ("毛穴ケアフェイシャル75分", "7,700円", "毛穴の汚れをやさしく取り、なめらかな肌に。", PX(1926811, 600, 600), "エステサロンのイメージ写真"),
                     ("両わき光脱毛（1回）", "1,980円", "はじめての方の1回目におすすめです。", PX(374148, 600, 600), "施術室のイメージ写真")],
           "btn": ("#reserve", "このコースで予約する")},
 anshin={"title": "ご来店の前に", "lead": "完全個室で、ほかのお客様と会うことはありません。",
         "tags": ["完全個室", "当日予約OK", "はじめての方に説明あり", "2回目以降の特典あり", "駐車場あり", "カード・電子マネー可"],
         "rows": [("お部屋", "完全個室・1部屋"), ("お支払い", "現金・クレジットカード・電子マネー・QR決済"), ("キャンセル", "前日までにお電話で"), ("予約の締め切り", "来店の1時間前まで")]},
 updates={"title": "最近の、<br>お店のこと。", "lead": "施術の様子やお知らせを、Instagramから並べています。",
          "items": [("12.01", "お知らせ", "年末は12月27日まで営業します", PX(1926811, 600, 600), "エステサロンの店内のイメージ写真"),
                    ("11.24", "施術", "冬の乾燥ケアに、保湿フェイシャルのご案内", PX(35884499, 600, 600), "フェイシャルエステのイメージ写真"),
                    ("11.12", "お店", "お部屋の照明を、やわらかい色に替えました", PX(7795827, 600, 600), "施術室のイメージ写真")]},
 people={"title": "担当するのは、<br>この人です。", "lead": "お肌の状態を見て、そのとき必要なケアだけをご提案します。",
         "items": [{"ini": "W", "role": "オーナー・エステティシャン", "name": "わか", "stats": [("12", "年", "エステ歴"), ("6", "千人", "施術したお客様"), ("15", "年", "美容皮膚の勉強歴")],
                    "quals": ["エステティック試験 合格"], "msg": "無理にすすめないことを、いちばん大切にしています。"}]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'soft', 'pat': 'ripple', 'alt': 'sparkle', 'dark': 'velvet', 'glow': '#fff4ef', 'op': '.10'}
