"""実店舗デモ：demo-lp/2026-12-05/om-nom-nom-h7q4（お手本 genres/teishoku.py の全コピーから作成）
お手本の構造・全セクション・機能は削らない。書き換えるのは末尾の「店舗固有の差し替え」ブロックだけ。
トップ画像・メニュー写真など：お手本の img/ と同じ枚数・配置が自動でコピーされる（ジャンルに合う画像）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "food-teishoku", "定食・食堂・とんかつ・洋食", "飲食店", 110
RESEARCH = ["とん一食堂（伊豆の国）", "まんてん食堂（鳥羽）", "小樽食堂（名古屋）", "角家（名古屋）", "かつ雅 小幡店", "豊岡の駅前の定食屋（創業昭和8年）", "熊本のとんかつ店（Retty）", "京都の大衆食堂（Retty）", "兵庫の定食店（Retty）"]

import json, pathlib
IMG1,IMG2,IMG3='1568901346375-23c9450c58cd','1571091718767-18b5b1457add','1594212699903-ec8a3eca50f5'
def UB(i,w,h): return f'https://images.unsplash.com/photo-{i}?auto=format&fit=crop&w={w}&h={h}&q=70'
OUT = "demo-lp/2026-12-05/om-nom-nom-h7q4"
TEMPLATE = "teishoku"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="1.5"/></filter>'
 '<linearGradient id="gKatsu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E7B25C"/><stop offset="1" stop-color="#B9772E"/></linearGradient>'
 '<symbol id="obon" viewBox="0 0 300 180"><path d="M10 40h280l-10 130H20z" fill="#7A4A2A" stroke="#2a1a10" stroke-width="2"/><path d="M18 46h264l-8 116H26z" fill="#9A5E36"/></symbol>'
 '<symbol id="gohan" viewBox="0 0 90 80"><path d="M6 30h78q-4 44-39 44T6 30z" fill="#fff" stroke="#2a1a10" stroke-width="2"/><path d="M8 30q37-34 74 0z" fill="#FBFAF4" stroke="#ddd"/><path d="M14 50h62" stroke="#6B2D1A" stroke-width="4"/></symbol>'
 '<symbol id="shiru" viewBox="0 0 90 80"><path d="M6 30h78q-4 44-39 44T6 30z" fill="#3A1A10" stroke="#2a1a10" stroke-width="2"/><ellipse cx="45" cy="30" rx="39" ry="9" fill="#B87A3E"/><rect x="30" y="24" width="10" height="8" fill="#F4F0E2"/><path d="M50 28h10" stroke="#5E9A3A" stroke-width="4"/></symbol>'
 '<symbol id="katsu" viewBox="0 0 160 100"><ellipse cx="80" cy="70" rx="76" ry="26" fill="#fff" stroke="#2a1a10" stroke-width="2"/>' + "".join(f'<path d="M{20+i*6} 64q14-30 30-36" stroke="#8DBF4A" stroke-width="3" fill="none"/>' for i in range(6)) +
 "".join(f'<rect x="{54+i*18}" y="34" width="16" height="36" rx="3" fill="url(#gKatsu)" stroke="#8a5420" transform="rotate(-8 {62+i*18} 52)"/>' for i in range(5)) + '<circle cx="146" cy="62" r="6" fill="#F2D24A"/></symbol>'
 '<symbol id="shoga" viewBox="0 0 160 100"><ellipse cx="80" cy="70" rx="76" ry="26" fill="#fff" stroke="#2a1a10" stroke-width="2"/>' + "".join(f'<path d="M20 64q14-30 30-36" stroke="#8DBF4A" stroke-width="3" fill="none" transform="translate({i*6} 0)"/>' for i in range(5)) + "".join(f'<path d="{blob(70+i*16,58-i*4,24,10,9,.2,i+3,-.3)}" fill="#9A5A2E" stroke="#6a3a1a"/>' for i in range(4)) + '</symbol>'
 '<symbol id="fry" viewBox="0 0 160 100"><ellipse cx="80" cy="70" rx="76" ry="26" fill="#fff" stroke="#2a1a10" stroke-width="2"/>' + "".join(f'<path d="M20 64q14-30 30-36" stroke="#8DBF4A" stroke-width="3" fill="none" transform="translate({i*6} 0)"/>' for i in range(5)) + '<path d="M60 70q30-50 70-50l6 8q-40 6-66 46z" fill="url(#gKatsu)" stroke="#8a5420"/><path d="M130 20l10-8 2 12z" fill="#E2683F"/><ellipse cx="80" cy="64" rx="20" ry="13" fill="url(#gKatsu)" stroke="#8a5420"/><path d="M112 70q14-16 30-8q-10 18-30 8z" fill="url(#gKatsu)" stroke="#8a5420"/><circle cx="146" cy="66" r="6" fill="#F2D24A"/></symbol>'
 '<symbol id="kobachi" viewBox="0 0 60 40"><path d="M4 12h52l-6 24H10z" fill="#fff" stroke="#2a1a10" stroke-width="2"/><path d="M14 12q16-10 32 0" fill="#C98A5A"/></symbol>'
)

def teishoku(label, main="katsu"):
    return (f'<svg viewBox="0 0 300 180" role="img" aria-label="{label}のイメージイラスト"><g filter="url(#rough)"><use href="#obon"/><use href="#gohan" x="30" y="96" width="80" height="71"/><use href="#shiru" x="190" y="96" width="80" height="71"/>'
            f'<use href="#{main}" x="70" y="30" width="160" height="100"/><use href="#kobachi" x="30" y="56" width="50" height="33"/></g></svg>')

hero = ('<svg class="hero-ill" viewBox="0 0 360 260" role="img" aria-label="ハンバーガーのイメージイラスト"><rect width="360" height="260" fill="#F2C14E"/>'
        '<rect x="20" y="16" width="320" height="60" fill="#6B2D1A"/><text x="180" y="56" text-anchor="middle" font-family="Mochiy Pop One,sans-serif" font-size="24" fill="#FBF7EC" letter-spacing="6">チーズバーガー 980円</text>'
        '<g transform="translate(20 80)"><g filter="url(#rough)"><use href="#obon" width="320" height="192"/><use href="#gohan" x="32" y="102" width="86" height="76"/><use href="#shiru" x="202" y="102" width="86" height="76"/>'
        '<use href="#katsu" x="74" y="30" width="172" height="108"/><use href="#kobachi" x="30" y="58" width="54" height="36"/></g></g>'
        '<g class="steam" fill="none" stroke="#fff" stroke-width="3"><path d="M70 182q-8-12 0-24t0-24"/><path d="M262 182q-8-12 0-24t0-24"/></g></svg>')

WEEK = [("月", "生姜焼き"), ("火", "アジフライとコロッケ"), ("水", "鶏の唐揚げ"), ("木", "さばの味噌煮"), ("金", "ハンバーグ"), ("土", "カツ丼とミニそば")]

C = dict(main="#6B2D1A", main2="#7E3A25", paper="#FBF7EC", wood="#F6E7BE", acc="#C8442E", ink="#2a2118", gold="#F2C14E", line="#e6d8b4", on="#FBF7EC", sub="#62574a")
G = dict(
 place=place, title_genre="定食・とんかつ", description="板橋区坂下の「OM NOM NOM」。肉の味がしっかり伝わるハンバーガーとアルコールメニュー。",
 fonts_href="https://fonts.googleapis.com/css2?family=Mochiy+Pop+One&family=Zen+Maru+Gothic:wght@400;500;700&display=swap",
 font_head='"Mochiy Pop One",sans-serif', font_body='"Zen Maru Gothic",sans-serif', name_weight=400, colors=C, radius="10px",
 tex=dict(paper=dots("#6B2D1A", .05, 20, 1.4), wood=stripes("#C8442E", .05, 10), main=noise(1,1,1,.05,".8",4), alt=dots("#6B2D1A", .05, 20, 1.4)),
 defs=defs, ticker=["肉の味がしっかり伝わるハンバーガー", "アルコールメニューも用意しています"],
 area_line="高岡・末広町　昭和から続く町の食堂", name_small="お食事処", name_big="まるや食堂",
 catch="パティは、肉そのもの。<br>スパイスの効いた<br>大人のハンバーガー。", hero=hero, btn2=("#menu", "バーガーを見る"), fixed2=("#menu", "メニュー"),
 nav=[("#menu", "メニュー", "menu"), ("#seats", "お席", "seat"), ("#access", "営業時間", "pin")],
 share_title="まるや食堂（高岡の定食屋）", schema="Restaurant",
 sections=[
  scene("今日は、<br>どれにしますか。", "ハンバーガーを中心に、ごはん代わりにもお酒のお供にも。", [("定番", "チェダー<br>チーズバーガー", "#menu", ICONS["cal"]), ("ボリューム", "ポテトつき<br>セット", "#menu", ICONS["menu"]), ("ひとりで", "カウンター<br>さっと", "#seats", ICONS["seat"]), ("持ち帰り", "テイクアウト<br>電話で", "#takeout", ICONS["bag"])], style="tile"),
  menu_cards("バーガー", "表示例です。お店の実際のメニューと価格に書き換えます。", [
    ("チェダーチーズバーガー", "980円", "看板", "肉の味がしっかり伝わるパティに、チェダーチーズを重ねて", photo("https://images.unsplash.com/photo-1568901346375-23c9450c58cd?auto=format&fit=crop&w=900&h=600&q=70", "チーズバーガーのイメージ写真")),
    ("スクランブルエッグ照り焼きバーガー", "950円", "人気", "フライドポテトつき。甘辛い照り焼きとたまごの組み合わせ", photo("https://images.unsplash.com/photo-1571091718767-18b5b1457add?auto=format&fit=crop&w=900&h=600&q=70", "ハンバーガーのイメージ写真")),
    ("スパイスソースバーガー", "1,100円", None, "スパイスの効いたソースで、大人の一個に", photo("https://images.unsplash.com/photo-1594212699903-ec8a3eca50f5?auto=format&fit=crop&w=900&h=600&q=70", "ハンバーガーとフライドポテトのイメージ写真"))],
    [("フライドポテト", "400円"), ("ドリンク", "300円〜"), ("アルコール各種", "500円〜"), ("パティ追加", "300円")], dark=False, cols=3),
  work("一個ずつ、<br>紙袋に包んで。", photo("https://images.unsplash.com/photo-1594212699903-ec8a3eca50f5?auto=format&fit=crop&w=900&h=600&q=70", "ハンバーガーとフライドポテトのイメージ写真"), [("焼く", "パティは注文を受けてから、肉の味がしっかり出るように焼きます。"), ("重ねる", "バンズ・野菜・チーズ・ソースを、高さを出して重ねます。"), ("包む", "紙袋に包んでお出しします。袋ごと持って、かぶりつくスタイルです。")], "内容は、お店の実際のやり方に合わせて書き直します。"),
  greeting("ごあいさつ", ["ハンバーガー店で長く店長を務め、", "パティとソースのバランスを", "ずっと考えてきました。", "肉の味をしっかり楽しめる一個を、", "ゆっくり味わってください。"], "店主", "OM NOM NOM", None, vertical=False),
  space("お席のご案内", '<svg viewBox="0 0 340 210" role="img" aria-label="店内の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#2a2118" stroke-width="2"><rect x="8" y="8" width="324" height="180"/><rect x="24" y="24" width="180" height="34" fill="#F6E7BE"/><rect x="230" y="24" width="86" height="80" fill="#eef3ea"/><path d="M60 188v-14h50v14" stroke="#C8442E"/></g>'
        '<path d="M34 74h160" stroke="#2a2118" stroke-width="16" stroke-linecap="round" stroke-dasharray="0 26"/><path d="M34 74h160" stroke="#fff" stroke-width="12" stroke-linecap="round" stroke-dasharray="0 26"/>'
        + "".join(f'<rect x="{x}" y="112" width="60" height="40" rx="4" fill="#fff" stroke="#2a2118"/>' for x in (24, 104, 184, 256)) +
        '<g font-family="Zen Maru Gothic,sans-serif" font-size="12" fill="#2a2118"><text x="114" y="46" text-anchor="middle">厨房</text><text x="114" y="100" text-anchor="middle">カウンター</text><text x="273" y="68" text-anchor="middle">ソファ席</text><text x="170" y="170" text-anchor="middle">テーブル席</text><text x="85" y="166" fill="#C8442E" text-anchor="middle">入口</text></g></svg>',
        [("カウンター", "お一人でさっと（表示例）"), ("テーブル", "お友だち・ご家族と（表示例）"), ("店内", "絵本やおもちゃが飾られています")]),
  review(place, ["パティが肉そのもの", "スパイスの効いたソース", "ボリュームがある"]),
  flow("takeout", "テイクアウト", "できたてのハンバーガーを、お持ち帰りできます。", None, "", [("お電話で", "ご来店前にお電話で注文できます（表示例）。"), ("受け取り", "時間を決めてお店で。紙袋に包んでお渡しします。"), ("たくさんの時", "複数個は事前にご相談ください。")]),
  reserve("テイクアウトの予約", "受け取りの日・メニュー・時間を選ぶだけ。定休日は選べないようになっています。", mode="menu", menus=["チェダーチーズバーガー", "スクランブルエッグ照り焼きバーガー", "スパイスソースバーガー", "フライドポテト"], line_text="新メニューと、臨時休業のお知らせをお届け。"),
  news([("12月01日", "年末年始の営業日をお知らせします。"), ("11月15日", "冬の限定バーガーを始めました。"), ("11月01日", "テイクアウトの事前予約を始めました。")], "店休日（毎週水曜）"),
  faq([("定休日はいつですか？", "毎週水曜日です。日曜はランチのみの営業です。"), ("お酒は飲めますか？", "はい、アルコールメニューも用意しています。"), ("ひとりでも入れますか？", "はい、お一人でもどうぞ。"),
       ("テイクアウトはできますか？", "できます。お電話でご相談ください。"), ("出前はしていますか？", None), ("駐車場はありますか？", None), ("カードや電子マネーは使えますか？", None)]),
  access(place, "都営三田線 志村三丁目駅から歩いて6分", "%E6%9D%BF%E6%A9%8B%E5%8C%BA%E5%9D%82%E4%B8%8B1-4-2"),
 ],
 css="""
