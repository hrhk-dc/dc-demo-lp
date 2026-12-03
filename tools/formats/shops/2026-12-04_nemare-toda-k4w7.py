"""実店舗デモ：demo-lp/2026-12-04/nemare-toda-k4w7（お手本 genres/seitai.py の全コピーから作成）
お手本の構造・全セクション・機能は削らない。書き換えるのは末尾の「店舗固有の差し替え」ブロックだけ。
トップ画像・メニュー写真など：お手本の img/ と同じ枚数・配置が自動でコピーされる（ジャンルに合う画像）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "seitai-seitai", "整体・カイロ", "整体・整骨院", 20
RESEARCH = ["エキテン 整体院の口コミ傾向（説明が丁寧・通う回数を押しつけない）", "国民生活センター 手技による施術の危害情報", "くらしのマーケット 整体の料金相場",
            "ホットペッパービューティー 整体・カイロの掲載構成", "整骨院の調査（seitai-seikotsu と共通）"]

import json, pathlib
OUT = "demo-lp/2026-12-04/nemare-toda-k4w7"
TEMPLATE = "seitai"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="3"/><feDisplacementMap in="SourceGraphic" scale="1.2"/></filter>'
 '<symbol id="tbed" viewBox="0 0 300 110"><rect x="10" y="34" width="280" height="26" rx="6" fill="#F4EFE6" stroke="#2E4A5A" stroke-width="2.5"/><rect x="14" y="26" width="60" height="12" rx="6" fill="#fff" stroke="#2E4A5A" stroke-width="2"/><path d="M40 60v44M260 60v44M40 84h220" stroke="#2E4A5A" stroke-width="5"/></symbol>'
 '<symbol id="hito" viewBox="0 0 60 160"><circle cx="30" cy="18" r="13" fill="#F4EFE6" stroke="#2E4A5A" stroke-width="2.5"/><path d="M30 32v58M12 50l18-8 18 8M30 90l-12 62M30 90l12 62" fill="none" stroke="#2E4A5A" stroke-width="5" stroke-linecap="round"/></symbol>'
 '<symbol id="hand" viewBox="0 0 60 40"><path d="M4 30q10-20 26-22h20q6 0 6 5t-6 5H38l14 2q5 1 4 5t-6 4H30q-14 0-26-1z" fill="#F4EFE6" stroke="#2E4A5A" stroke-width="2"/></symbol>'
)

hero = ('<svg class="hero-ill" viewBox="0 0 360 250" role="img" aria-label="施術ベッドと、手で背中をほぐす様子のイメージイラスト"><rect width="360" height="250" rx="18" fill="#DCE6E8"/><g filter="url(#rough)">'
        '<path d="M0 200h360" stroke="#2E4A5A" stroke-width="2"/><use href="#tbed" x="30" y="110" width="300" height="110"/>'
        '<path d="M70 132q60-14 190-6" stroke="#2E4A5A" stroke-width="18" stroke-linecap="round" fill="none"/><circle cx="62" cy="128" r="14" fill="#F4EFE6" stroke="#2E4A5A" stroke-width="2.5"/>'
        '<circle cx="200" cy="34" r="14" fill="#F4EFE6" stroke="#2E4A5A" stroke-width="2.5"/><path d="M198 50q-4 30 2 64" stroke="#2E4A5A" stroke-width="22" stroke-linecap="round" fill="none"/><path d="M194 62q-20 30-34 54M206 62q10 30 2 54" stroke="#2E4A5A" stroke-width="7" stroke-linecap="round" fill="none"/><use href="#hand" x="140" y="108" width="36" height="24"/><use href="#hand" x="190" y="108" width="36" height="24"/><path d="M150 100q10-8 20 0M200 100q10-8 20 0" stroke="#D97B4A" stroke-width="3" fill="none" stroke-linecap="round"/>'
        '<circle cx="300" cy="50" r="22" fill="#D97B4A" opacity=".25"/></g></svg>')

CHK = [("kata", "肩の高さが左右でちがう", "かたむき"), ("atama", "頭が肩より前に出ている", "猫背"), ("koshi", "反り腰で、腰がつかれやすい", "そり"), ("ashi", "立つと片足に体重をかけがち", "かたより"), ("suwari", "座ると脚を組みたくなる", "かたより")]
check = sec("chk", "check", h2("30秒でできる、<br>姿勢セルフチェック。", "当てはまるものに印をつけてください。気になるところを、来院の時に一緒に見ていきます。") +
  '<div class="ck"><svg viewBox="0 0 160 260" role="img" aria-label="立った姿勢の人と、チェックした場所を示す図"><path d="M80 10v240" stroke="#c9d3d5" stroke-dasharray="4 4"/><use href="#hito" x="40" y="40" width="80" height="210"/>'
  '<g class="pt"><circle id="p-kata" cx="80" cy="96" r="38" /><circle id="p-atama" cx="80" cy="58" r="20"/><circle id="p-koshi" cx="80" cy="150" r="22"/><circle id="p-ashi" cx="80" cy="220" r="26"/><circle id="p-suwari" cx="80" cy="180" r="18"/></g></svg>'
  '<ul class="ckl">' + "".join(f'<li><label><input type="checkbox" data-k="{k}"><span>{t}</span></label></li>' for k, t, _ in CHK) + '</ul></div>'
  '<p class="ckr" aria-live="polite" id="ckr">当てはまるものを選んでください。</p>'
  '<p class="note">これは診断ではありません。体の状態は、来院時のカウンセリングで確かめます。痛みが強い時やしびれがある時は、まず病院にご相談ください。</p>')

C = dict(main="#2E4A5A", main2="#3C5D6E", paper="#F4F6F4", wood="#DCE6E8", acc="#D97B4A", ink="#22313A", gold="#D97B4A", line="#d8dfe0", on="#F4F6F4", sub="#5d6b72")
G = dict(
 place=place, title_genre="整体・骨盤・姿勢", description="倉敷・中央の整体院「ととのえ堂」。体の状態を図で説明し、通う回数を押しつけません。平日20時まで。",
 fonts_href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700;900&family=BIZ+UDPGothic:wght@400;700&display=swap",
 font_head='"Zen Maru Gothic",sans-serif', font_body='"BIZ UDPGothic",sans-serif', name_weight=900, colors=C, radius="14px", rv_menu=True,
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs=defs, area_line="倉敷駅から歩いて6分　平日20時まで", name_small="整体院", name_big="ととのえ堂",
 catch="いまの体の状態を、<br>図でわかりやすく説明します。", hero=hero, btn2=("#reserve", "ネットで予約する"), fixed2=("#reserve", "予約"),
 nav=[("#check", "チェック", "first"), ("#menu", "料金", "bag"), ("#first", "はじめて", "talk"), ("#access", "アクセス", "pin")],
 share_title="整体院 ととのえ堂（倉敷）", schema="HealthAndBeautyBusiness",
 sections=[
  scene("こんな方が、<br>来られています。", "", [("肩・首", "デスクワークで<br>こりやすい", "#check", ICONS["seat"]), ("腰", "立ち仕事で<br>つかれやすい", "#check", ICONS["first"]), ("姿勢", "猫背が<br>気になる", "#check", ICONS["talk"]), ("産後", "骨盤まわりが<br>気になる", "#menu", ICONS["house"])], style="tile"),
  check,
  price_table("料金", "すべて税込です。通う回数は、ご自身で決めてください。", [
    ("はじめての方", [("初回（カウンセリング・姿勢チェック込み）", "60分", "3,980円")]),
    ("2回目から", [("整体", "40分", "4,400円"), ("整体＋骨盤", "60分", "6,050円")]),
    ("そのほか", [("産後の骨盤ケア（託児なし）", "40分", "4,950円"), ("学生", "40分", "3,300円")])]),
  flow("first", "はじめての方へ", "", None, "",
       [("ご予約", "電話かネットで。当日のご予約もどうぞ。"), ("カウンセリング", "いつから・どんな時に気になるかを伺います。"), ("姿勢チェック", "立った姿勢を見て、図で説明します。"), ("施術", "強さは途中でいつでも変えられます。"), ("おうちでのこと", "続けやすい体操を1つだけお伝えします。")]),
  work("説明してから、<br>施術します。", '<svg viewBox="0 0 340 200" role="img" aria-label="姿勢の図を見せながら説明する様子のイメージイラスト"><rect width="340" height="200" rx="16" fill="#DCE6E8"/><g filter="url(#rough)"><rect x="40" y="30" width="120" height="140" rx="10" fill="#fff" stroke="#2E4A5A" stroke-width="2"/><use href="#hito" x="76" y="44" width="48" height="120"/><path d="M100 50v110" stroke="#D97B4A" stroke-dasharray="4 4"/>'
       '<use href="#hito" x="210" y="40" width="56" height="150"/><path d="M250 90l-60 0" stroke="#2E4A5A" stroke-width="5" stroke-linecap="round"/></g></svg>',
       [("みる", "立ち方・座り方のくせを見ます。"), ("つたえる", "どこがどうなっているかを、図でお話しします。"), ("ほぐす", "ボキボキ鳴らす施術はしていません。")]),
  greeting("院長あいさつ", ["整体院に行くのが、こわいという方がいます。", "何をされるか分からないからだと思います。", "ここでは、施術の前にかならず説明します。", "気軽に相談に来てください。"], "院長", "大島 健", None, vertical=False),
  space("院内のご案内", '<svg viewBox="0 0 340 200" role="img" aria-label="院内の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#2E4A5A" stroke-width="2"><rect x="8" y="8" width="324" height="170" rx="10"/><path d="M130 8v170M130 100h202"/><rect x="150" y="30" width="160" height="50" rx="6" fill="#DCE6E8"/><rect x="150" y="116" width="160" height="50" rx="6" fill="#DCE6E8"/><rect x="24" y="30" width="90" height="40" rx="6"/><path d="M50 178v-12h50v12" stroke="#D97B4A"/></g>'
        '<g font-family="BIZ UDPGothic,sans-serif" font-size="12" fill="#22313A"><text x="69" y="54" text-anchor="middle">受付</text><text x="69" y="120" text-anchor="middle">待合</text><text x="230" y="60" text-anchor="middle">施術室1（個室）</text><text x="230" y="146" text-anchor="middle">施術室2（個室）</text><text x="75" y="158" fill="#D97B4A" text-anchor="middle">入口</text></g></svg>',
        [("施術室", "カーテンではなく、扉のある個室が2つ。"), ("着替え", "動きやすい服をお貸しします。"), ("駐車場", "院の前に2台。")]),
  review(place, ["図で説明", "回数を押しつけない", "20時まで"]),
  reserve("ネット予約", "日にち・メニュー・時間を選ぶだけ。", mode="menu", menus=["初回", "整体", "整体＋骨盤", "産後の骨盤ケア"], line_text="空き状況や、おうちでできる体操をときどきお届けします。"),
  news([("12月01日", "年末年始は12月30日〜1月3日がお休みです。"), ("11月10日", "平日20時の枠を増やしました。"), ("11月01日", "日曜日も午前中は開いています。")], "定休日（木曜）"),
  faq([("何回くらい通えばいいですか？", "体の状態によってちがいます。回数はご自身で決めてください。"), ("ボキボキ鳴らしますか？", "鳴らす施術はしていません。"), ("健康保険は使えますか？", "整体は保険の対象外です。"),
       ("服装はどうすればいいですか？", "着替えをお貸しします。"), ("子ども連れでも大丈夫ですか？", None), ("カードや電子マネーは使えますか？", None)]),
  access(place, "所在地：埼玉県戸田市新曽113-3（Googleマップで道順を確認できます）", "%E5%9F%BC%E7%8E%89%E7%9C%8C%E6%88%B8%E7%94%B0%E5%B8%82%E6%96%B0%E6%9B%BD113-3%20%E3%81%AD%E3%81%BE%E3%83%BC%E3%82%8C", title="受付時間・アクセス"),
 ],
 css="""
