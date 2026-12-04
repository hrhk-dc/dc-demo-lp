"""実店舗デモ：demo-lp/2026-12-04/akimoto-seikotsu-m5d2（お手本 genres/seikotsu.py の全コピーから作成）
お手本の構造・全セクション・機能は削らない。書き換えるのは末尾の「店舗固有の差し替え」ブロックだけ。
トップ画像・メニュー写真など：お手本の img/ と同じ枚数・配置が自動でコピーされる（ジャンルに合う画像）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "seitai-seikotsu", "整骨院・接骨院", "整体・整骨院", 10
RESEARCH = ["交通事故治療整骨院（多賀はりきゅう整骨院）", "ピュア整骨院", "整骨院サイトの作例（お名前.com）", "柔整の健康保険のかかり方（古賀市）", "整骨院HP制作の解説（比較ビズ）",
            "LINE予約管理の事例（ReLime）", "既存お手本 seitai-relax（社内）"]

import json, pathlib
OUT = "demo-lp/2026-12-04/akimoto-seikotsu-m5d2"
TEMPLATE = "seikotsu"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

BODY = "M100 8c14 0 22 10 22 24s-8 26-22 26-22-12-22-26 8-24 22-24zM78 62h44l26 14 14 70-14 4-14-58v52l6 60-4 74h-20l-8-74-8 74h-20l-4-74 6-60v-52l-14 58-14-4 14-70z"
defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="2"/><feDisplacementMap in="SourceGraphic" scale="1.4"/></filter>'
 f'<symbol id="body" viewBox="0 0 200 340"><path d="{BODY}" fill="#E8EEF4" stroke="#1E3A5F" stroke-width="3" stroke-linejoin="round"/><path d="M100 64v150" stroke="#1E3A5F" stroke-opacity=".25" stroke-width="2" stroke-dasharray="4 6"/></symbol>'
 '<symbol id="bed" viewBox="0 0 300 140"><rect x="10" y="40" width="280" height="40" rx="10" fill="#1E3A5F"/><rect x="20" y="28" width="200" height="20" rx="8" fill="#F2F5F8" stroke="#1E3A5F" stroke-width="2"/>'
 '<rect x="226" y="24" width="56" height="24" rx="10" fill="#fff" stroke="#1E3A5F" stroke-width="2"/><ellipse cx="254" cy="36" rx="12" ry="5" fill="#E8EEF4"/><path d="M40 80v50M260 80v50" stroke="#9aa9b8" stroke-width="8"/></symbol>'
 '<symbol id="towels" viewBox="0 0 100 80">' + "".join(f'<rect x="10" y="{10+i*20}" width="80" height="18" rx="7" fill="{c}" stroke="#1E3A5F" stroke-width="2"/>' for i, c in enumerate(["#F7C6B5", "#fff", "#CFE0EE"])) + '</symbol>'
 '<symbol id="spine" viewBox="0 0 80 200"><path d="M40 10q-10 50 6 90t-6 90" fill="none" stroke="#9aa9b8" stroke-width="4"/>' + "".join(f'<rect x="{26+ (6 if 60<y<130 else 0)}" y="{y}" width="28" height="11" rx="5" fill="#fff" stroke="#1E3A5F" stroke-width="2"/>' for y in range(14, 190, 14)) + '<rect x="16" y="186" width="48" height="10" rx="3" fill="#1E3A5F"/></symbol>'
 '<symbol id="leaf" viewBox="0 0 60 100"><path d="M18 70h24l-4 28H22z" fill="#E07B39"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="8" ry="16" fill="#6FAE8C" transform="rotate({a} {x} {y})"/>' for x, y, a in [(30,40,0),(18,50,-35),(42,50,35),(24,30,-15),(36,28,15)]) + '</symbol>'
)

hero = ('<svg class="hero-ill" viewBox="0 0 360 260" role="img" aria-label="施術ベッドとたたんだタオル、背骨の模型のイメージイラスト"><g filter="url(#rough)"><rect x="20" y="20" width="320" height="200" rx="30" fill="#E8EEF4"/>'
        '<path d="M60 20v200M300 20v200" stroke="#fff" stroke-width="2" opacity=".7"/><circle cx="280" cy="70" r="26" fill="#fff" stroke="#1E3A5F" stroke-width="3"/><path d="M280 54v16l10 8" stroke="#1E3A5F" stroke-width="3" fill="none"/>'
        '<use href="#bed" x="20" y="110" width="250" height="117"/><use href="#towels" x="40" y="96" width="80" height="64"/><use href="#spine" x="276" y="96" width="64" height="160"/><use href="#leaf" x="0" y="140" width="56" height="94"/></g>'
        '<path d="M0 240h360" stroke="#1E3A5F" stroke-width="3"/></svg>')

PTS = [("首", 50, 17, "寝違え・首のこり", "急に首が回らなくなった時は、原因が分かれば保険の対象になることがあります。", "保険施術／鍼"),
       ("肩", 32, 21, "肩こり・四十肩", "慢性的な肩こりは自費のメニューでご案内します。", "鍼・ほぐし"),
       ("背中", 50, 30, "背中の張り", "デスクワークの姿勢からくる張りのご相談が多い部位です。", "姿勢の調整"),
       ("腰", 50, 43, "ぎっくり腰・腰痛", "重い物を持った時など、きっかけがはっきりした痛みは保険の対象になることがあります。", "保険施術／骨盤の調整"),
       ("骨盤", 50, 52, "産後の骨盤", "産後2か月ごろからご相談ください。お子様と一緒に来られます。", "産後骨盤ケア"),
       ("手首", 22, 47, "手首の捻挫・腱鞘炎", "ついた・ひねったなどのケガは保険の対象になることがあります。", "保険施術"),
       ("ひざ", 43, 64, "ひざの痛み", "スポーツや階段でのケガ、立ち上がる時の痛みなど。", "保険施術／テーピング"),
       ("足首", 43, 80, "足首の捻挫", "ひねった直後は冷やして、早めにご来院ください。", "保険施術")]
bmap = sec("bodymap", "parts", h2("痛むところを、<br>押してください。", "からだの絵の印を押すと、よくあるご相談と、保険が使えるかの目安が出ます。") +
  '<div class="bm"><div class="bmfig"><svg viewBox="0 0 200 340" aria-hidden="true"><use href="#body"/></svg>' +
  "".join(f'<button type="button" style="left:{x}%;top:{y}%" data-n="{n}" data-s="{s}" data-d="{d}" data-m="{m}" aria-label="{n}">{n}</button>' for n, x, y, s, d, m in PTS) +
  '</div><div class="bout" id="bout" aria-live="polite"><b>どこが痛みますか？</b><p>印を押すと、ここに説明が出ます。</p></div></div>'
  '<p class="note">保険が使えるかどうかは、ケガの原因や状態で決まります。最終的には来院時に確認します。慢性的な肩こりや疲れは健康保険の対象外です。</p>')

work_svg = ('<svg viewBox="0 0 340 200" role="img" aria-label="背骨の模型とからだの図で説明するイメージイラスト"><rect width="340" height="200" rx="20" fill="#E8EEF4"/><g filter="url(#rough)">'
            '<use href="#body" x="30" y="10" width="110" height="187"/><use href="#spine" x="160" y="20" width="64" height="160"/><rect x="236" y="40" width="80" height="110" rx="8" fill="#fff" stroke="#1E3A5F" stroke-width="2"/>'
            '<path d="M248 64h56M248 84h56M248 104h40" stroke="#9aa9b8" stroke-width="5"/><circle cx="85" cy="78" r="10" fill="#E07B39" opacity=".7"/></g></svg>')

plan_svg = ('<svg viewBox="0 0 340 220" role="img" aria-label="院内の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#1E3A5F" stroke-width="2"><rect x="8" y="8" width="324" height="190" rx="6"/>'
            + "".join(f'<rect x="{x}" y="30" width="34" height="70" rx="6" fill="#E8EEF4"/>' for x in (30, 76, 122, 168, 214)) +
            '<rect x="262" y="30" width="56" height="70" fill="#F7E3D6"/><path d="M262 30v70" stroke-dasharray="4 4"/><rect x="30" y="130" width="90" height="50" fill="#fff"/><rect x="140" y="130" width="70" height="50" fill="#FDF3EB"/><path d="M250 198v-14h50v14" stroke="#E07B39"/></g>'
            '<g font-family="M PLUS Rounded 1c,sans-serif" font-size="12" fill="#1E3A5F"><text x="140" y="118" text-anchor="middle">施術ベッド 5台</text><text x="290" y="70" text-anchor="middle">個室</text><text x="75" y="160" text-anchor="middle">待合</text><text x="175" y="160" text-anchor="middle">キッズ</text><text x="275" y="176" text-anchor="middle" fill="#E07B39">入口</text></g></svg>')

C = dict(main="#1E3A5F", main2="#26496F", paper="#F6F8FA", wood="#E8EEF4", acc="#E07B39", ink="#1B2A3A", gold="#F2B880", line="#d8e0e8", on="#F6F8FA", sub="#5a6878")
G = dict(
 place=place, title_genre="整骨院", description="高崎・さくら町の「さくら通り整骨院」。ぎっくり腰や捻挫などのケガから、肩こり・産後の骨盤まで。平日は夜8時まで受付。",
 fonts_href="https://fonts.googleapis.com/css2?family=M+PLUS+Rounded+1c:wght@500;700;800&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap",
 font_head='"M PLUS Rounded 1c",sans-serif', font_body='"Zen Kaku Gothic New",sans-serif', name_weight=800, colors=C, radius="12px", rv_menu=True,
 tex=dict(paper="none", wood="none", main=dots("#fff", .05, 18, 1.2), alt="none"),
 defs=defs, ticker=["平日は夜8時まで受付しています", "12月の休診日のお知らせ（表示例）"],
 area_line="高崎・さくら町　平日夜8時まで", name_html='<span class="nm">さくら通り<br>整骨院</span>',
 catch="ぎっくり腰や捻挫などのケガから、<br>肩こりや産後の骨盤まで。<br>まずは、どこが痛むか教えてください。", hero=hero, btn2=("#reserve", "ネットで予約する"), fixed2=("#reserve", "予約"),
 nav=[("#parts", "症状から", "first"), ("#menu", "料金", "menu"), ("#first", "初めての方", "talk"), ("#access", "受付時間", "pin")],
 share_title="さくら通り整骨院（高崎）", schema="MedicalBusiness",
 sections=[
  scene("どんなことで<br>お困りですか。", "症状やきっかけから選んでください。", [("急なケガ", "ぎっくり腰<br>捻挫・打撲", "#parts", ICONS["first"]), ("慢性のこり", "肩こり<br>腰の重さ", "#menu", ICONS["seat"]), ("産後", "骨盤の<br>ケア", "#menu", ICONS["house"]), ("交通事故", "自賠責の<br>ご相談", "#faq", ICONS["talk"])], style="tile"),
  bmap,
  price_table("料金のめやす", "保険の施術は、窓口負担の割合やケガの内容で金額が変わります。", [
    ("保険の施術（急なケガ）", [("初回（初検料・施術料など）", "40分", "お店に確認"), ("2回目以降", "20分", "お店に確認")]),
    ("自費のメニュー", [("骨盤・姿勢の調整", "30分", "4,400円"), ("鍼（はり）", "30分", "3,850円"), ("産後骨盤ケア", "40分", "5,500円"), ("ほぐし＋ストレッチ", "40分", "4,950円")])],
    note="自費メニューは税込です。保険の金額は、ご契約時に院の実際の目安を確認して記入します。"),
  flow("first", "初めての方へ", "はじめての日は、問診と説明に時間をかけます。40分ほど見てください。", None,
       '<div class="sizes"><div><b>服装</b>着替えあり</div><div><b>持ち物</b>保険証</div><div><b>時間</b>約40分</div></div>',
       [("ご予約", "ネットかお電話で。予約なしでも受け付けますが、お待たせすることがあります。"), ("問診票", "いつから・どうして痛むかを書いていただきます。"), ("検査と説明", "動かして痛む場所を確かめ、からだの図で説明します。"), ("施術", "保険の対象か、自費のメニューか、先にお伝えしてから始めます。"), ("おうちでの過ごし方", "冷やす・温める、ストレッチなどをお伝えします。")]),
  work("説明してから、<br>施術します。", work_svg, [("聞く", "いつから、どんな時に痛むのかを詳しく伺います。"), ("見せる", "からだの図と背骨の模型で、痛みの場所を説明します。"), ("伝える", "家でできるストレッチや、次に来る目安をお伝えします。")]),
  greeting("ごあいさつ", ["痛いところを、うまく言葉にできなくても大丈夫です。", "どこが、いつから、どんな時に痛むのか。", "一緒に確かめるところから始めます。", "仕事帰りにも寄れるよう、平日は夜8時まで受け付けています。"], "院長", "さくら通り整骨院", None, vertical=False),
  space("院内のご案内", plan_svg, [("施術ベッド", "5台。カーテンで仕切れます。"), ("個室", "1室。産後ケアや、人目が気になる方に。"), ("キッズスペース", "お子様と一緒に来られます。")]),
  review(place, ["説明がていねい", "夜も通いやすい", "子連れでも安心"]),
  reserve("ネット予約", "日にち・メニュー・時間を選ぶだけ。休診日は選べないようになっています。", mode="menu", menus=["初めて（保険）", "骨盤・姿勢の調整", "鍼", "産後骨盤ケア"], line_text="空いている時間や、休診日のお知らせをお届けします。"),
  news([("12月01日", "年末年始の休診日のご案内。"), ("11月15日", "土曜日の午後は予約が取りやすくなっています。"), ("11月01日", "産後骨盤ケアの個室ができました。")], "休診日（木曜・日曜）"),
  faq([("健康保険は使えますか？", "急なケガ（捻挫・打撲・挫傷など）で、原因がはっきりしている場合は使えます。慢性的な肩こりや疲れは対象外です。"),
       ("予約なしでも行けますか？", "受け付けますが、予約の方が先になるためお待たせすることがあります。"), ("どんな服装で行けばいいですか？", "着替えをご用意しています。"),
       ("交通事故のケガも見てもらえますか？", None), ("駐車場はありますか？", None), ("子ども連れでも大丈夫ですか？", "はい、キッズスペースがあります。"), ("カードや電子マネーは使えますか？", None)]),
  access(place, "所在地：埼玉県戸田市喜沢2丁目39-4（Googleマップで道順を確認できます）", "%E5%9F%BC%E7%8E%89%E7%9C%8C%E6%88%B8%E7%94%B0%E5%B8%82%E5%96%9C%E6%B2%A22%E4%B8%81%E7%9B%AE39-4%20%E7%A7%8B%E5%85%83%E6%95%B4%E9%AA%A8%E9%99%A2", title="受付時間・アクセス"),
 ],
 css="""
