"""実店舗デモ：demo-lp/2026-12-04/houmon-kaigo-rian-m4x9（お手本 genres/hanyou.py の全コピーから作成）
お手本の構造・全セクション・機能は削らない。書き換えるのは末尾の「店舗固有の差し替え」ブロックだけ。
トップ画像・メニュー写真など：お手本の img/ と同じ枚数・配置が自動でコピーされる（ジャンルに合う画像）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "other-hanyou", "汎用（例：クリーニング）", "その他", 10
RESEARCH = ["全国クリーニング生活衛生同業組合連合会：クリーニングの上手な利用（仕上がり日・事故賠償基準）", "消費者庁：クリーニングのトラブル（受け取り時の確認）", "ホットペッパー・エキテンなど、業種をまたいだ口コミの傾向（料金が分かる・待たない）",
            "これまでの全ジャンルの共通点（料金を先に見せる・はじめての流れ・よくある質問）", "Googleビジネスプロフィール：営業時間・定休日の正確さ"]

import json, pathlib
OUT = "demo-lp/2026-12-04/houmon-kaigo-rian-m4x9"
TEMPLATE = "hanyou"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="47"/><feDisplacementMap in="SourceGraphic" scale="1"/></filter>'
 '<symbol id="shirt" viewBox="0 0 90 100"><path d="M28 6l-24 16 10 18 10-6v62h42V34l10 6 10-18-24-16q-6 8-17 8T28 6z" stroke="#24524A" stroke-width="2"/><path d="M38 8l7 14 7-14" fill="none" stroke="#24524A" stroke-width="2"/>'
 '<path d="M45 22v70" stroke="#24524A" stroke-dasharray="2 8"/></symbol>'
 '<symbol id="bubble" viewBox="0 0 40 40"><circle cx="20" cy="20" r="16" fill="#fff" stroke="#24524A" stroke-width="2"/><path d="M10 16q2-6 8-8" stroke="#9fd0c3" stroke-width="3" fill="none"/></symbol>'
 '<symbol id="hanger2" viewBox="0 0 80 40"><path d="M40 14q0-8 6-8t6 6-12 8L6 34h68L40 20" fill="none" stroke="#24524A" stroke-width="2.5" stroke-linejoin="round"/></symbol>'
)

hero = ('<svg class="hero-ill" viewBox="0 0 360 260" role="img" aria-label="ハンガーにかかったシャツと泡のイメージイラスト"><rect width="360" height="260" rx="24" fill="#DDF0EA"/><g filter="url(#rough)">'
        '<path d="M20 40h320" stroke="#24524A" stroke-width="5"/>' + "".join(f'<use href="#hanger2" x="{x}" y="40" width="70" height="35"/><use href="#shirt" x="{x-5}" y="60" width="80" height="90" fill="{c}"/>' for x, c in [(30, "#fff"), (140, "#BFE3F2"), (250, "#F7E3B5")]) +
        '<use href="#bubble" x="60" y="170" width="50" height="50"/><use href="#bubble" x="120" y="196" width="30" height="30"/><use href="#bubble" x="230" y="176" width="40" height="40"/><path d="M0 236h360" stroke="#24524A" stroke-width="3"/></g></svg>')

YK = [("shirt", "ワイシャツ", 220, 1), ("pants", "ズボン・スカート", 550, 2), ("suit", "スーツ上下", 1430, 3), ("coat", "コート", 1650, 4), ("down", "ダウンジャケット", 2750, 7), ("futon", "布団（1枚）", 4400, 10)]
yoken = sec("hayami", "hayami", h2("出したいものを選ぶと、<br>料金と仕上がり日が出ます。", "数は＋と－で変えられます。") +
  '<div class="hy"><ul class="hyl">' + "".join(f'<li data-p="{p}" data-d="{d}"><span class="hyn">{n}<small>{p:,}円・{d}日</small></span><span class="hyc"><button type="button" aria-label="{n}をへらす">−</button><output>0</output><button type="button" aria-label="{n}をふやす">＋</button></span></li>' for k, n, p, d in YK) + '</ul>'
  '<div class="hyr" aria-live="polite"><p>料金の目安<b id="hyp">0円</b></p><p>仕上がり<b id="hyd">—</b></p></div></div>'
  '<p class="note">料金と日数は表示例です（税込）。シミぬきや特別な素材は、お店で見てからお伝えします。定休日をよけて仕上がり日を出しています。</p>')

C = dict(main="#24524A", main2="#2e6359", paper="#F8FBF9", wood="#DDF0EA", acc="#E8833A", ink="#1d332f", gold="#9fd0c3", line="#d6e6e0", on="#F8FBF9", sub="#58686a")
G = dict(
 place=place, title_genre="クリーニング・シミぬき・布団", description="山形駅近くの「あおばクリーニング」。朝8時から。料金と仕上がり日を、その場で紙に書いてお渡しします。",
 fonts_href="https://fonts.googleapis.com/css2?family=M+PLUS+Rounded+1c:wght@500;800&family=BIZ+UDPGothic:wght@400;700&display=swap",
 font_head='"M PLUS Rounded 1c",sans-serif', font_body='"BIZ UDPGothic",sans-serif', name_weight=800, colors=C, radius="14px", rv_menu=False,
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs=defs, area_line="山形駅から歩いて5分　朝8時から", name_small="クリーニング", name_big="あおば",
 catch="料金と仕上がり日を、<br>その場でお伝えします。", hero=hero, btn2=("#hayami", "料金と仕上がり日"), fixed2=("#hayami", "料金"),
 nav=[("#hayami", "料金", "bag"), ("#menu", "サービス", "menu"), ("#first", "はじめて", "first"), ("#access", "アクセス", "pin")],
 share_title="あおばクリーニング（山形）", schema="DryCleaningOrLaundry",
 sections=[
  scene("こんな時に、<br>使ってください。", "", [("出勤前", "朝8時から<br>あいています", "#access", ICONS["cal"]), ("シミ", "とれるか<br>まず相談", "#first", ICONS["talk"]), ("衣がえ", "冬物を<br>まとめて", "#hayami", ICONS["bag"]), ("布団", "大きいものも<br>どうぞ", "#hayami", ICONS["house"])], style="tile"),
  yoken,
  price_table("そのほかのサービス", "すべて税込です。", [
    ("お手入れ", [("シミぬき", "見てから", "330円〜"), ("撥水加工", "＋1日", "550円〜"), ("ボタン付け", "", "無料")]),
    ("お預かり", [("冬物の保管（10点まで）", "翌秋まで", "4,400円"), ("仕上がり品のお取りおき", "1か月", "無料")])],
    note="クリーニング事故の補償は、クリーニング事故賠償基準にそってご相談します。"),
  flow("first", "はじめての方へ", "", None, "",
       [("持ってくる", "ポケットの中を空にしてお持ちください。"), ("いっしょに確認", "シミや傷みを、その場で一緒に見ます。"), ("引きかえ券", "料金と仕上がり日を書いた券をお渡しします。"), ("受け取り", "受け取ったら、その場で中を確かめてください。")]),
  work("出す時に、<br>いっしょに見ます。", '<svg viewBox="0 0 340 200" role="img" aria-label="カウンターでシャツを広げて確認するイメージイラスト"><rect width="340" height="200" fill="#DDF0EA"/><g filter="url(#rough)"><rect x="20" y="140" width="300" height="30" fill="#fff" stroke="#24524A" stroke-width="2.5"/><use href="#shirt" x="80" y="40" width="100" height="110" fill="#BFE3F2"/>'
       '<circle cx="146" cy="100" r="8" fill="#E8833A" opacity=".7"/><circle cx="146" cy="100" r="18" fill="none" stroke="#E8833A" stroke-width="3"/><rect x="220" y="80" width="70" height="56" fill="#fff" stroke="#24524A" stroke-width="2"/><path d="M230 96h50M230 110h50M230 124h30" stroke="#24524A" stroke-width="2"/></g></svg>',
       [("見る", "シミや傷みは、お預かりの時に一緒に確かめます。"), ("伝える", "とれにくいシミは、先に正直にお伝えします。"), ("書く", "仕上がり日は、紙に書いてお渡しします。")]),
  greeting("ごあいさつ", ["大事な服を、お預かりしています。", "シミがとれるかどうか、", "わからないことは正直にお伝えします。", "気軽に相談してください。"], "店主", "青葉 和夫", None, vertical=False),
  space("店内のご案内", '<svg viewBox="0 0 340 200" role="img" aria-label="店内の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#24524A" stroke-width="2"><rect x="8" y="8" width="324" height="170" rx="12"/><rect x="24" y="100" width="200" height="34" rx="6" fill="#DDF0EA"/><path d="M24 40h290" stroke-width="6"/><rect x="250" y="80" width="64" height="80" rx="6"/><path d="M80 178v-12h60v12" stroke="#E8833A"/></g>'
        '<g font-family="BIZ UDPGothic,sans-serif" font-size="12" fill="#1d332f"><text x="124" y="122" text-anchor="middle">受付カウンター</text><text x="170" y="62" text-anchor="middle">仕上がり品のラック</text><text x="282" y="124" text-anchor="middle">工場</text><text x="110" y="158" fill="#E8833A" text-anchor="middle">入口</text></g></svg>',
        [("駐車場", "店の前に2台。車からすぐ出せます。"), ("工場", "店の奥で、自分たちで洗っています。"), ("受け取り", "仕事帰りの19時まで。")]),
  review(place, ["仕上がり日を紙で", "シミの説明が正直", "朝8時から"]),
  reserve("集荷・お届けの予約", "布団など大きいものは、取りにうかがいます（市内）。", mode="people", line_text="仕上がりのお知らせや、衣がえのセールをお届けします。"),
  news([("12月01日", "年末は12月30日まで受け付けます。"), ("11月15日", "冬物の保管を受け付けています。"), ("11月01日", "布団の集荷を始めました。")], "定休日（日曜）"),
  faq([("シミはとれますか？", "シミの種類と時間によります。お預かりの時に見て、お伝えします。"), ("急ぎでお願いできますか？", None), ("仕上がり品はいつまで預かってもらえますか？", "1か月までお取りおきします。"),
       ("革やダウンも出せますか？", "出せます。品物を見てから料金をお伝えします。"), ("カードや電子マネーは使えますか？", None), ("駐車場はありますか？", "店の前に2台あります。")]),
  access(place, "所在地：埼玉県川口市芝樋ノ爪１丁目１１−３３（Googleマップで道順を確認できます）", "%E5%9F%BC%E7%8E%89%E7%9C%8C%E5%B7%9D%E5%8F%A3%E5%B8%82%E8%8A%9D%E6%A8%8B%E3%83%8E%E7%88%AA%EF%BC%91%E4%B8%81%E7%9B%AE%EF%BC%91%EF%BC%91%E2%88%92%EF%BC%93%EF%BC%93%20%E8%A8%AA%E5%95%8F%E4%BB%8B%E8%AD%B7%E3%82%8A%E3%81%82%E3%82%93", title="営業時間・アクセス"),
 ],
 css="""
