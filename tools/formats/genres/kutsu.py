"""アパレル／靴・バッグ・小物のお手本。架空店舗「くつと鞄 イシダ」"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "apparel-kutsu", "靴・バッグ・小物", "アパレル", 40
RESEARCH = ["靴修理店の料金表の見せ方（かかと・靴底・ファスナーの部位別）", "シューフィッターのいる靴店（足のサイズ計測を無料で）", "セレクト・古着の調査（apparel-select・apparel-furugi と共通）",
            "Square：実店舗の強み（手に取って質感とサイズを確かめられる）", "地方商店街の老舗靴店の口コミ傾向（相談しやすい・直して長く使える）"]

place = {
 "name": "くつと鞄 イシダ", "name_kana": "くつとかばん いしだ", "category": "靴店", "genre": "アパレル/靴・バッグ",
 "address": "長野県松本市中央0-0-0（テスト用の架空店舗）", "area": "松本・中町",
 "phone": "0263-00-0000", "phone_digits": "0263000000",
 "hours": [{"day": d, "text": "定休日" if d == "木" else "10:00〜18:30"} for d in "月火水木金土日"],
 "closed_days": "木曜日", "rating": 4.6, "review_count": 58,
 "review_points": ["足を測ってから合う靴を出してくれるという声", "修理の料金をその場で教えてくれるという声", "親子二代で通っているという声"],
 "price_level": "1,000〜40,000円", "website": None,
 "google_maps_url": "https://www.google.com/maps/search/?api=1&query=%E6%9D%BE%E6%9C%AC%E9%A7%85",
 "business_status": "OPERATIONAL", "sources": ["test_fixture"], "notes": "お手本用の架空店舗。店名・住所・電話・価格はすべて架空",
}

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".05" numOctaves="2" seed="21"/><feDisplacementMap in="SourceGraphic" scale="1.2"/></filter>'
 '<symbol id="shoe" viewBox="0 0 160 80"><path d="M10 20q0-14 14-14h20q6 22 30 26l50 10q30 6 30 22v6H10z" stroke="#2F2620" stroke-width="2.5"/><path d="M6 64h150v10H6z" fill="#2F2620"/><path d="M50 22l10 -6M60 26l10-6M70 30l10-6" stroke="#F5EEE2" stroke-width="2"/></symbol>'
 '<symbol id="bag" viewBox="0 0 120 110"><path d="M36 40V24q0-18 24-18t24 18v16" fill="none" stroke="#2F2620" stroke-width="5"/><rect x="8" y="38" width="104" height="66" rx="8" stroke="#2F2620" stroke-width="2.5"/><rect x="52" y="52" width="16" height="12" fill="#C9A15B" stroke="#2F2620"/></symbol>'
)

hero = ('<svg class="hero-ill" viewBox="0 0 360 260" role="img" aria-label="革靴と鞄が棚に並ぶイメージイラスト"><rect width="360" height="260" fill="#E9DFCF"/><g filter="url(#rough)">'
        '<path d="M20 120h320M20 220h320" stroke="#7A5233" stroke-width="10"/>'
        '<use href="#shoe" x="30" y="66" width="110" height="55" fill="#7A5233"/><use href="#shoe" x="150" y="66" width="110" height="55" fill="#2F2620"/><use href="#bag" x="250" y="40" width="88" height="80" fill="#B4532A"/>'
        '<use href="#bag" x="40" y="130" width="100" height="90" fill="#2F2620"/><use href="#shoe" x="160" y="164" width="150" height="56" fill="#B4532A"/></g></svg>')

RP = [("kakato", "靴のかかと", [("ゴムを交換（婦人）", "1,650円", "15分"), ("ゴムを交換（紳士）", "2,750円", "20分")]),
      ("soko", "靴の底", [("つま先の補強", "2,200円", "30分"), ("靴底を全部交換", "8,800円〜", "1週間ほど")]),
      ("fas", "バッグのファスナー", [("引き手の交換", "1,100円", "15分"), ("ファスナーを交換", "4,400円〜", "1週間ほど")]),
      ("te", "バッグの持ち手", [("持ち手の付け根の補強", "3,300円〜", "3日ほど"), ("持ち手を作り直す", "6,600円〜", "10日ほど")])]
repair = sec("repair", "repair", h2("直したいところを、<br>えらんでください。", "修理の料金と、かかる時間の目安が出ます。") +
  '<div class="rp"><div class="rpb">' + "".join(f'<button type="button" aria-pressed="{"true" if i==0 else "false"}" data-i="{i}">{n}</button>' for i, (k, n, _) in enumerate(RP)) + '</div>'
  '<ul class="rpl" id="rpl" aria-live="polite"></ul></div>'
  '<p class="note">料金は表示例です。靴やバッグの状態を見て、その場でお見積りします。</p>')

C = dict(main="#2F2620", main2="#3e332b", paper="#F5EEE2", wood="#E9DFCF", acc="#B4532A", ink="#2F2620", gold="#C9A15B", line="#ddd0bb", on="#F5EEE2", sub="#6a5e52")
G = dict(
 place=place, title_genre="靴・鞄・修理", description="松本・中町の靴と鞄の店「イシダ」。足を測ってから選ぶ靴。かかと・ファスナーなどの修理も承ります。",
 fonts_href="https://fonts.googleapis.com/css2?family=Zen+Old+Mincho:wght@700;900&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap",
 font_head='"Zen Old Mincho",serif', font_body='"Zen Kaku Gothic New",sans-serif', name_weight=900, colors=C, radius="4px", rv_menu=False,
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs=defs, area_line="松本・中町通り　創業昭和四十五年", name_small="くつと鞄", name_big="イシダ",
 catch="足を測ってから、<br>合う一足をさがします。<br>修理もどうぞ。", hero=hero, btn2=("#repair", "修理の料金をみる"), fixed2=("#repair", "修理"),
 nav=[("#repair", "修理", "bag"), ("#menu", "サービス", "menu"), ("#first", "靴選び", "first"), ("#access", "アクセス", "pin")],
 share_title="くつと鞄 イシダ（松本）", schema="ShoeStore",
 sections=[
  scene("お店の、<br>使い方。", "", [("足を測る", "サイズと<br>幅を無料で", "#first", ICONS["first"]), ("修理", "かかと<br>ファスナー", "#repair", ICONS["bag"]), ("取り寄せ", "サイズが<br>ない時も", "#menu", ICONS["cal"]), ("相談", "外反母趾や<br>幅広の方も", "#first", ICONS["talk"])], style="tile"),
  repair,
  price_table("サービスと料金", "すべて税込です。", [
    ("靴選び", [("足のサイズ計測", "10分", "無料"), ("中敷きの調整", "15分", "1,100円〜")]),
    ("お手入れ", [("革靴のクリーニング", "1週間ほど", "3,300円"), ("バッグのクリーニング", "2週間ほど", "5,500円〜")])],
    note="価格帯の目安：婦人靴 8,000〜25,000円、紳士靴 12,000〜40,000円、バッグ 6,000〜30,000円。"),
  flow("first", "靴選びの流れ", "", None, "",
       [("足を測る", "長さと幅、甲の高さを測ります。"), ("お話を聞く", "どこで、どれくらい歩くかを伺います。"), ("履いてみる", "店内を歩いて、当たるところがないかたしかめます。"), ("調整", "中敷きなどで、細かく合わせます。")]),
  work("直して、<br>長く使ってほしい。", '<svg viewBox="0 0 340 200" role="img" aria-label="作業台の上の靴と道具のイメージイラスト"><rect width="340" height="200" fill="#E9DFCF"/><g filter="url(#rough)"><rect x="20" y="150" width="300" height="20" fill="#7A5233" stroke="#2F2620" stroke-width="2"/>'
       '<use href="#shoe" x="40" y="96" width="140" height="56" fill="#2F2620"/><path d="M220 140l40-80M232 146l40-80" stroke="#2F2620" stroke-width="6" stroke-linecap="round"/><rect x="250" y="40" width="40" height="22" rx="4" fill="#C9A15B" stroke="#2F2620" stroke-width="2" transform="rotate(-25 270 51)"/></g></svg>',
       [("見る", "まず状態を見て、直せるかをお伝えします。"), ("見積り", "料金とかかる日数を、先にお伝えします。"), ("直す", "店の奥の作業場で直しています。")]),
  greeting("ごあいさつ", ["足に合わない靴は、つらいものです。", "測って、履いて、歩いてみて、", "納得のいく一足を一緒にさがしましょう。", "古くなった靴も、まずは見せてください。"], "二代目", "石田 誠", None, vertical=False),
  space("店内のご案内", '<svg viewBox="0 0 340 200" role="img" aria-label="店内の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#2F2620" stroke-width="2"><rect x="8" y="8" width="324" height="170"/><path d="M24 24h180M24 24v120" stroke-width="6"/><rect x="60" y="80" width="90" height="30" rx="15"/><rect x="236" y="24" width="80" height="80" fill="#E9DFCF"/><rect x="236" y="116" width="80" height="44"/><path d="M110 178v-12h60v12" stroke="#B4532A"/></g>'
        '<g font-family="Zen Kaku Gothic New,sans-serif" font-size="12" fill="#2F2620"><text x="114" y="44" text-anchor="middle">靴の棚</text><text x="105" y="100" text-anchor="middle">ベンチ</text><text x="276" y="68" text-anchor="middle">修理の作業場</text><text x="276" y="142" text-anchor="middle">レジ</text><text x="140" y="158" fill="#B4532A" text-anchor="middle">入口</text></g></svg>',
        [("ベンチ", "座って、ゆっくり履いてみられます。"), ("作業場", "修理は店の奥でしています。"), ("駐車場", "近くの提携駐車場（30分無料）。")]),
  review(place, ["足を測ってくれる", "修理の料金が分かる", "親子二代"]),
  reserve("修理・計測の予約", "待たずにご案内できるよう、日にちと時間をどうぞ。", mode="people", line_text="修理の仕上がりのお知らせや、新しく入った靴をお届けします。"),
  news([("12月01日", "冬のブーツが入りました。"), ("11月15日", "年末は修理が混みます。お早めにどうぞ。"), ("11月01日", "幅広の婦人靴を増やしました。")], "定休日（木曜）"),
  faq([("ほかのお店で買った靴も修理できますか？", "できます。まず見せてください。"), ("足を測るだけでもいいですか？", "もちろんです。無料です。"), ("修理は何日かかりますか？", "かかとのゴムなら、その日にお渡しできます。"),
       ("ブランドのバッグも直せますか？", None), ("取り寄せはどれくらいかかりますか？", None), ("カードや電子マネーは使えますか？", None)]),
  access(place, "JR松本駅から歩いて10分", "%E6%9D%BE%E6%9C%AC%E9%A7%85", title="営業時間・アクセス"),
 ],
 css="""
