"""実店舗デモ：demo-lp/2026-12-04/kato-yohinten-r3w7（お手本 genres/select.py の全コピーから作成）
お手本の構造・全セクション・機能は削らない。書き換えるのは末尾の「店舗固有の差し替え」ブロックだけ。
トップ画像・メニュー写真など：お手本の img/ と同じ枚数・配置が自動でコピーされる（ジャンルに合う画像）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "apparel-select", "セレクト・婦人服", "アパレル", 10
RESEARCH = ["Square：セレクトショップの開業（誰に向けたお店かを明確に）", "GINZA：地方のセレクトショップ特集（店主の個性とSNS発信）", "J-Net21：セレクトショップの業種ガイド",
            "kigyolog：セレクトショップの集客（店主のこだわりに共感するリピーター）", "cultureclub：入りやすい店づくり（会話が生まれるカウンター）"]

import json, pathlib
OUT = "demo-lp/2026-12-04/kato-yohinten-r3w7"
TEMPLATE = "select"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="9"/><feDisplacementMap in="SourceGraphic" scale="1"/></filter>'
 '<symbol id="hanger" viewBox="0 0 80 40"><path d="M40 14q0-8 6-8t6 6-12 8L6 34h68L40 20" fill="none" stroke="#3D3A36" stroke-width="2.5" stroke-linejoin="round"/></symbol>'
 '<symbol id="rack" viewBox="0 0 300 200"><path d="M20 20h260M30 20v176M270 20v176M20 196h260" stroke="#3D3A36" stroke-width="3"/></symbol>'
 '<symbol id="tee" viewBox="0 0 80 90"><path d="M24 4l-20 14 10 14 8-6v60h36V26l8 6 10-14-20-14q-6 8-16 8t-16-8z" stroke="#3D3A36" stroke-width="2"/></symbol>'
 '<symbol id="dress" viewBox="0 0 80 120"><path d="M28 4h24l4 30 20 82H4l20-82z" stroke="#3D3A36" stroke-width="2"/></symbol>'
)

hero = ('<svg class="hero-ill" viewBox="0 0 360 260" role="img" aria-label="ハンガーラックに服が並ぶ店内のイメージイラスト"><rect width="360" height="260" fill="#EDE6DC"/><g filter="url(#rough)">'
        '<use href="#rack" x="30" y="20" width="300" height="200"/>'
        + "".join(f'<use href="#hanger" x="{x}" y="34" width="50" height="25"/><use href="#{k}" x="{x}" y="50" width="50" height="{h}" fill="{c}"/>' for x, k, h, c in [(50, "tee", 60, "#C7B49A"), (104, "dress", 90, "#7E8C7A"), (158, "tee", 60, "#F6F1EA"), (212, "dress", 90, "#B9786B"), (262, "tee", 60, "#3D3A36")]) +
        '<path d="M0 240h360" stroke="#3D3A36" stroke-width="2"/></g></svg>')

SC = [("普段", "毎日の買い物や、子どもの送り迎えに。", "#C7B49A", "#6E7C8C", "コットンのシャツ＋ワイドパンツ"),
      ("お出かけ", "友人とのランチや、旅行に。", "#B9786B", "#3D3A36", "とろみブラウス＋ロングスカート"),
      ("お仕事", "きちんと見えて、動きやすく。", "#F6F1EA", "#3D3A36", "ノーカラージャケット＋テーパードパンツ"),
      ("式・行事", "入学式や、ちょっとした集まりに。", "#7E8C7A", "#7E8C7A", "セットアップ（上下おそろい）")]
coord = sec("coord", "coord", h2("どんな日に、<br>着たいですか。", "場面をえらぶと、お店で多い組み合わせの例が出ます。") +
  '<div class="cd"><svg viewBox="0 0 160 240" aria-hidden="true"><circle cx="80" cy="30" r="18" fill="#EED9C4" stroke="#3D3A36" stroke-width="2"/><path d="M62 24q18-22 36 0" fill="#3D3A36"/>'
  '<path id="cdt" d="M50 54h60l14 70H36z" fill="#C7B49A" stroke="#3D3A36" stroke-width="2"/><path id="cdb" d="M44 120h72l10 104H96l-16-80-16 80H34z" fill="#6E7C8C" stroke="#3D3A36" stroke-width="2"/></svg>'
  '<div><div class="cdb">' + "".join(f'<button type="button" aria-pressed="{"true" if i==0 else "false"}" data-t="{t}" data-b="{b}" data-n="{n}" data-d="{d}">{s}</button>' for i, (s, d, t, b, n) in enumerate(SC)) + '</div>'
  '<p class="cdn" aria-live="polite"><b id="cdn"></b><span id="cdd"></span></p></div></div>'
  '<p class="note">組み合わせは例です。お店の実際の商品とスタイルに合わせて書き直します。</p>')

C = dict(main="#3D3A36", main2="#4c4843", paper="#F7F3EE", wood="#EDE6DC", acc="#B9786B", ink="#2E2B28", gold="#C7B49A", line="#e3dbcf", on="#F7F3EE", sub="#6b655e")
G = dict(
 place=place, title_genre="婦人服・セレクトショップ", description="浜松・鍛冶町の婦人服セレクトショップ「atelier Tsumugi」。30代から60代の、毎日着られる服。お直しも承ります。",
 fonts_href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;1,500&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap",
 font_head='"Zen Kaku Gothic New",sans-serif', font_body='"Zen Kaku Gothic New",sans-serif', font_name='"Cormorant Garamond",serif', name_weight=500, colors=C, radius="2px", rv_menu=False,
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs=defs, area_line="浜松・鍛冶町　30代から60代の婦人服", name_small="セレクトショップ", name_big="atelier<br><i>Tsumugi</i>",
 catch="毎日着たくなる服を、<br>一緒にさがします。<br>見るだけでも、どうぞ。", hero=hero, btn2=("#coord", "コーデの例をみる"), fixed2=("#reserve", "来店予約"),
 nav=[("#coord", "コーデ", "bag"), ("#menu", "サービス", "menu"), ("#first", "はじめて", "first"), ("#access", "アクセス", "pin")],
 share_title="atelier Tsumugi（浜松）", schema="ClothingStore",
 sections=[
  scene("お店の、<br>使い方。", "", [("見るだけ", "声かけは<br>ひかえめに", "#first", ICONS["first"]), ("相談する", "体型や年齢の<br>なやみも", "#coord", ICONS["talk"]), ("お直し", "すそ上げ<br>袖つめ", "#menu", ICONS["bag"]), ("取りおき", "LINEで<br>3日間", "#reserve", ICONS["cal"])], style="tile"),
  coord,
  price_table("サービスと料金", "すべて税込です。お店で買った服のお直しの料金です。", [
    ("お直し", [("パンツのすそ上げ", "3日ほど", "1,100円"), ("スカートのたけ詰め", "1週間ほど", "1,650円"), ("袖つめ", "1週間ほど", "2,200円")]),
    ("そのほか", [("取りおき（LINE）", "3日間", "無料"), ("ラッピング", "", "無料")])],
    note="価格帯の目安：トップス 5,000〜15,000円、ボトムス 8,000〜20,000円、アウター 15,000〜30,000円。"),
  flow("first", "はじめての方へ", "", None, "",
       [("見るだけでも", "入店した時に「ゆっくり見たい」と言っていただければ、声はかけません。"), ("試着", "何着でもどうぞ。鏡の前で、ほかの組み合わせもご提案します。"), ("お直し", "すそ上げなどは、その場で長さを測ります。"), ("お取りおき", "迷ったらLINEで3日間お取りおきできます。")]),
  work("年に4回、<br>自分の目で選んでいます。", '<svg viewBox="0 0 340 200" role="img" aria-label="たたんだ服と布の見本のイメージイラスト"><rect width="340" height="200" fill="#EDE6DC"/><g filter="url(#rough)">' + "".join(f'<rect x="{40+i*6}" y="{140-i*20}" width="140" height="18" rx="3" fill="{c}" stroke="#3D3A36" stroke-width="1.5"/>' for i, c in enumerate(["#3D3A36", "#7E8C7A", "#C7B49A", "#B9786B", "#F6F1EA"])) +
       '<use href="#hanger" x="220" y="30" width="80" height="40"/><use href="#dress" x="220" y="56" width="80" height="120" fill="#B9786B"/><path d="M20 168h300" stroke="#3D3A36" stroke-width="2"/></g></svg>',
       [("選ぶ", "展示会に出かけて、手ざわりを確かめて仕入れます。"), ("しぼる", "1つの形を、たくさんは置きません。"), ("長く", "洗濯しやすく、何年も着られる服を中心に。")]),
  greeting("ごあいさつ", ["服屋さんは、入りにくいと言われます。", "うちは見るだけでも、試着だけでもかまいません。", "あなたに似合う一着を、", "一緒にさがせたらうれしいです。"], "店主", "鈴木 紬", None, vertical=False),
  space("店内のご案内", '<svg viewBox="0 0 340 200" role="img" aria-label="店内の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#3D3A36" stroke-width="2"><rect x="8" y="8" width="324" height="170"/><path d="M24 30h180M24 70h180" stroke-width="5"/><rect x="230" y="24" width="86" height="70" fill="#EDE6DC"/><rect x="120" y="110" width="80" height="40" rx="20"/><path d="M40 178v-12h50v12" stroke="#B9786B"/></g>'
        '<g font-family="Zen Kaku Gothic New,sans-serif" font-size="12" fill="#2E2B28"><text x="114" y="52" text-anchor="middle">ハンガーラック</text><text x="273" y="64" text-anchor="middle">試着室</text><text x="160" y="135" text-anchor="middle">レジ</text><text x="65" y="158" fill="#B9786B" text-anchor="middle">入口</text></g></svg>',
        [("試着室", "広めの1室。ベビーカーのままでも入れます。"), ("ソファ", "お連れの方が座って待てます。"), ("駐車場", "提携の駐車場があります（1時間無料）。")]),
  review(place, ["声かけがちょうどいい", "年齢に合った服", "お直し"]),
  reserve("来店予約", "ゆっくり相談したい方は、日にちと時間をどうぞ。", mode="people", line_text="新しく入った服を、週に1回くらいお知らせ。取りおきもLINEでできます。"),
  news([("12月01日", "冬のコートが入りました。"), ("11月20日", "年末は12月31日まで営業します。"), ("11月01日", "秋冬のセール前、取りおきを受け付けています。")], "定休日（水曜）"),
  faq([("見るだけでも入っていいですか？", "もちろんです。声かけはひかえめにしています。"), ("サイズはいくつまでありますか？", None), ("ほかのお店で買った服のお直しはできますか？", None),
       ("返品・交換はできますか？", None), ("カードや電子マネーは使えますか？", None), ("通信販売はしていますか？", None)]),
  access(place, "所在地：埼玉県戸田市下前1丁目15（Googleマップで道順を確認できます）", "%E5%9F%BC%E7%8E%89%E7%9C%8C%E6%88%B8%E7%94%B0%E5%B8%82%E4%B8%8B%E5%89%8D1%E4%B8%81%E7%9B%AE15%20%E3%81%8B%E3%81%A8%E3%81%86%E6%B4%8B%E5%93%81%E5%BA%97", title="営業時間・アクセス"),
 ],
 css="""