.rv{}
.fv h1 .nm{font-size:clamp(56px,16vw,120px);color:#F2C14E;letter-spacing:.02em;white-space:nowrap}
h2{font-weight:400}
.tile a{border:2px solid #2a2118;border-radius:12px;box-shadow:3px 3px 0 #F2C14E}
.tile b{font-family:"Mochiy Pop One",sans-serif;font-weight:400}
.higawari{background:#6B2D1A;color:#FBF7EC}
.week{list-style:none;margin-top:20px;display:grid;gap:8px}
.week li{display:grid;grid-template-columns:48px 1fr auto;gap:12px;align-items:center;background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.25);border-radius:10px;padding:10px 12px}
.week .d{font-family:"Mochiy Pop One",sans-serif;font-size:22px;width:44px;height:44px;display:grid;place-items:center;border-radius:50%;background:#FBF7EC;color:#6B2D1A}
.week b{font-size:18px}
.week li.today{background:#F2C14E;color:#2a2118;border-color:#F2C14E}
.week li.today em{font-style:normal;font-weight:700;background:#C8442E;color:#fff;border-radius:999px;padding:2px 10px;font-size:13px}
.okawari{margin-top:16px;font-size:18px}.okawari b{font-family:"Mochiy Pop One",sans-serif;font-weight:400;color:#F2C14E;font-size:24px}
.higawari .note{color:#e3eadf;font-size:13px;margin-top:6px}
.mcard{border:2px solid #2a2118}
.job b{font-family:"Mochiy Pop One",sans-serif;font-weight:400}
.aisatsu{background:#2a2118!important}
@media(min-width:760px){.week{grid-template-columns:1fr 1fr}}
""",
 js="""(function(){const {d}=nowJST();document.querySelectorAll("#week li").forEach(li=>{if(+li.dataset.w===d){li.classList.add("today");li.querySelector("em").textContent="今日"}});})();""",
)


from sora_conf import apply_sora
from sora_conf import CONF
CONF["omnom"] = dict(CONF["teishoku"], hero=0, alt="ハンバーガーのイメージ写真", eyebrow="OM NOM NOM — BURGER & BAR", tate="肉が、主役。",
    wm={"scene": "Burger", "menu": "Menu", "access": "Welcome"},
    str=[("パティ", "肉の味が、<br>しっかり伝わる。", "パティは肉そのもの。<br>肉の味を、素直に楽しめます。", 2, "ハンバーガーのイメージ写真"),
         ("ソース", "スパイスの効いた、<br>大人の味。", "スパイスの効いたソースで、<br>大人が楽しめる一個に。", 3, "ハンバーガーとポテトのイメージ写真"),
         ("お酒", "バーガーと、<br>一杯。", "アルコールメニューも用意しています。<br>夜はお酒のお供にもどうぞ。", 4, "ハンバーガーのイメージ写真")])
apply_sora(globals(), "omnom")

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 kanban={"title": "まずは、この3つを。", "lead": "表示例です。お店のメニューに書き換えます。",
         "items": [("チェダーチーズバーガー", "980円", "肉の味がしっかり伝わるパティに、チェダーチーズを重ねた看板です。", UB(IMG1,900,900), "チーズバーガーのイメージ写真"),
                   ("スクランブルエッグ照り焼きバーガー", "950円", "フライドポテトつき。甘辛い照り焼きとたまごの組み合わせです。", UB(IMG2,900,900), "ハンバーガーのイメージ写真"),
                   ("スパイスソースバーガー", "1,100円", "スパイスの効いたソースで、大人が楽しめる一個です。", UB(IMG3,900,900), "ハンバーガーとポテトのイメージ写真")],
         "more": ("#menu", "メニューをすべて見る")},
 story={"title": "ハンバーガーは、<br>四つの順で食べます。", "lead": "紙袋に包んで、かぶりつきます。",
        "src": UB(IMG2, 900, 1100), "alt": "ハンバーガーのイメージ写真",
        "steps": [("起", "まずは香りから。焼きたてのパティとバンズの香りが立ちます。"),
                  ("承", "紙袋ごと持って、ひと口。高さのある一個を、そのままかぶりつきます。"),
                  ("転", "パティの肉感と、スパイスの効いたソースが重なります。"),
                  ("結", "最後まで、肉の味を楽しめます。夜はお酒と一緒にどうぞ。")]},
 anshin={"title": "ご来店の前に", "lead": "お一人でも、お友だち同士でも。",
         "tags": ["お一人でもOK", "アルコールあり", "テイクアウト相談可", "ランチ・ディナー営業", "お子様連れ相談可", "お支払いはお店でご確認ください"],
         "rows": [("席数", "表示例です。お店の実際の席数に書き換えます。"), ("個室・貸切", "お店にご確認ください。"),
                  ("お支払い", "お店でご確認ください（クレジットカードは使えない旨の掲載あり）"), ("キャンセル規定", "テイクアウトのご予約は、前日までにご連絡ください（表示例）。"),
                  ("予約の締め切り", "お席のご予約は、お電話でご相談ください。")],
         "notes": ["混み合う時間は、少しお待ちいただく場合があります。", "営業時間・定休日は、変更になる場合があります。お出かけ前にご確認ください。"]},
 people={"title": "厨房に立つのは、<br>この人です。", "lead": "ハンバーガー店で長く店長を務めた店主です。",
         "items": [{"ini": "O", "role": "店主", "name": "店主", "stats": [("25", "年", "ハンバーガー店での店長経験（開店時の取材記事より）"), ("1", "個", "毎回ていねいに焼く"), ("1", "品", "パティとソースのバランス")],
                    "quals": ["食品衛生責任者"], "msg": "肉の味をしっかり楽しめる、大人のハンバーガーをどうぞ。"}]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'washi', 'pat': 'ichimatsu', 'alt': 'none', 'dark': 'wood', 'glow': '#fff6e6', 'op': '.08'}


# =====================================================================
# 店舗固有の差し替え（ここだけ書き換える。上のお手本の中身は削らない）
#   差し替えてよいもの：店名・地域・ジャンル語・マップ/座標・分かっている住所/電話/営業時間
#   差し替えないもの  ：品書き・価格・店主紹介・強み等のサンプル内容（build が「表示例」注記を付ける）
# =====================================================================
G.update(
    area_line="板橋区坂下・志村三丁目　ハンバーガー",
    name_small="",
    name_big="OM NOM NOM",
    title_genre="ハンバーガー",
    description="板橋区坂下・志村三丁目駅近くのハンバーガー店「OM NOM NOM」のご案内（営業用サンプル）。肉の味がしっかり伝わるパティと、スパイスの効いたソース。",
    share_title="OM NOM NOM（板橋区坂下のハンバーガー）",
)
def _px(i): return f"https://images.pexels.com/photos/{i}/pexels-photo-{i}.jpeg?auto=compress&amp;cs=tinysrgb&amp;fit=crop&amp;w=700&amp;h=760"
def _ub(i): return f"https://images.unsplash.com/photo-{i}?auto=format&amp;fit=crop&amp;w=700&amp;h=760&amp;q=70"
SUBS = [(_px(1310777), _ub(IMG1)), (_px(835814), _ub(IMG2)), (_px(884596), _ub(IMG3)), ("毎週日曜日です。土曜はお昼だけ営業しています。", "毎週水曜日です。")]