.fv{background:#F4F6F4;color:#22313A}
.fv .area,.fv .catch{color:#22313A}
.fv h1 .nm{font-size:clamp(56px,17vw,120px);color:#2E4A5A;white-space:nowrap}
.fv .status{background:#fff;border-color:#d8dfe0}.fv .btn.line{color:#22313A;border-color:#22313A}.fv .cap{color:#5d6b72}
.tile a{background:#DCE6E8;border:none}
.chk{background:#fff}
.ck{display:grid;grid-template-columns:120px 1fr;gap:14px;align-items:center;margin-top:18px}
.ck .pt circle{fill:#D97B4A;opacity:0;transition:opacity .3s}
.ck .pt circle.on{opacity:.35}
.ckl{list-style:none;padding:0;margin:0;display:grid;gap:8px}
.ckl label{display:flex;gap:10px;align-items:center;min-height:52px;padding:8px 12px;border:1.5px solid #2E4A5A;border-radius:14px;background:#fff;cursor:pointer;font-weight:700;line-height:1.4}
.ckl input{width:22px;height:22px;accent-color:#D97B4A;flex:none}
.ckl label:has(input:checked){background:#2E4A5A;color:#fff}
.ckr{margin-top:16px;padding:14px 16px;border-radius:14px;background:#DCE6E8;font-weight:700}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.menu{background:#DCE6E8}
.job{border-top-color:#D97B4A}.job b{color:#2E4A5A}
@media(min-width:760px){.ck{grid-template-columns:200px 1fr}}
""",
 js="""(function(){const L={kata:"肩まわり",atama:"首と頭の位置",koshi:"腰の反り",ashi:"立ち方のかたより",suwari:"座り方のくせ"};const r=document.getElementById("ckr");
document.querySelectorAll(".ckl input").forEach(i=>i.onchange=()=>{const on=[...document.querySelectorAll(".ckl input:checked")].map(x=>x.dataset.k);
document.querySelectorAll(".ck .pt circle").forEach(c=>c.classList.toggle("on",on.includes(c.id.slice(2))));
r.textContent=on.length?`${on.length}つ当てはまりました。来院の時に「${on.map(k=>L[k]).join("・")}」を一緒に見ていきましょう。`:"当てはまるものを選んでください。"});})();""",
)


from sora_conf import apply_sora
apply_sora(globals(), "seitai")

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 aki={"title": "直近の空き状況", "lead": "○ 空きあり　△ 残りわずか　× 満席。平日の夜は混みやすいです。", "times": ["10:00", "11:00", "14:00", "16:00", "18:30", "19:30"]},
 anshin={"title": "ご来店の前に", "lead": "はじめての方も、施術内容を先にご説明します。",
         "tags": ["予約なしでも相談OK", "着替え貸出", "施術前に説明あり", "2回目以降の割引あり", "駐車場2台", "カード・電子マネー可"],
         "rows": [("受付時間", "平日 9:00〜12:00、14:00〜20:00（日曜は13:00まで）"), ("お支払い", "現金・クレジットカード・電子マネー・QR決済"), ("キャンセル", "前日までにお電話で"), ("予約の締め切り", "来院の1時間前まで")],
         "notes": ["服装は動きやすいものでお越しください。", "体調が急に変わった時は、来院前にお電話ください。"]},
 people={"title": "担当するのは、<br>この人です。", "lead": "体の使い方を見て、必要な施術をお伝えします。",
         "items": [{"ini": "オ", "role": "院長・整体師", "name": "おおしま", "stats": [("15", "年", "整体の施術歴"), ("2", "万人", "施術した方"), ("6", "割", "デスクワークの方")],
                    "quals": ["整体師（民間資格）"], "msg": "施術の前に、姿勢の図を見ながら説明してから始めます。"}]},
 updates={"title": "コラムと、<br>お知らせ。", "lead": "体の使い方のコラムや、お知らせを載せています。",
          "items": [("12.01", "コラム", "長時間座ったあとに、腰を楽にするコツ", PX(5240677, 600, 600), "姿勢のイメージ写真"),
                    ("11.18", "コラム", "パソコンの高さと、肩のこりの関係", PX(6628700, 600, 600), "デスクワークのイメージ写真"),
                    ("11.10", "お知らせ", "平日20時の枠を増やしました", PX(19695966, 600, 600), "院内のイメージ写真")]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'soft', 'pat': 'waves', 'alt': 'dots', 'dark': 'velvet', 'glow': '#ffffff', 'op': '.10'}


# =====================================================================
# 店舗固有の差し替え（ここだけ書き換える。上のお手本の中身は削らない）
#   差し替えてよいもの：店名・地域・ジャンル語・マップ/座標・分かっている住所/電話/営業時間
#   差し替えないもの  ：品書き・価格・店主紹介・強み等のサンプル内容（build が「表示例」注記を付ける）
# =====================================================================
G.update(
    area_line="戸田市・新曽　整体・カイロ",      # FVの小さな地域行
    name_small="",                          # 店名を2行にする時の上の行（不要なら "" ）
    name_big="ねまーれ",                      # 店名（一番目立たせる）
    title_genre="整体院",
    description="戸田市・新曽の整体院「ねまーれ」のご案内（営業用サンプル）。",
    share_title="ねまーれ（整体院）",
)
# お手本の架空店舗の言葉 → この店の言葉（HTML全体を置換。長い語を先に）。名前・地域は build が自動でも置換する
SUBS = []