.fv h1 .nm{font-size:clamp(46px,13vw,96px);line-height:1.15;letter-spacing:.02em}
.fv h1 small{font-size:15px;letter-spacing:.2em;font-weight:500}
.fv .catch{font-size:17px;line-height:1.9}
.fv{background:linear-gradient(180deg,#1E3A5F,#26496F)}
.est{display:none}
h2{letter-spacing:.04em}
.tile a{border-radius:16px}
.bodymap{background:#fff}
.bm{display:grid;gap:18px;margin-top:22px}
.bmfig{position:relative;max-width:300px;margin:0 auto;width:100%}
.bmfig svg{width:100%;display:block}
.bmfig button{position:absolute;transform:translate(-50%,-50%);min-width:44px;min-height:32px;padding:0 8px;border-radius:999px;border:2px solid #fff;background:#E07B39;color:#fff;font:inherit;font-size:13px;font-weight:700;cursor:pointer;box-shadow:0 2px 6px rgba(0,0,0,.2)}
.bmfig button[aria-pressed="true"]{background:#1E3A5F}
.bout{background:#E8EEF4;border-radius:16px;padding:16px;min-height:9em}
.bout b{font-family:"M PLUS Rounded 1c",sans-serif;font-size:22px;color:#1E3A5F}
.bout .m{display:inline-block;background:#fff;border-radius:999px;padding:2px 12px;font-size:14px;font-weight:700;margin-top:6px;color:#E07B39}
.note{font-size:13px;color:var(--sub);margin-top:12px}
.menu{background:#E8EEF4}
.job{border-top-color:#E07B39;border-radius:12px}.job b{color:#1E3A5F}
.aisatsu{background:#1B2A3A!important}
@media(min-width:760px){.bm{grid-template-columns:1fr 1fr;align-items:center}}
""",
 js="""(function(){const f=document.querySelector(".bmfig"),o=document.getElementById("bout");f.addEventListener("click",e=>{const b=e.target.closest("button");if(!b)return;f.querySelectorAll("button").forEach(x=>x.setAttribute("aria-pressed","false"));b.setAttribute("aria-pressed","true");
o.innerHTML=`<b>${b.dataset.n}</b>　${b.dataset.s}<p>${b.dataset.d}</p><span class="m">合うメニュー：${b.dataset.m}</span>`})})();""",
)


from sora_conf import apply_sora
apply_sora(globals(), "seikotsu")

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 aki={"title": "直近の空き状況", "lead": "○ 空きあり　△ 残りわずか　× 満席。来院の目安にどうぞ。", "times": ["9:00", "10:00", "11:00", "16:00", "18:00", "19:00"]},
 first={"title": "初めての方の、<br>自費メニュー", "lead": "保険の施術のほかに、自費のメニューもご案内しています。初回はお得な料金です。",
        "rows": [("骨盤・姿勢の調整（30分）", "4,400円", "3,300円"), ("産後骨盤ケア（40分）", "5,500円", "4,400円"), ("ほぐし＋ストレッチ（40分）", "4,950円", "3,850円")],
        "badges": ["予約優先", "着替え無料貸出", "当日予約OK", "駐車場あり"]},
 anshin={"title": "ご来店の前に", "lead": "けがの後の受診も、ご相談いただけます。",
         "tags": ["予約優先", "当日予約OK", "着替え無料貸出", "駐車場あり", "保険証でお受けできます", "カード可"],
         "rows": [("受付時間", "平日 9:00〜12:00、15:00〜20:00（土曜は14:00まで）"), ("お支払い", "保険の施術は窓口負担。自費は現金・カード・QR決済"), ("キャンセル", "前日までにお電話でご連絡ください"), ("予約の締め切り", "来院の1時間前まで")],
         "notes": ["受付の前に、保険証とお薬手帳をお持ちください。", "ケガの原因が交通事故や仕事中のものは、受付でお伝えください。"]},
 people={"title": "担当するのは、<br>この人です。", "lead": "施術歴と、数字で見た経験をお伝えします。",
         "items": [{"ini": "ナ", "role": "院長・柔道整復師", "name": "なかむら", "stats": [("22", "年", "施術歴"), ("3", "万人", "施術した方"), ("12", "年", "ケガの施術（急性期）")],
                    "quals": ["柔道整復師（国家資格）"], "msg": "痛いところを、一緒に確かめるところから始めます。"}]},
 updates={"title": "コラムと、<br>お知らせ。", "lead": "季節の体のことや、お知らせを載せています。",
          "items": [("12.01", "コラム", "冬の朝、体がかたく感じる時のストレッチ", PX(6628700, 600, 600), "ストレッチのイメージ写真"),
                    ("11.20", "コラム", "デスクワークの後の、首と肩のほぐし方", PX(19695966, 600, 600), "ほぐしのイメージ写真"),
                    ("11.01", "お知らせ", "年末年始の休診日のご案内", PX(5240677, 600, 600), "院内のイメージ写真")]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'soft', 'pat': 'ripple', 'alt': 'dots', 'dark': 'velvet', 'glow': '#ffffff', 'op': '.09'}


# =====================================================================
# 店舗固有の差し替え（ここだけ書き換える。上のお手本の中身は削らない）
#   差し替えてよいもの：店名・地域・ジャンル語・マップ/座標・分かっている住所/電話/営業時間
#   差し替えないもの  ：品書き・価格・店主紹介・強み等のサンプル内容（build が「表示例」注記を付ける）
# =====================================================================
G.update(
    area_line="戸田市・喜沢　整骨院・接骨院",      # FVの小さな地域行
    name_small="",                          # 店名を2行にする時の上の行（不要なら "" ）
    name_html="",
    name_big="秋元整骨院",                      # 店名（一番目立たせる）
    title_genre="整骨院",
    description="戸田市・喜沢の整骨院「秋元整骨院」のご案内（営業用サンプル）。",
    share_title="秋元整骨院（整骨院）",
)
# お手本の架空店舗の言葉 → この店の言葉（HTML全体を置換。長い語を先に）。名前・地域は build が自動でも置換する
SUBS = []