.fv{background:#F5EEE2;color:#2F2620}
.fv .area,.fv .catch{color:#2F2620}
.fv h1 .nm{font-size:clamp(84px,26vw,170px);color:#F4EADB;text-shadow:0 2px 22px rgba(0,0,0,.45);letter-spacing:.06em;white-space:nowrap}
.fv .status{background:#fff;border-color:#ddd0bb}.fv .btn.line{color:#2F2620;border-color:#2F2620}.fv .cap{color:#6a5e52}
.tile a{background:#fff;border:1px solid #ddd0bb}
.repair{background:#2F2620;color:#F5EEE2}.repair h2,.repair .lead{color:#F5EEE2}
.rpb{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:18px}
.rpb button{min-height:54px;border:1.5px solid #F5EEE2;background:transparent;color:#F5EEE2;font:inherit;font-weight:700;cursor:pointer}
.rpb button[aria-pressed="true"]{background:#B4532A;border-color:#B4532A}
.rpl{list-style:none;margin:14px 0 0;padding:6px 16px;background:#F5EEE2;color:#2F2620}
.rpl li{display:grid;grid-template-columns:1fr auto;gap:2px 10px;padding:12px 0;border-bottom:1px dashed #ddd0bb}
.rpl li:last-child{border:none}.rpl b{font-size:18px;color:#B4532A}.rpl small{grid-column:1/-1;color:#6a5e52}
.repair .note{color:#d6c9b4}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.menu{background:#E9DFCF}
.job{border-top-color:#B4532A}.job b{color:#B4532A}
""",
 js="""(function(){const R=%s;const bs=[...document.querySelectorAll(".rpb button")],ul=document.getElementById("rpl");
function s(b){bs.forEach(x=>x.setAttribute("aria-pressed",x===b));ul.innerHTML=R[+b.dataset.i].map(r=>`<li><span>${r[0]}</span><b>${r[1]}</b><small>目安 ${r[2]}</small></li>`).join("")}
bs.forEach(b=>b.onclick=()=>s(b));s(bs[0]);})();""" % str([[list(x) for x in rows] for _, _, rows in RP]).replace("'", '"'),
)

from sora_conf import apply_sora
apply_sora(globals(), "kutsu")

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 arrivals={"title": "新着の靴と鞄", "lead": "足に合う幅や、長く履ける素材を選んで入荷しています。",
           "items": [("ハルモニア", "幅広のレザーブーツ", "24,200円", PX(135620, 600, 750), "レザーブーツのイメージ写真"),
                     ("コルク＆ソール", "やわらかい婦人パンプス", "13,200円", PX(219023, 600, 750), "パンプスのイメージ写真"),
                     ("ふくろう舎", "牛革の2wayトートバッグ", "18,700円", PX(9327162, 600, 750), "革のバッグのイメージ写真"),
                     ("アルプス工房", "防水のスニーカー", "11,000円", PX(11817096, 600, 750), "スニーカーのイメージ写真")],
           "btn": "取り置きを相談する"},
 brands={"title": "取り扱いブランド", "lead": "足にやさしい靴と、丈夫な鞄を選んでいます。",
         "brands": ["ハルモニア", "コルク＆ソール", "ふくろう舎", "アルプス工房", "しなの靴工房", "ことり革鞄", "おかげさま製靴"],
         "concept": ["靴は、足に合ってこそ長く履けます。測って、履いて、歩いてみてから決めてください。",
                     "修理も、ほとんどの靴と鞄に対応しています。古くなった一足も、ぜひ相談してください。"],
         "origin": "イシダは、創業から続く店の名前です。ご家族の足に、長くつきあえる一足を届けたいという思いを込めました。"},
 updates={"title": "入荷のお知らせ", "lead": "新しく入った靴と鞄を、Instagramから並べています。",
          "items": [("12.01", "入荷", "冬のブーツが入りました。幅は3種類", PX(6069079, 600, 600), "ブーツのイメージ写真"),
                    ("11.25", "入荷", "革の鞄を、色違いで入荷しました", PX(9327162, 600, 600), "革のバッグのイメージ写真"),
                    ("11.15", "お知らせ", "年末は修理が混みます。お早めにどうぞ", PX(135620, 600, 600), "靴の修理のイメージ写真")]},
 anshin={"title": "ご来店の前に", "lead": "足のサイズを測ってから、ゆっくり選べます。",
         "tags": ["足を測れます", "試し履きOK", "修理受付", "取り置きOK", "駐車場あり", "カード可"],
         "rows": [("計測", "無料で足の長さと幅を測ります"), ("試し履き", "店内で歩いてから決められます"), ("修理", "ヒール・ファスナー・ソールなど。見積もりは無料です"), ("取り置き", "3日間、お電話で承ります"), ("お支払い", "現金・クレジットカード・交通系IC・QR決済")]},
 people={"title": "足のことは、<br>二代目にご相談ください。", "lead": "計測から、修理の相談まで、ひとりずつ丁寧にお伺いします。",
         "items": [{"ini": "イ", "role": "二代目・靴職人", "name": "いしだ", "stats": [("25", "年", "靴の仕事"), ("4", "千足", "計測した靴"), ("1", "万", "修理の受付数（累計）")],
                    "quals": ["足の計測・フィッティング研修修了"], "msg": "足に合わない靴は、つらいものです。測るところから一緒にやりましょう。"}]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'leather', 'pat': 'pinstripe', 'alt': 'none', 'dark': 'leather', 'glow': '#fff4e6', 'op': '.06'}
