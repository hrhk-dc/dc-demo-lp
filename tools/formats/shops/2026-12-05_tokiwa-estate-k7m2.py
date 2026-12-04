"""実店舗デモ：demo-lp/2026-12-05/tokiwa-estate-k7m2（お手本 genres/baibai.py の全コピーから作成）
お手本の構造・全セクション・機能は削らない。書き換えるのは末尾の「店舗固有の差し替え」ブロックだけ。
トップ画像・メニュー写真など：お手本の img/ と同じ枚数・配置が自動でコピーされる（ジャンルに合う画像）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "fudosan-baibai", "売買・買取", "不動産", 20
RESEARCH = ["e-estate：家を売るならどこがいい（仲介と買取のちがい・査定額だけで選ばない）", "幻冬舎GOLD：地域密着型の不動産会社の見つけ方", "OCEANS：地元の老舗不動産の見分け方",
            "国土交通省 宅地建物取引業法（仲介手数料の上限）", "賃貸仲介の調査（fudosan-chintai と共通）"]

import json, pathlib
OUT = "demo-lp/2026-12-05/tokiwa-estate-k7m2"
TEMPLATE = "baibai"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="29"/><feDisplacementMap in="SourceGraphic" scale="1"/></filter>'
 '<symbol id="ie" viewBox="0 0 140 120"><path d="M10 56L70 8l60 48" fill="#8C3B2E" stroke="#1E3328" stroke-width="3" stroke-linejoin="round"/><rect x="22" y="52" width="96" height="64" stroke="#1E3328" stroke-width="2.5"/><rect x="40" y="70" width="22" height="20" fill="#FBF6EC" stroke="#1E3328" stroke-width="1.5"/><rect x="80" y="76" width="20" height="40" fill="#1E3328"/></symbol>'
 '<symbol id="doc" viewBox="0 0 70 90"><rect x="4" y="4" width="62" height="82" fill="#fff" stroke="#1E3328" stroke-width="2"/><path d="M14 22h42M14 34h42M14 46h30" stroke="#1E3328" stroke-width="2"/><circle cx="48" cy="68" r="10" fill="none" stroke="#8C3B2E" stroke-width="2.5"/></symbol>'
)

hero = ('<svg class="hero-ill" viewBox="0 0 360 260" role="img" aria-label="家と書類、町並みのイメージイラスト"><rect width="360" height="260" fill="#E3EADF"/><g filter="url(#rough)">'
        '<path d="M0 90h40v-30h30v30h30v-20h40v20h220" fill="none" stroke="#9fb3a1" stroke-width="2"/><path d="M0 224h360" stroke="#1E3328" stroke-width="3"/>'
        '<use href="#ie" x="40" y="80" width="170" height="146" fill="#FBF6EC"/><use href="#ie" x="210" y="134" width="100" height="90" fill="#D9C8A4"/><use href="#doc" x="282" y="40" width="54" height="70"/></g></svg>')

sim = sec("tesu", "tesu", h2("値段を入れると、<br>仲介手数料の上限が出ます。", "仲介手数料は、法律で上限が決まっています。") +
  '<div class="ts"><label><span>売買の価格</span><span class="tsi"><input type="number" id="tsp" value="2000" step="50" min="100" inputmode="numeric" aria-label="売買の価格（万円）">万円</span></label>'
  '<p class="tsr" aria-live="polite">仲介手数料の上限（税込）<b id="tsr"></b></p><p class="tsf" id="tsf"></p></div>'
  '<div class="cmp"><div><b>仲介</b><p>買う人をさがして売ります。時間はかかりますが、相場に近い値段をめざせます。</p></div><div><b>買取</b><p>当社が直接買い取ります。早く売れますが、値段は仲介より低くなりやすいです。手数料はかかりません。</p></div></div>'
  '<p class="note">上限の計算：200万円以下の部分は5%、200万〜400万円の部分は4%、400万円をこえる部分は3%（＋消費税）。法律の上限で、これより安い場合もあります。</p>')

C = dict(main="#1E3328", main2="#2a4436", paper="#FBF6EC", wood="#E3EADF", acc="#8C3B2E", ink="#1b2a22", gold="#B89B5E", line="#dcd6c3", on="#FBF6EC", sub="#5d665f")
G = dict(
 place=place, title_genre="不動産売却・買取・相続", description="高崎市の不動産会社「たちばな不動産」。家や土地の売却、買取、相続した家のご相談。急かさず、仲介と買取のちがいからご説明します。",
 fonts_href="https://fonts.googleapis.com/css2?family=Zen+Old+Mincho:wght@700;900&family=BIZ+UDPGothic:wght@400;700&display=swap",
 font_head='"Zen Old Mincho",serif', font_body='"BIZ UDPGothic",sans-serif', name_weight=900, colors=C, radius="4px", rv_menu=True,
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs=defs, area_line="高崎市・前橋市の家と土地　創業三十年", name_small="不動産の売却・買取", name_big="たちばな不動産",
 catch="売るかどうか、<br>決まっていなくても大丈夫です。<br>まず、話を聞かせてください。", hero=hero, btn2=("#reserve", "無料査定を予約"), fixed2=("#reserve", "査定予約"),
 nav=[("#tesu", "手数料", "bag"), ("#menu", "サービス", "menu"), ("#first", "流れ", "first"), ("#access", "アクセス", "pin")],
 share_title="たちばな不動産（高崎）", schema="RealEstateAgent",
 sections=[
  scene("こんなご相談が、<br>多いです。", "", [("相続した家", "空き家に<br>なっている", "#first", ICONS["house"]), ("住みかえ", "売って<br>新しく買う", "#first", ICONS["cal"]), ("土地", "使っていない<br>土地や畑", "#first", ICONS["pin"]), ("早く売りたい", "買取の<br>ご相談", "#tesu", ICONS["bag"])], style="tile"),
  sim,
  price_table("サービスと料金", "すべて税込です。", [
    ("売却", [("査定（机上・訪問）", "", "無料"), ("仲介手数料", "", "法律の上限まで"), ("買取", "", "手数料なし")]),
    ("そのほか", [("家の中の片付け業者のご紹介", "", "無料"), ("相続の専門家（司法書士など）のご紹介", "", "無料")])],
    note="宅地建物取引業の免許番号は、ご契約後に記入します。"),
  flow("first", "売却の流れ", "", None, "",
       [("ご相談", "売る理由や時期をうかがいます。売るか迷っている段階でもどうぞ。"), ("査定", "家を見て、近くの取引の例から価格をお出しします。"), ("売り方を決める", "仲介にするか、買取にするかを一緒に決めます。"), ("売買の契約", "条件がまとまったら、契約書を読み合わせます。"), ("お引き渡し", "代金の受け取りと、鍵のお渡しをします。")]),
  work("地元の取引を、<br>三十年見てきました。", '<svg viewBox="0 0 340 200" role="img" aria-label="書類と家の模型のイメージイラスト"><rect width="340" height="200" fill="#E3EADF"/><g filter="url(#rough)"><rect x="20" y="150" width="300" height="16" fill="#B89B5E" stroke="#1E3328" stroke-width="2"/><use href="#doc" x="40" y="60" width="70" height="90"/><use href="#doc" x="90" y="70" width="70" height="80"/><use href="#ie" x="190" y="66" width="110" height="86" fill="#FBF6EC"/></g></svg>',
       [("調べる", "近くで実際に売れた値段を調べてお伝えします。"), ("比べる", "仲介と買取を、同じ紙に並べてお見せします。"), ("急かさない", "決めるのは、ご家族で話し合ってからで大丈夫です。")]),
  greeting("ごあいさつ", ["家を売るのは、一生に何度もないことです。", "わからなくて当たり前です。", "相続のことも、片付けのことも、", "順番に一緒に考えていきましょう。"], "代表・宅地建物取引士", "立花 修", None, vertical=True),
  space("事務所のご案内", '<svg viewBox="0 0 340 200" role="img" aria-label="事務所の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#1E3328" stroke-width="2"><rect x="8" y="8" width="324" height="170"/><rect x="30" y="30" width="130" height="70" fill="#E3EADF"/><rect x="190" y="30" width="120" height="70"/><rect x="30" y="120" width="130" height="40"/><path d="M220 178v-12h60v12" stroke="#8C3B2E"/></g>'
        '<g font-family="BIZ UDPGothic,sans-serif" font-size="12" fill="#1b2a22"><text x="95" y="70" text-anchor="middle">相談室（個室）</text><text x="250" y="70" text-anchor="middle">事務スペース</text><text x="95" y="145" text-anchor="middle">受付</text><text x="250" y="158" fill="#8C3B2E" text-anchor="middle">入口</text></g></svg>',
        [("相談室", "扉のある個室です。ほかの人に話を聞かれません。"), ("出張相談", "ご自宅や施設にうかがうこともできます。"), ("駐車場", "事務所の横に4台。")]),
  review(place, ["説明が分かりやすい", "相続の相談", "急かされない"]),
  reserve("査定・相談の予約", "日にち・ご用件・時間を選ぶだけ。", mode="menu", menus=["売却の相談", "訪問査定", "買取の相談", "相続の相談"], line_text="ご家族とのやりとりにも。書類の写真を送っていただくこともできます。"),
  news([("12月01日", "年末年始は12月29日〜1月4日がお休みです。"), ("11月15日", "相続した空き家の相談会を開きます。"), ("11月01日", "日曜日もご予約で相談を受け付けます。")], "定休日（水曜・日曜）"),
  faq([("査定したら、売らないといけませんか？", "いいえ。査定だけでもかまいません。"), ("家の中に荷物が残っていても大丈夫ですか？", "大丈夫です。片付けの業者もご紹介できます。"), ("ほかの会社と比べてもいいですか？", "もちろんです。"),
       ("相続の登記がまだでも相談できますか？", None), ("遠方に住んでいても売れますか？", None), ("土日も相談できますか？", "日曜日はご予約で対応します。")]),
  access(place, "JR高崎駅西口から歩いて5分", "%E9%AB%98%E5%B4%8E%E9%A7%85", title="営業時間・アクセス"),
 ],
 css="""
