"""アパレル／古着のお手本。架空店舗「USED CLOTHING ROOTS」"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "apparel-furugi", "古着", "アパレル", 20
RESEARCH = ["Time Out 東京：原宿・渋谷・代官山の古着屋紹介（年代とジャンルで店を説明）", "創業手帳：古着屋の開業（古物商許可・ジャンルの強み）", "ウリドキ：古着買取店の比較（宅配・店頭・出張、古物商許可番号の掲載）",
            "ragtag：買取フロアと販売フロアを分けた構成", "BCN：古着は1点ものなので在庫確認が大事"]

place = {
 "name": "USED CLOTHING ROOTS", "name_kana": "ゆーずどくろーじんぐ るーつ", "category": "古着屋", "genre": "アパレル/古着",
 "address": "宮城県仙台市青葉区一番町0-0-0（テスト用の架空店舗）", "area": "仙台・一番町",
 "phone": "022-000-0000", "phone_digits": "0220000000",
 "hours": [{"day": d, "text": "12:00〜20:00"} for d in "月火水木金土日"],
 "closed_days": "不定休", "rating": 4.4, "review_count": 87,
 "review_points": ["アメリカの古着が手ごろな値段でそろうという声", "年代やブランドのことを気さくに教えてくれるという声", "買取の説明が分かりやすいという声"],
 "price_level": "1,000〜20,000円", "website": None,
 "google_maps_url": "https://www.google.com/maps/search/?api=1&query=%E4%B8%80%E7%95%AA%E7%94%BA",
 "business_status": "OPERATIONAL", "sources": ["test_fixture"], "notes": "お手本用の架空店舗。店名・住所・電話・価格はすべて架空",
}

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".05" numOctaves="2" seed="13"/><feDisplacementMap in="SourceGraphic" scale="1.4"/></filter>'
 '<symbol id="tag" viewBox="0 0 60 90"><path d="M10 14l20-10 20 10v70H10z" fill="#F4E9D2" stroke="#2A2622" stroke-width="2"/><circle cx="30" cy="16" r="4" fill="#fff" stroke="#2A2622"/><path d="M18 40h24M18 52h24M18 64h14" stroke="#2A2622" stroke-width="2"/></symbol>'
 '<symbol id="jean" viewBox="0 0 80 120"><path d="M8 4h64l4 112H48L40 40l-8 76H4z" fill="#3E5A7E" stroke="#2A2622" stroke-width="2"/><path d="M8 16h64M16 16q4 14 18 14M64 16q-4 14-18 14" stroke="#C99A3E" stroke-width="1.5" fill="none"/></symbol>'
 '<symbol id="flannel" viewBox="0 0 90 100"><path d="M26 4l-22 16 10 18 8-6v64h46V32l8 6 10-18-22-16q-6 10-18 10T26 4z" fill="#A8432E" stroke="#2A2622" stroke-width="2"/><path d="M22 50h46M22 70h46M36 26v72M54 26v72" stroke="#2A2622" stroke-width="1.5" opacity=".5"/></symbol>'
)

hero = ('<svg class="hero-ill" viewBox="0 0 360 260" role="img" aria-label="ジーンズとネルシャツ、値札のイメージイラスト"><rect width="360" height="260" fill="#C99A3E"/><g filter="url(#rough)">'
        '<path d="M0 30h360" stroke="#2A2622" stroke-width="5"/><path d="M60 30v10M150 30v10M250 30v10" stroke="#2A2622" stroke-width="3"/>'
        '<use href="#jean" x="20" y="40" width="110" height="170"/><use href="#flannel" x="120" y="40" width="130" height="150"/><use href="#jean" x="244" y="40" width="96" height="150" fill="#2A2622"/>'
        '<use href="#tag" x="196" y="140" width="48" height="72"/><text x="220" y="200" font-family="Bebas Neue,sans-serif" font-size="14" text-anchor="middle" fill="#A8432E">$</text><path d="M0 230h360" stroke="#2A2622" stroke-width="3"/></g></svg>')

ERA = [("60s", "1960年代", "ワークウェアやミリタリー。生地が厚く、作りがしっかりしています。", "#5E6B45"),
       ("70s", "1970年代", "フレアパンツや花柄。色づかいがはなやかな時代です。", "#C9643E"),
       ("80s", "1980年代", "スウェットやネルシャツ。アメリカ製の定番がそろいます。", "#A8432E"),
       ("90s", "1990年代", "大きめのTシャツやデニム。いちばん入りやすい年代です。", "#3E5A7E")]
era = sec("era", "era", h2("年代で、<br>さがしてみる。", "年代を選ぶと、その時代の服の特ちょうが出ます。") +
  '<div class="er"><div class="erb" role="tablist">' + "".join(f'<button type="button" role="tab" aria-selected="{"true" if i==0 else "false"}" data-n="{n}" data-d="{d}" data-c="{c}">{k}</button>' for i, (k, n, d, c) in enumerate(ERA)) + '</div>'
  '<div class="erc" aria-live="polite"><svg viewBox="0 0 90 100" aria-hidden="true"><use id="erf" href="#flannel" width="90" height="100" fill="#5E6B45"/></svg><div><b id="ern"></b><p id="erd"></p></div></div></div>'
  '<p class="note">年代の説明は一般的な例です。お店の品ぞろえに合わせて書き直します。</p>')

C = dict(main="#2A2622", main2="#3a3530", paper="#F4E9D2", wood="#E8D7B5", acc="#A8432E", ink="#2A2622", gold="#C99A3E", line="#d9c7a2", on="#F4E9D2", sub="#665b4d")
G = dict(
 place=place, title_genre="古着・ヴィンテージ・買取", description="仙台・一番町の古着屋「ROOTS」。60年代から90年代のアメリカ古着。店頭で買取もしています。",
 fonts_href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Zen+Kaku+Gothic+New:wght@400;500;700;900&display=swap",
 font_head='"Zen Kaku Gothic New",sans-serif', font_body='"Zen Kaku Gothic New",sans-serif', font_name='"Bebas Neue",sans-serif', name_weight=400, colors=C, radius="0px", rv_menu=False,
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs=defs, area_line="仙台・一番町　アメリカ古着と買取", name_small="USED CLOTHING", name_big="ROOTS",
 catch="一点ものを、<br>さがしに来てください。<br>買取もしています。", hero=hero, btn2=("#era", "年代でさがす"), fixed2=("#menu", "買取"),
 nav=[("#era", "年代", "bag"), ("#menu", "買取", "menu"), ("#first", "はじめて", "first"), ("#access", "アクセス", "pin")],
 share_title="USED CLOTHING ROOTS（仙台）", schema="ClothingStore",
 sections=[
  scene("お店の、<br>使い方。", "", [("さがす", "60〜90年代の<br>アメリカ古着", "#era", ICONS["bag"]), ("売る", "店頭で<br>その場で査定", "#menu", ICONS["menu"]), ("聞く", "年代や<br>ブランドのこと", "#first", ICONS["talk"]), ("入荷", "毎週金曜に<br>新しく並べます", "#news", ICONS["cal"])], style="tile"),
  era,
  price_table("値段の目安と、買取", "すべて税込です。一点ものなので、値段は1着ずつちがいます。", [
    ("販売の目安", [("Tシャツ・スウェット", "", "1,000〜6,000円"), ("ネルシャツ・シャツ", "", "2,000〜8,000円"), ("デニム・ワークパンツ", "", "3,000〜20,000円")]),
    ("買取", [("店頭買取", "15分ほど", "その場で査定"), ("まとめて買取", "10点から", "要相談")])],
    note="買取には、運転免許証などの身分証が必要です（古物営業法）。古物商許可番号は、ご契約後に記入します。"),
  flow("first", "買取の流れ", "", None, "",
       [("持ってくる", "洗濯してあると、査定がスムーズです。"), ("査定", "1点ずつ見て、値段の理由もお伝えします。"), ("確認", "金額に納得できなければ、そのままお持ち帰りください。"), ("お支払い", "身分証を確認して、その場で現金でお支払いします。")]),
  work("1着ずつ、<br>直してから並べます。", '<svg viewBox="0 0 340 200" role="img" aria-label="ミシンと値札のイメージイラスト"><rect width="340" height="200" fill="#E8D7B5"/><g filter="url(#rough)"><path d="M50 150V70q0-20 20-20h130q20 0 20 20v20h-40v-10H90v70z" fill="#2A2622"/><rect x="30" y="150" width="220" height="16" fill="#A8432E" stroke="#2A2622" stroke-width="2"/><path d="M190 90v50" stroke="#2A2622" stroke-width="3"/>'
       '<use href="#tag" x="260" y="60" width="50" height="76"/><path d="M20 168h300" stroke="#2A2622" stroke-width="2"/></g></svg>',
       [("洗う", "仕入れた服は、すべて洗ってから並べます。"), ("直す", "ボタンやほつれは、できるだけ直します。"), ("書く", "値札に、年代やサイズの目安を書いています。")]),
  greeting("ごあいさつ", ["古着は、だれかが着ていた服です。", "その分だけ、味があります。", "年代のことも、サイズのことも、", "なんでも聞いてください。"], "店主", "佐藤 ジョー", None, vertical=False),
  space("店内のご案内", '<svg viewBox="0 0 340 200" role="img" aria-label="店内の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#2A2622" stroke-width="2"><rect x="8" y="8" width="324" height="170"/><path d="M24 30h200M24 70h200M24 110h200" stroke-width="5"/><rect x="246" y="24" width="70" height="60" fill="#E8D7B5"/><rect x="246" y="110" width="70" height="50" fill="#F4E9D2"/><path d="M40 178v-12h50v12" stroke="#A8432E"/></g>'
        '<g font-family="Zen Kaku Gothic New,sans-serif" font-size="12" fill="#2A2622"><text x="124" y="54" text-anchor="middle">ハンガーラック（年代別）</text><text x="281" y="58" text-anchor="middle">試着室</text><text x="281" y="140" text-anchor="middle">買取</text><text x="65" y="162" fill="#A8432E" text-anchor="middle">入口</text></g></svg>',
        [("ラック", "年代ごとに分けて並べています。"), ("試着室", "1室。気になったら何着でもどうぞ。"), ("買取カウンター", "レジと分けて、ゆっくり査定します。")]),
  review(place, ["手ごろな値段", "気さくに教えてくれる", "買取が分かりやすい"]),
  reserve("買取の予約", "量が多い時は、日にちと時間を先に教えてください。", mode="people", line_text="毎週金曜の入荷を、写真つきでお知らせ。気になる服の取りおきもできます。"),
  news([("11月21日", "冬のアウターがたくさん入りました。"), ("11月14日", "70年代のシャツが入荷しました。"), ("11月01日", "買取を強化しています。")], "不定休"),
  faq([("試着はできますか？", "できます。気になったら何着でもどうぞ。"), ("買取に必要なものはありますか？", "身分証（運転免許証など）が必要です。"), ("宅配の買取はしていますか？", None),
       ("取りおきはできますか？", None), ("カードや電子マネーは使えますか？", None), ("通信販売はしていますか？", None)]),
  access(place, "地下鉄 青葉通一番町駅から歩いて3分", "%E4%B8%80%E7%95%AA%E7%94%BA", title="営業時間・アクセス"),
 ],
 css="""
