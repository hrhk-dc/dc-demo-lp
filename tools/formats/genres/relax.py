"""整体・整骨院／リラクゼーションのお手本。架空店舗「もみほぐし ゆるり」"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "seitai-relax", "リラクゼーション", "整体・整骨院", 40
RESEARCH = ["ホットペッパービューティー リラク（時間別の料金表が主流）", "りらくる・ほぐしの達人などチェーンの料金構成（10分単位）", "エキテン もみほぐし店の口コミ傾向（強さの相談・予約なしで入れる）",
            "国民生活センター 手技による施術の危害情報（強いもみ返し）", "整体の調査（seitai-seitai と共通）"]

place = {
 "name": "もみほぐし ゆるり", "name_kana": "もみほぐし ゆるり", "category": "リラクゼーションサロン", "genre": "整体・整骨院/リラクゼーション",
 "address": "愛媛県松山市大街道0-0-0（テスト用の架空店舗）", "area": "松山・大街道",
 "phone": "089-000-0000", "phone_digits": "0890000000",
 "hours": [{"day": d, "text": "11:00〜23:00"} for d in "月火水木金土日"],
 "closed_days": "なし（年末年始をのぞく）", "rating": 4.5, "review_count": 203,
 "review_points": ["予約なしでもすぐ入れたという声", "強さをこまめに聞いてくれるという声", "夜遅くまで開いていて仕事帰りに寄れるという声"],
 "price_level": "2,000〜8,000円", "website": None,
 "google_maps_url": "https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E8%A1%97%E9%81%93",
 "business_status": "OPERATIONAL", "sources": ["test_fixture"], "notes": "お手本用の架空店舗。店名・住所・電話・価格はすべて架空",
}

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="5"/><feDisplacementMap in="SourceGraphic" scale="1.2"/></filter>'
 '<symbol id="recl" viewBox="0 0 200 120"><path d="M20 70q0-10 10-10h110l40-40q8-6 14 2l-40 56q-4 6-12 6H30q-10 0-10-14z" fill="#F6E7C8" stroke="#2F3E36" stroke-width="2.5"/><path d="M40 84v26M150 84v26" stroke="#2F3E36" stroke-width="5"/></symbol>'
 '<symbol id="tarai" viewBox="0 0 100 50"><path d="M6 10h88l-10 34H16z" fill="#C98C4F" stroke="#2F3E36" stroke-width="2"/><path d="M20 18q30 8 60 0" stroke="#fff" stroke-width="3" fill="none" opacity=".6"/></symbol>'
 '<symbol id="cup" viewBox="0 0 40 40"><path d="M6 12h24v14q0 10-12 10T6 26z" fill="#fff" stroke="#2F3E36" stroke-width="2"/><path d="M30 16h4q4 0 4 5t-4 5h-4" fill="none" stroke="#2F3E36" stroke-width="2"/><path d="M14 4q4 4 0 8M22 2q4 4 0 8" stroke="#b6a98e" stroke-width="1.5" fill="none"/></symbol>'
)

hero = ('<svg class="hero-ill" viewBox="0 0 360 250" role="img" aria-label="リクライニングチェアと足湯、温かいお茶のイメージイラスト"><rect width="360" height="250" rx="20" fill="#E5ECE4"/><g filter="url(#rough)">'
        '<circle cx="290" cy="56" r="26" fill="#F6E7C8"/><path d="M296 40a20 20 0 1 0 8 30a16 16 0 1 1-8-30z" fill="#2F3E36"/>'
        '<use href="#recl" x="40" y="70" width="240" height="144"/><use href="#tarai" x="236" y="168" width="96" height="48"/><use href="#cup" x="26" y="168" width="40" height="40"/><path d="M0 214h360" stroke="#2F3E36" stroke-width="2"/></g></svg>')

sim = sec("jikan", "time", h2("時間を決めると、<br>料金が出ます。", "全身もみほぐしは30分から、10分ごとに延ばせます。足つぼを足すこともできます。") +
  '<div class="tm"><div class="tmv"><b id="tmm">60</b><span>分</span><em id="tmp">5,280円</em></div>'
  '<input type="range" id="tmr" min="30" max="120" step="10" value="60" aria-label="時間（分）">'
  '<div class="tms"><span>30分</span><span>120分</span></div>'
  '<label class="tmo"><input type="checkbox" id="tmf"> 足つぼを20分たす（＋1,980円）</label>'
  '<p class="tmn" id="tmn" aria-live="polite"></p></div>'
  '<p class="note">料金は表示例です。お店の実際の料金表に合わせて書き直します。</p>')

C = dict(main="#2F3E36", main2="#3D5046", paper="#FBF7EE", wood="#E5ECE4", acc="#C98C4F", ink="#252F2A", gold="#F6E7C8", line="#e4e0d2", on="#FBF7EE", sub="#606a64")
G = dict(
 place=place, title_genre="もみほぐし・足つぼ", description="松山・大街道のもみほぐし「ゆるり」。毎日23時まで、予約なしでもどうぞ。10分ごとに選べる料金です。",
 fonts_href="https://fonts.googleapis.com/css2?family=Kiwi+Maru:wght@500&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap",
 font_head='"Kiwi Maru",serif', font_body='"Zen Kaku Gothic New",sans-serif', name_weight=500, colors=C, radius="16px", rv_menu=True,
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs=defs, area_line="大街道　毎日23時まで・予約なしでもどうぞ", name_small="もみほぐし", name_big="ゆるり",
 catch="仕事帰りに、<br>ちょっとだけ、ゆるむ。", hero=hero, btn2=("#time", "料金をみる"), fixed2=("#reserve", "予約"),
 nav=[("#time", "料金", "bag"), ("#menu", "メニュー", "menu"), ("#first", "はじめて", "first"), ("#access", "アクセス", "pin")],
 share_title="もみほぐし ゆるり（松山・大街道）", schema="HealthAndBeautyBusiness",
 sections=[
  scene("こんな使い方が、<br>できます。", "", [("仕事帰り", "23時まで<br>毎日営業", "#access", ICONS["cal"]), ("予約なし", "空いていれば<br>すぐご案内", "#reserve", ICONS["first"]), ("短い時間", "30分から<br>選べます", "#time", ICONS["menu"]), ("ふたりで", "並んで<br>受けられます", "#seats", ICONS["seat"])], style="tile"),
  sim,
  price_table("メニュー", "すべて税込です。服のまま受けられます。", [
    ("全身もみほぐし", [("全身（10分ごと）", "30〜120分", "10分 880円"), ("全身60分", "60分", "5,280円"), ("全身90分", "90分", "7,920円")]),
    ("部分", [("足つぼ（足湯つき）", "20分", "1,980円"), ("ヘッド・首肩", "20分", "1,980円")])]),
  flow("first", "はじめての方へ", "", None, "",
       [("受付", "予約なしでもどうぞ。空き状況をお伝えします。"), ("時間を決める", "コースと時間を選んでください。料金は先にお伝えします。"), ("施術", "強い・弱いは、遠慮なくお伝えください。"), ("お茶", "温かいお茶を飲んで、ゆっくりお帰りください。")]),
  work("強さは、<br>こまめに伺います。", '<svg viewBox="0 0 340 200" role="img" aria-label="足湯とお茶のイメージイラスト"><rect width="340" height="200" rx="16" fill="#E5ECE4"/><g filter="url(#rough)"><rect x="70" y="20" width="96" height="40" rx="8" fill="#2F3E36"/><rect x="82" y="52" width="26" height="80" rx="12" fill="#EBC9A6" stroke="#2F3E36" stroke-width="2"/><rect x="126" y="52" width="26" height="80" rx="12" fill="#EBC9A6" stroke="#2F3E36" stroke-width="2"/><use href="#tarai" x="40" y="100" width="150" height="75"/><use href="#cup" x="230" y="110" width="60" height="60"/><path d="M20 176h300" stroke="#2F3E36" stroke-width="2"/></g></svg>',
       [("服のまま", "着替えなしで受けられます。"), ("強さ", "途中でも何度でも変えられます。"), ("無理に", "回数券や次回の予約はおすすめしません。")]),
  greeting("ごあいさつ", ["がんばった一日の終わりに、", "ちょっと寄って、ゆるんでいってください。", "スタッフ一同、お待ちしています。"], "店長", "村上 ゆうき", None, vertical=False),
  space("店内のご案内", '<svg viewBox="0 0 340 200" role="img" aria-label="店内の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#2F3E36" stroke-width="2"><rect x="8" y="8" width="324" height="170" rx="12"/><path d="M110 8v170"/>' + "".join(f'<rect x="{130+i*64}" y="28" width="52" height="70" rx="8" fill="#F6E7C8"/>' for i in range(3)) + '<rect x="130" y="118" width="180" height="44" rx="8" fill="#E5ECE4"/><path d="M36 178v-12h50v12" stroke="#C98C4F"/></g>'
        '<g font-family="Zen Kaku Gothic New,sans-serif" font-size="12" fill="#252F2A"><text x="59" y="60" text-anchor="middle">受付</text><text x="220" y="111" text-anchor="middle" font-size="11">リクライニング席</text><text x="220" y="144" text-anchor="middle">ベッド（カーテン）</text><text x="61" y="154" fill="#C98C4F" text-anchor="middle">入口</text></g></svg>',
        [("リクライニング席", "3席。足つぼやヘッドの時に。"), ("ベッド", "カーテンで仕切った2台。"), ("ふたりで", "並んだ席でご案内できます。")]),
  review(place, ["予約なしで入れる", "強さを聞いてくれる", "夜遅くまで"]),
  reserve("ネット予約", "日にち・メニュー・時間を選ぶだけ。", mode="menu", menus=["全身60分", "全身90分", "足つぼ", "ヘッド・首肩"], line_text="空いている時間をお知らせ。週末の混み具合もわかります。"),
  news([("12月01日", "年末年始は12月31日〜1月2日がお休みです。"), ("11月20日", "冬の足湯を、少し熱めにしました。"), ("11月01日", "平日の20時以降が空いています。")], "臨時休業日"),
  faq([("予約なしでも大丈夫ですか？", "空いていればご案内します。電話で空きを聞いていただくと確かです。".replace("確かです", "スムーズです")), ("着替えは必要ですか？", "服のままで大丈夫です。"), ("医療行為ですか？", "いいえ、リラクゼーションです。病気やけがの治療はしていません。"),
       ("妊娠中でも受けられますか？", None), ("カードや電子マネーは使えますか？", None), ("駐車場はありますか？", None)]),
  access(place, "伊予鉄 大街道電停から歩いて2分", "%E5%A4%A7%E8%A1%97%E9%81%93", title="営業時間・アクセス"),
 ],
 css="""