.fv{background:#F7F3EE;color:#2E2B28}
.fv .area,.fv .catch{color:#2E2B28}
.fv h1 .nm{font-size:clamp(50px,15vw,128px);line-height:.92;color:#F6F1EA;text-shadow:0 2px 22px rgba(0,0,0,.4);font-weight:500;display:block;font-family:"Cormorant Garamond",serif}
.fv h1 .nm i{color:#B9786B;display:inline-block;padding-bottom:.12em}
.fv .status{background:#fff;border-color:#e3dbcf}.fv .btn.line{color:#2E2B28;border-color:#2E2B28}.fv .cap{color:#6b655e}
.tile a{background:#fff;border:1px solid #e3dbcf}
.coord{background:#fff}
.cd{display:grid;grid-template-columns:120px 1fr;gap:16px;align-items:center;margin-top:18px}
.cd path{transition:fill .4s}
.cdb{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.cdb button{min-height:52px;border:1px solid #3D3A36;background:#fff;font:inherit;font-weight:700;cursor:pointer}
.cdb button[aria-pressed="true"]{background:#3D3A36;color:#fff}
.cdn{margin:14px 0 0;line-height:1.8}.cdn b{display:block;font-size:17px}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.menu{background:#EDE6DC}
.job{border-top-color:#B9786B}.job b{color:#3D3A36}
@media(min-width:760px){.cd{grid-template-columns:200px 1fr}}
""",
 js="""(function(){const bs=[...document.querySelectorAll(".cdb button")];function s(b){bs.forEach(x=>x.setAttribute("aria-pressed",x===b));document.getElementById("cdt").setAttribute("fill",b.dataset.t);document.getElementById("cdb").setAttribute("fill",b.dataset.b);
document.getElementById("cdn").textContent=b.dataset.n;document.getElementById("cdd").textContent=b.dataset.d}bs.forEach(b=>b.onclick=()=>s(b));s(bs[0]);})();""",
)

from sora_conf import apply_sora
apply_sora(globals(), "select")

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 arrivals={"title": "今週の新着", "lead": "季節の服を、少しずつ入れ替えています。気になるものは取りおきできます。",
           "items": [("ノア・スタジオ", "ウール混のロングカーディガン", "12,100円", PX(6460791, 600, 750), "ニットのカーディガンのイメージ写真"),
                     ("ルミエール", "リネンのフレアスカート", "8,690円", PX(36192600, 600, 750), "スカートのイメージ写真"),
                     ("コットンハウス白", "ハイネックのインナー", "4,840円", PX(11817096, 600, 750), "重ね着のイメージ写真"),
                     ("ミントブルー", "ダブルのチェスターコート", "27,500円", PX(6068952, 600, 750), "コートのイメージ写真")],
           "btn": "取り置きを相談する"},
 brands={"title": "取り扱いブランド", "lead": "30代から60代の方に長く着ていただける、国内外の小さなブランドを選んでいます。",
         "brands": ["ノア・スタジオ", "ルミエール", "コットンハウス白", "ミントブルー", "アトリエ・ふたば", "モモイロ・スタンダード", "アトリエ・ミモザ"],
         "concept": ["流行の形より、体になじむ形を選びます。素材が良くて、手入れがしやすい服です。",
                     "試着をして、着姿を鏡で見てから決めてください。お直しも、このお店で相談できます。"],
         "origin": "紬は、やわらかく、長く着られる布の名前です。毎日の服を、長く大切に着てほしいという思いを込めました。"},
 updates={"title": "新しく入った服", "lead": "入荷の様子を、Instagramから並べています。",
          "items": [("12.01", "新入荷", "冬のコートが、3色入りました", PX(17097093, 600, 600), "コートのイメージ写真"),
                    ("11.24", "新入荷", "ウール混のニットを、サイズ違いで", PX(36192600, 600, 600), "ニットのイメージ写真"),
                    ("11.15", "お知らせ", "年末は12月31日まで営業します", PX(6460791, 600, 600), "店内のイメージ写真")]},
 anshin={"title": "ご来店の前に", "lead": "ゆっくり選べるように、こんなサービスがあります。",
         "tags": ["試着できます", "取り置きOK", "お直し承ります", "駐車場あり", "カード・電子マネー可"],
         "rows": [("試着", "何点でも、お気軽に"), ("取り置き", "3日間、お電話かLINEで承ります"), ("お直し", "裾上げ・ウエスト調整など。仕上がりは3日〜1週間ほど"), ("お支払い", "現金・クレジットカード・交通系IC・QR決済"), ("駐車場", "提携の駐車場（1時間無料）")]},
 people={"title": "店主が、<br>一緒に選びます。", "lead": "服の選び方から、お直しの相談まで、お話を伺いながら一緒に考えます。",
         "items": [{"ini": "ス", "role": "店主", "name": "すずき", "stats": [("20", "年", "服の仕事の経験"), ("3", "千人", "一緒に選んだお客様"), ("15", "年", "お直し相談の経験")],
                    "quals": ["洋服お直し経験者"], "msg": "服屋さんは入りにくいと言われるので、見るだけでも大歓迎です。"}]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'linen', 'pat': 'pinstripe', 'alt': 'none', 'dark': 'velvet', 'glow': '#ffffff', 'op': '.07'}


# =====================================================================
# 店舗固有の差し替え（ここだけ書き換える。上のお手本の中身は削らない）
#   差し替えてよいもの：店名・地域・ジャンル語・マップ/座標・分かっている住所/電話/営業時間
#   差し替えないもの  ：品書き・価格・店主紹介・強み等のサンプル内容（build が「表示例」注記を付ける）
# =====================================================================
G.update(
    area_line="戸田市　洋品店",      # FVの小さな地域行
    name_small="",                          # 店名を2行にする時の上の行（不要なら "" ）
    name_big="かとう洋品店",                      # 店名（一番目立たせる）
    title_genre="洋品店",
    description="戸田市の洋品店「かとう洋品店」のご案内（営業用サンプル）。",
    share_title="かとう洋品店（戸田市）",
)
# お手本の架空店舗の言葉 → この店の言葉（HTML全体を置換。長い語を先に）。名前・地域は build が自動でも置換する
SUBS = []