.fv{background:#F8FBF9;color:#1d332f}
.fv .area,.fv .catch{color:#1d332f}
.fv h1 .nm{font-size:clamp(84px,26vw,170px);color:#24524A;white-space:nowrap}
.fv .status{background:#fff;border-color:#d6e6e0}.fv .btn.line{color:#1d332f;border-color:#1d332f}.fv .cap{color:#58686a}
.tile a{background:#fff;border:2px solid #DDF0EA}
.hayami{background:#fff}
.hy{background:#DDF0EA;border-radius:16px;padding:14px;margin-top:18px}
.hyl{list-style:none;padding:0;margin:0;display:grid;gap:8px}
.hyl li{display:flex;justify-content:space-between;align-items:center;gap:10px;background:#fff;border-radius:12px;padding:8px 10px 8px 14px}
.hyn{font-weight:700;line-height:1.4}.hyn small{display:block;font-weight:400;color:#58686a}
.hyc{display:flex;align-items:center;gap:6px}
.hyc button{width:44px;height:44px;border-radius:50%;border:2px solid #24524A;background:#fff;font:700 20px sans-serif;color:#24524A;cursor:pointer}
.hyc output{min-width:24px;text-align:center;font:800 20px "M PLUS Rounded 1c",sans-serif}
.hyr{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:12px}
.hyr p{margin:0;background:#24524A;color:#fff;border-radius:12px;padding:10px 12px;font-size:13px}
.hyr b{display:block;font:800 22px "M PLUS Rounded 1c",sans-serif;color:#fff}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.menu{background:#DDF0EA}
.job{border-top-color:#E8833A}.job b{color:#24524A}
""",
 js="""(function(){const L=[...document.querySelectorAll(".hyl li")],W="日月火水木金土";function closed(d){return d.getUTCDay()===0}
function u(){let s=0,m=0;L.forEach(li=>{const n=+li.querySelector("output").value;s+=n*+li.dataset.p;if(n)m=Math.max(m,+li.dataset.d)});
document.getElementById("hyp").textContent=s.toLocaleString()+"円";if(!m){document.getElementById("hyd").textContent="—";return}
const d=new Date(Date.now()+9*36e5);let k=0;while(k<m){d.setUTCDate(d.getUTCDate()+1);if(!closed(d))k++}document.getElementById("hyd").textContent=`${d.getUTCMonth()+1}/${d.getUTCDate()}（${W[d.getUTCDay()]}）から`}
L.forEach((li,i)=>{const o=li.querySelector("output");o.value=i===0?3:0;const[b1,b2]=li.querySelectorAll("button");b1.onclick=()=>{o.value=Math.max(0,+o.value-1);u()};b2.onclick=()=>{o.value=+o.value+1;u()}});u();})();""",
)

from sora_conf import apply_sora
apply_sora(globals(), "hanyou")

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 story={"title": "集荷から仕上がりまで、<br>4つの流れです。", "lead": "お預かりから、お届けまでの流れを先にご覧ください。",
        "steps": [("予約", "電話か、このページの予約フォームから集荷を申し込みます。"), ("集荷", "指定の時間に、お品物を取りにうかがいます（市内）。"),
                  ("確認・見積もり", "お品物を広げてシミや素材を確かめ、料金と仕上がり日をお伝えします。"), ("仕上がり・お届け", "仕上がった品は、ご指定の場所へお届けします（市内）。")]},
 slider={"title": "仕上がりの例", "lead": "仕上がりの例は表示例です。横にスワイプできます。",
         "items": [(PX(10565607, 800, 1000), "洗濯物が干された明るい部屋のイメージ写真", "お預かりした衣類を干す部屋（表示例）"), (PX(4495704, 800, 1000), "衣類のイメージ写真", "ダウンジャケット（表示例）"),
                   (PX(6068952, 800, 1000), "ワークシャツのイメージ写真", "ワイシャツ（表示例）"), (PX(11899611, 800, 1000), "洗濯物が干された明るい部屋のイメージ写真", "仕上げ前の自然乾燥（表示例）")]},
 anshin={"title": "お預かりの前に", "lead": "お見積もりは、お預かりの前にご確認いただけます。",
         "tags": ["集荷・お届けOK", "シミ抜きのご相談OK", "お直しのご相談OK", "急ぎのご相談OK", "お一人でもOK", "カード可"],
         "rows": [("相談・見積もり", "無料（見積もりは、お預かりの前にご確認いただけます）"), ("対応エリア", "山形市内（集荷・お届け）"),
                  ("お支払い", "現金・クレジットカード・電子マネー"), ("受付時間", "平日8時〜19時、土曜9時〜17時（日曜日はお休み）"),
                  ("キャンセル規定", "集荷のキャンセル・変更は、前日までにお電話でご連絡ください。")],
         "notes": ["シミや素材によっては、仕上がりの確約はできません。事前にご相談ください。", "お預かりの際に、お品物の状態を一緒に確認します。", "お届けの時間は、ご希望に合わせてご相談ください。"]},
 updates={"title": "最近の、<br>お店のこと。", "lead": "仕上がりの例と、年末年始のお知らせです。",
          "items": [("12.01", "お知らせ", "年末年始の受付時間を、店頭に貼り出しました", PX(10565607, 600, 600), "洗濯物が干された明るい部屋のイメージ写真"),
                    ("11.20", "仕上がりの例", "ダウンジャケットを、洗って乾かした仕上がりの例（表示例）", PX(4495704, 600, 600), "衣類のイメージ写真"),
                    ("11.03", "季節のお知らせ", "衣替えの季節なので、毛布と布団のお預かりを始めました", PX(11899611, 600, 600), "洗濯物が干された明るい部屋のイメージ写真")]},
 people={"title": "お預かりを担当するのは、<br>この人です。", "lead": "わからないことは、正直にお伝えします。",
         "items": [{"ini": "M", "role": "仕上げ担当", "name": "まつむら", "stats": [("30", "年", "クリーニングの経験"), ("1", "つ", "資格（クリーニング師）"), ("8", "時", "毎朝、受付を開ける時刻")],
                    "quals": ["クリーニング師", "シミ抜きの技能"], "msg": "シミがとれるかどうかも、正直にお伝えします。"}]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'soft', 'pat': 'dots', 'alt': 'waves', 'dark': 'velvet', 'glow': '#ffffff', 'op': '.10'}


# =====================================================================
# 店舗固有の差し替え（ここだけ書き換える。上のお手本の中身は削らない）
#   差し替えてよいもの：店名・地域・ジャンル語・マップ/座標・分かっている住所/電話/営業時間
#   差し替えないもの  ：品書き・価格・店主紹介・強み等のサンプル内容（build が「表示例」注記を付ける）
# =====================================================================
G.update(
    area_line="埼玉県川口市　訪問介護・店舗",      # FVの小さな地域行
    name_small="",                          # 店名を2行にする時の上の行（不要なら "" ）
    name_big="訪問介護りあん",                      # 店名（一番目立たせる）
    title_genre="訪問介護",
    catch="川口市芝樋ノ爪の訪問介護。<br>平日9時〜18時（日曜・祝日・年末年始はお休み）。<br>電話 048-458-3474",
    description="埼玉県川口市芝樋ノ爪の訪問介護「訪問介護りあん」のご案内（営業用サンプル）。訪問介護・通院等乗降介助。平日9時〜18時、日曜・祝日・年末年始は休み。電話 048-458-3474。",
    share_title="訪問介護りあん（訪問介護）",
)
# お手本の架空店舗の言葉 → この店の言葉（HTML全体を置換。長い語を先に）。名前・地域は build が自動でも置換する
SUBS = []