.fv{background:#F4E9D2;color:#2A2622}
.fv .area,.fv .catch{color:#2A2622}
.fv h1 small{font-family:"Bebas Neue",sans-serif;font-size:24px;letter-spacing:.2em}
.fv h1 .nm{font-family:"Bebas Neue",sans-serif;font-size:clamp(110px,36vw,240px);line-height:.85;color:#A8432E;letter-spacing:.02em;display:block}
.fv .status{background:#fff;border-color:#d9c7a2}.fv .btn.line{color:#2A2622;border-color:#2A2622}.fv .cap{color:#665b4d}
.tile a{background:#fff;border:2px solid #2A2622}
.era{background:#2A2622;color:#F4E9D2}.era h2,.era .lead{color:#F4E9D2}
.erb{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;margin-top:18px}
.erb button{min-height:56px;border:2px solid #F4E9D2;background:transparent;color:#F4E9D2;font:400 26px "Bebas Neue",sans-serif;letter-spacing:.06em;cursor:pointer}
.erb button[aria-selected="true"]{background:#C99A3E;border-color:#C99A3E;color:#2A2622}
.erc{display:grid;grid-template-columns:90px 1fr;gap:14px;align-items:center;margin-top:14px;background:#F4E9D2;color:#2A2622;padding:16px}
.erc b{font-size:18px}.erc p{margin:4px 0 0;line-height:1.8}
.era .note{color:#d9c7a2}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.menu{background:#E8D7B5}
.job{border-top-color:#A8432E}.job b{color:#A8432E}
""",
 js="""(function(){const bs=[...document.querySelectorAll(".erb button")];function s(b){bs.forEach(x=>x.setAttribute("aria-selected",x===b));document.getElementById("erf").setAttribute("fill",b.dataset.c);
document.getElementById("ern").textContent=b.dataset.n;document.getElementById("erd").textContent=b.dataset.d}bs.forEach(b=>b.onclick=()=>s(b));s(bs[0]);})();""",
)

from sora_conf import apply_sora
apply_sora(globals(), "furugi")

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 arrivals={"title": "今週の入荷", "lead": "年代ごとに、1点ずつ状態を確かめて並べています。",
           "items": [("1970s", "ボタンダウンのワークシャツ", "8,800円", PX(6068952, 600, 750), "ワークシャツのイメージ写真"),
                     ("1960s", "ウールのカレッジカーディガン", "12,800円", PX(36192600, 600, 750), "ニットのカーディガンのイメージ写真"),
                     ("1980s", "ナイロンのマウンテンパーカ", "15,400円", PX(6460791, 600, 750), "アウターのイメージ写真"),
                     ("1990s", "スウェットのクルーネック", "6,600円", PX(11817096, 600, 750), "スウェットのイメージ写真")],
           "btn": "取り置きを相談する"},
 brands={"title": "扱っている年代と、<br>ブランド", "lead": "60年代から90年代の、アメリカのワークウェアとカジュアルを中心に扱っています。",
         "brands": ["ハーバー・ワークス", "ノースリッジ", "ブルーフォージ", "カントリーミル", "ワイルドリバー", "ミシガン・アパレル", "ストーンベイ"],
         "concept": ["長く着られてきた服には、洗いざらしの色や、ほつれの跡があります。それも古着の味です。",
                     "年代や生地の話をしながら、お好みに合う一枚を探せるようにしています。"],
         "origin": "根っこ（ROOTS）は、服が生まれた場所に立ち返るという意味です。古い服の、もとの姿を大切にしたいという思いを込めました。"},
 updates={"title": "入荷のお知らせ", "lead": "毎週金曜の入荷を、Instagramから並べています。",
          "items": [("12.01", "入荷", "70年代のデニムジャケットが入りました", PX(6069079, 600, 600), "デニムジャケットのイメージ写真"),
                    ("11.28", "入荷", "60年代のカレッジ系ニットを、数点入荷", PX(36192600, 600, 600), "ニットのイメージ写真"),
                    ("11.21", "お知らせ", "買取を、店頭でその場で査定しています", PX(17097093, 600, 600), "店内のイメージ写真")]},
 anshin={"title": "ご来店の前に", "lead": "一点物が多いので、気になるものは早めにご相談ください。",
         "tags": ["試着できます", "取り置きOK", "買取その場で査定", "駐車場あり", "カード・電子マネー可"],
         "rows": [("試着", "試着室が1室あります"), ("取り置き", "2日間、お電話で承ります"), ("買取", "持ち込みは、事前にお電話いただくとスムーズです"), ("お支払い", "現金・クレジットカード・交通系IC・QR決済")]},
 people={"title": "年代のことは、<br>店主に聞いてください。", "lead": "服の年代、生地、傷み具合まで、一点ずつお伝えします。",
         "items": [{"ini": "サ", "role": "店主", "name": "さとう", "stats": [("18", "年", "古着の仕入れ歴"), ("5", "千点", "扱った古着"), ("30", "年代", "見分けてきた服")],
                    "quals": ["古着の査定経験"], "msg": "古着は、だれかが着ていた服です。その味を伝えたいと思っています。"}]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'kraft', 'pat': 'twill', 'alt': 'none', 'dark': 'leather', 'darkpat': 'twill', 'glow': '#fff1dc', 'op': '.08'}