.fv{background:#FBF7EE;color:#252F2A}
.fv .area,.fv .catch{color:#252F2A}
.fv h1 .nm{font-size:clamp(90px,28vw,180px);color:#2F3E36}
.fv .status{background:#fff;border-color:#e4e0d2}.fv .btn.line{color:#252F2A;border-color:#252F2A}.fv .cap{color:#606a64}
.tile a{background:#E5ECE4;border:none}
.jikan{background:#2F3E36;color:#FBF7EE}.jikan h2,.jikan .lead{color:#FBF7EE}
div.tm{background:#FBF7EE;color:#252F2A;border-radius:20px;padding:20px;margin-top:18px}
.tmv{display:flex;align-items:baseline;gap:6px;flex-wrap:wrap}
.tmv b{font-family:"Kiwi Maru",serif;font-size:64px;line-height:1;color:#2F3E36}
.tmv em{font-style:normal;margin-left:auto;font-size:28px;font-weight:700;color:#C98C4F}
#tmr{width:100%;margin:18px 0 4px;accent-color:#C98C4F;height:36px}
.tms{display:flex;justify-content:space-between;font-size:13px;color:#606a64}
.tmo{display:flex;gap:10px;align-items:center;min-height:52px;margin-top:12px;padding:8px 12px;border:1.5px solid #2F3E36;border-radius:14px;font-weight:700;cursor:pointer}
.tmo input{width:22px;height:22px;accent-color:#C98C4F}
.tmn{margin:12px 0 0;font-weight:700}
.jikan .note{color:#d9ddd5}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.menu{background:#E5ECE4}
.job{border-top-color:#C98C4F}.job b{color:#2F3E36}
""",
 js="""(function(){const r=document.getElementById("tmr"),f=document.getElementById("tmf");function u(){const m=+r.value,p=m/10*880+(f.checked?1980:0),t=m+(f.checked?20:0);
document.getElementById("tmm").textContent=m;document.getElementById("tmp").textContent=p.toLocaleString()+"円";
const e=new Date(Date.now()+9*36e5+t*6e4);document.getElementById("tmn").textContent=`合計${t}分。いま始めると ${e.getUTCHours()}:${String(e.getUTCMinutes()).padStart(2,"0")} ごろ終わります。`}
r.oninput=u;f.onchange=u;u();})();""",
)


from sora_conf import apply_sora
apply_sora(globals(), "relax")

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 aki={"title": "直近の空き状況", "lead": "○ 空きあり　△ 残りわずか　× 満席。夜の時間帯は混みやすいです。", "times": ["11:00", "13:00", "16:00", "19:00", "21:00", "22:00"]},
 first={"title": "はじめての方の、<br>お試し料金", "lead": "初めての方だけの、お得な料金をご用意しました。服のまま受けられます。",
        "rows": [("全身60分", "5,280円", "4,400円"), ("全身90分", "7,920円", "6,600円"), ("足つぼ（足湯つき）20分", "1,980円", "1,650円")],
        "badges": ["予約なしでOK", "服のまま", "23時まで営業", "駐車場あり"]},
 anshin={"title": "ご来店の前に", "lead": "仕事帰りにも、気軽に寄れるように。",
         "tags": ["予約なしでもOK", "服のまま受けられます", "23時まで営業", "駐車場あり", "カード・電子マネー可", "お子様連れはご遠慮ください"],
         "rows": [("営業時間", "毎日 11:00〜23:00（最終受付 22:00）"), ("お支払い", "現金・クレジットカード・電子マネー・QR決済"), ("キャンセル", "当日でも、お電話で承ります"), ("お飲み物", "お茶とお湯は、無料でご用意しています")],
         "notes": ["施術中に痛みが強い時は、遠慮なくお伝えください。", "お酒を飲んだ後のご利用は、お控えください。"]},
 people={"title": "担当するのは、<br>この人です。", "lead": "お客様の好みを聞いて、力加減と時間を決めます。",
         "items": [{"ini": "ム", "role": "店長", "name": "むらかみ", "stats": [("10", "年", "もみほぐしの経験"), ("5", "万人", "施術したお客様"), ("8", "割", "リピートのお客様")],
                    "quals": ["もみほぐし技術の研修修了"], "msg": "強さは、途中でも遠慮なく教えてください。"}]},
 updates={"title": "最近のこと。", "lead": "季節のお知らせや、お店の様子を載せています。",
          "items": [("12.01", "お知らせ", "年末年始は12月31日〜1月2日がお休みです", PX(35884499, 600, 600), "リラクゼーションのイメージ写真"),
                    ("11.20", "お店", "冬の足湯を、少し熱めにしました", PX(11774389, 600, 600), "足湯のイメージ写真"),
                    ("11.01", "お知らせ", "平日の20時以降が空いています", PX(19695966, 600, 600), "施術室のイメージ写真")]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'linen', 'pat': 'leaves', 'alt': 'ripple', 'dark': 'velvet', 'glow': '#fff7ec', 'op': '.10'}