.fv{background:#FBF6EC;color:#1b2a22}
.fv .area,.fv .catch{color:#1b2a22}
.fv h1 .nm{font-size:clamp(36px,11.5vw,96px);color:#1E3328;white-space:nowrap}
.fv .status{background:#fff;border-color:#dcd6c3}.fv .btn.line{color:#1b2a22;border-color:#1b2a22}.fv .cap{color:#5d665f}
.tile a{background:#fff;border:1px solid #dcd6c3}
.tesu{background:#fff}
.ts{background:#E3EADF;padding:18px;margin-top:18px}
.ts label{display:grid;gap:6px;font-weight:700}
.tsi{display:flex;align-items:center;gap:6px;font-size:20px;min-width:0}
.tsi input{flex:1;min-width:0;width:100%;box-sizing:border-box;font:900 28px "Zen Old Mincho",serif;padding:8px 12px;border:2px solid #1E3328}
.tsr{display:flex;justify-content:space-between;align-items:baseline;flex-wrap:wrap;margin:14px 0 0;font-weight:700}
.tsr b{font:900 30px "Zen Old Mincho",serif;color:#8C3B2E}
.tsf{font-size:13px;color:#5d665f;margin:4px 0 0}
.cmp{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:14px}
.cmp div{border:1.5px solid #1E3328;padding:12px}.cmp b{font-family:"Zen Old Mincho",serif;font-size:20px;color:#8C3B2E}.cmp p{margin:4px 0 0;font-size:14px;line-height:1.7}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.menu{background:#E3EADF}
.job{border-top-color:#8C3B2E}.job b{color:#8C3B2E}
""",
 js="""(function(){const i=document.getElementById("tsp");function u(){const p=Math.max(0,+i.value||0)*10000;let f;
if(p<=2e6)f=p*.05;else if(p<=4e6)f=p*.04+2e4;else f=p*.03+6e4;f=Math.floor(f*1.1);
document.getElementById("tsr").textContent=f.toLocaleString()+"円";document.getElementById("tsf").textContent=`${(p/10000).toLocaleString()}万円で売れた場合の上限です。`}
i.oninput=u;u();})();""",
)

from sora_conf import apply_sora
apply_sora(globals(), "baibai")

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 anshin={"title": "ご相談の前に", "lead": "査定から売却まで、お気軽にどうぞ。",
         "tags": ["査定は無料", "出張査定OK", "買取OK", "相続のご相談OK", "オンライン相談OK", "来店・ご予約でOK"],
         "rows": [("相談・査定", "無料（査定・ご相談は無料です）"), ("対応エリア", "高崎市・前橋市を中心に"),
                  ("お支払い", "仲介手数料は、ご契約の時に現金または振込で。買取は、お引き渡しの時にお支払いいただきます。"),
                  ("営業", "水曜日・日曜日は、ご予約で対応します"), ("キャンセル規定", "査定の日程変更は、前日までにお電話でご連絡ください。")],
         "notes": ["ご相談の前に、物件の住所と広さ、おおよその築年数を教えていただけるとスムーズです。", "査定の結果は、根拠となる取引事例とあわせてご説明します。", "買取と仲介のどちらがよいかは、ご希望に合わせてご提案します。"]},
 kanban={"title": "売り方は、<br>大きく3つあります。", "lead": "どれがよいかは、ご事情によります。比べてから決めてください。", "tag": "売り方",
         "items": [("仲介で売る", "手数料は上限まで", "買う人をさがします。時間はかかりますが、相場に近い値段をめざせます。", PX(31656143, 900, 900), "住まいのイメージ写真"),
                   ("買取で売る", "手数料なし", "当社が直接買い取ります。早く現金化でき、近所に知られにくい方法です。", PX(34134899, 900, 900), "住まいのイメージ写真"),
                   ("相続した家を売る", "ご相談無料", "片付け・登記の専門家のご紹介も含めて、順番にお手伝いします。", PX(31424880, 900, 900), "住まいのイメージ写真")],
         "more": ("#reserve", "無料で査定を相談する")},
 story={"title": "ご相談から、<br>お引き渡しまで。", "lead": "売る時期は、ご家族で決めて大丈夫です。", "src": PX(12955837, 900, 600), "alt": "住まいのイメージ写真",
        "steps": [("ご相談", "売る理由や時期をうかがいます。迷っている段階でもどうぞ。"), ("査定", "家を見て、近くの取引の例から価格をお出しします。"), ("売り方を決める", "仲介か買取かを一緒に決めます。"), ("売買の契約", "条件がまとまったら、契約書を読み合わせます。"), ("お引き渡し", "代金のお支払いと、鍵のお渡しをします。")]},
 slider={"title": "ご相談の例", "lead": "家や土地の種類のイメージです。横にスワイプできます。",
         "items": [(PX(31656143, 800, 1000), "住まいのイメージ写真", "相続した実家"), (PX(34134899, 800, 1000), "住まいのイメージ写真", "住みかえ前のマンション"),
                   (PX(31424880, 800, 1000), "住まいのイメージ写真", "使っていない戸建て"), (PX(34135038, 800, 1000), "住まいのイメージ写真", "古い家の一部")]},
 people={"title": "査定を担当するのは、<br>この人です。", "lead": "地元の取引を、三十年見てきました。",
         "items": [{"ini": "N", "role": "査定・買取の担当", "name": "なかじま", "stats": [("30", "年", "地元の取引の経験"), ("500", "件", "査定のご相談の件数"), ("2", "つ", "資格（宅地建物取引士ほか）")],
                    "quals": ["宅地建物取引士", "相続の手続きの実務経験"], "msg": "わからなくて当たり前です。順番に一緒に考えます。"}]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'paper', 'pat': 'blueprint', 'alt': 'pinstripe', 'dark': 'velvet', 'darkpat': 'grid', 'glow': '#ffffff', 'op': '.09'}


# =====================================================================
# 店舗固有の差し替え（ここだけ書き換える。上のお手本の中身は削らない）
#   差し替えてよいもの：店名・地域・ジャンル語・マップ/座標・分かっている住所/電話/営業時間
#   差し替えないもの  ：品書き・価格・店主紹介・強み等のサンプル内容（build が「表示例」注記を付ける）
# =====================================================================
G.update(
    area_line="川口市・芝樋ノ爪の不動産",      # FVの小さな地域行
    name_small="",                          # 店名を2行にする時の上の行（不要なら "" ）
    name_big="トキワエステート",                      # 店名（一番目立たせる）
    title_genre="不動産",
    description="川口市の不動産会社「トキワエステート」のご案内（営業用サンプル）。",
    share_title="トキワエステート（川口）",
)
# お手本の架空店舗の言葉 → この店の言葉（HTML全体を置換。長い語を先に）。名前・地域は build が自動でも置換する
SUBS = [("たちばな不動産","トキワエステート"),("高崎市・前橋市","川口市周辺"),("高崎市","川口市"),("前橋市","川口市周辺"),("JR高崎駅西口から歩いて5分","川口市芝樋ノ爪1丁目15-38"),("立花 修","担当者"),("創業三十年","")]
