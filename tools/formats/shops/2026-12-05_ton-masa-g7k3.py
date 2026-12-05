"""実店舗デモ：demo-lp/2026-12-05/ton-masa-g7k3（お手本 genres/teishoku.py の全コピーから作成）
お手本の構造・全セクション・機能は削らない。書き換えるのは末尾の「店舗固有の差し替え」ブロックだけ。
トップ画像・メニュー写真など：お手本の img/ と同じ枚数・配置が自動でコピーされる（ジャンルに合う画像）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "food-teishoku", "定食・食堂・とんかつ・洋食", "飲食店", 110
RESEARCH = ["とん一食堂（伊豆の国）", "まんてん食堂（鳥羽）", "小樽食堂（名古屋）", "角家（名古屋）", "かつ雅 小幡店", "豊岡の駅前の定食屋（創業昭和8年）", "熊本のとんかつ店（Retty）", "京都の大衆食堂（Retty）", "兵庫の定食店（Retty）"]

import json, pathlib
OUT = "demo-lp/2026-12-05/ton-masa-g7k3"
TEMPLATE = "teishoku"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="1.5"/></filter>'
 '<linearGradient id="gKatsu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E7B25C"/><stop offset="1" stop-color="#B9772E"/></linearGradient>'
 '<symbol id="obon" viewBox="0 0 300 180"><path d="M10 40h280l-10 130H20z" fill="#7A4A2A" stroke="#2a1a10" stroke-width="2"/><path d="M18 46h264l-8 116H26z" fill="#9A5E36"/></symbol>'
 '<symbol id="gohan" viewBox="0 0 90 80"><path d="M6 30h78q-4 44-39 44T6 30z" fill="#fff" stroke="#2a1a10" stroke-width="2"/><path d="M8 30q37-34 74 0z" fill="#FBFAF4" stroke="#ddd"/><path d="M14 50h62" stroke="#3E6B48" stroke-width="4"/></symbol>'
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

hero = ('<svg class="hero-ill" viewBox="0 0 360 260" role="img" aria-label="お盆にのったとんかつ定食のイメージイラスト"><rect width="360" height="260" fill="#F2C14E"/>'
        '<rect x="20" y="16" width="320" height="60" fill="#3E6B48"/><text x="180" y="56" text-anchor="middle" font-family="Mochiy Pop One,sans-serif" font-size="24" fill="#FBF7EC" letter-spacing="6">ロースかつ定食 850円</text>'
        '<g transform="translate(20 80)"><g filter="url(#rough)"><use href="#obon" width="320" height="192"/><use href="#gohan" x="32" y="102" width="86" height="76"/><use href="#shiru" x="202" y="102" width="86" height="76"/>'
        '<use href="#katsu" x="74" y="30" width="172" height="108"/><use href="#kobachi" x="30" y="58" width="54" height="36"/></g></g>'
        '<g class="steam" fill="none" stroke="#fff" stroke-width="3"><path d="M70 182q-8-12 0-24t0-24"/><path d="M262 182q-8-12 0-24t0-24"/></g></svg>')

WEEK = [("月", "生姜焼き"), ("火", "アジフライとコロッケ"), ("水", "鶏の唐揚げ"), ("木", "さばの味噌煮"), ("金", "ハンバーグ"), ("土", "カツ丼とミニそば")]

C = dict(main="#3E6B48", main2="#4B7C55", paper="#FBF7EC", wood="#F6E7BE", acc="#C8442E", ink="#2a2118", gold="#F2C14E", line="#e6d8b4", on="#FBF7EC", sub="#62574a")
G = dict(
 place=place, title_genre="定食・とんかつ", description="高岡・末広町の「まるや食堂」。ロースかつ定食850円、揚げたてのとんかつ。ご飯とキャベツはおかわり自由。",
 fonts_href="https://fonts.googleapis.com/css2?family=Mochiy+Pop+One&family=Zen+Maru+Gothic:wght@400;500;700&display=swap",
 font_head='"Mochiy Pop One",sans-serif', font_body='"Zen Maru Gothic",sans-serif', name_weight=400, colors=C, radius="10px",
 tex=dict(paper=dots("#3E6B48", .05, 20, 1.4), wood=stripes("#C8442E", .05, 10), main=noise(1,1,1,.05,".8",4), alt=dots("#3E6B48", .05, 20, 1.4)),
 defs=defs, ticker=["ご飯・キャベツはおかわり自由です", "揚げたてのとんかつ・生姜焼き定食"],
 area_line="高岡・末広町　昭和から続く町の食堂", name_small="お食事処", name_big="まるや食堂",
 catch="とんかつも、生姜焼きも。<br>ご飯とキャベツは、<br>おかわり自由です。", hero=hero, btn2=("#menu", "定食を見る"), fixed2=("#menu", "定食"),
 nav=[("#menu", "定食", "menu"), ("#seats", "お席", "seat"), ("#access", "営業時間", "pin")],
 share_title="まるや食堂（高岡の定食屋）", schema="Restaurant",
 sections=[
  scene("お昼は、<br>なににしますか。", "定番の定食をそろえています。", [("定番", "ロースかつ<br>850円", "#menu", ICONS["cal"]), ("がっつり", "ロースかつ<br>大盛り", "#menu", ICONS["menu"]), ("ひとりで", "カウンター<br>さっと", "#seats", ICONS["seat"]), ("持ち帰り", "お弁当<br>電話で", "#takeout", ICONS["bag"])], style="tile"),
  menu_cards("定食", "すべてご飯・味噌汁・小鉢・お新香つき。", [
    ("ロースかつ定食", "1,180円", "看板", "注文を受けてから揚げます。キャベツたっぷり", teishoku("ロースかつ定食")),
    ("生姜焼き定食", "980円", "人気", "甘辛いたれで、ご飯がすすみます", teishoku("生姜焼き定食", "shoga")),
    ("ミックスフライ定食", "1,080円", None, "アジフライ・えびフライ・コロッケ", teishoku("ミックスフライ定食", "fry"))],
    [("ヒレかつ定食", "1,280円"), ("カツ丼", "950円"), ("オムライス", "900円"), ("ご飯大盛り", "無料")], dark=False, cols=3),
  work("揚げたてを、<br>お盆にのせて。", teishoku("揚げたての定食"), [("仕込む", "肉は朝のうちに筋を切って、下味をつけます。"), ("揚げる", "注文を受けてから、二度に分けて揚げます。"), ("盛る", "キャベツは毎朝、手で切ります。")], "内容は、お店の実際のやり方に合わせて書き直します。"),
  greeting("ごあいさつ", ["祖母が始めた食堂を、", "三代目として続けています。", "近くで働く人のお昼ごはん、", "それがこの店の仕事です。", "おなかいっぱいで、午後もがんばってください。"], "三代目", "まるや食堂", None, vertical=False),
  space("お席のご案内", '<svg viewBox="0 0 340 210" role="img" aria-label="店内の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#2a2118" stroke-width="2"><rect x="8" y="8" width="324" height="180"/><rect x="24" y="24" width="180" height="34" fill="#F6E7BE"/><rect x="230" y="24" width="86" height="80" fill="#eef3ea"/><path d="M60 188v-14h50v14" stroke="#C8442E"/></g>'
        '<path d="M34 74h160" stroke="#2a2118" stroke-width="16" stroke-linecap="round" stroke-dasharray="0 26"/><path d="M34 74h160" stroke="#fff" stroke-width="12" stroke-linecap="round" stroke-dasharray="0 26"/>'
        + "".join(f'<rect x="{x}" y="112" width="60" height="40" rx="4" fill="#fff" stroke="#2a2118"/>' for x in (24, 104, 184, 256)) +
        '<g font-family="Zen Maru Gothic,sans-serif" font-size="12" fill="#2a2118"><text x="114" y="46" text-anchor="middle">厨房</text><text x="114" y="100" text-anchor="middle">カウンター 7席</text><text x="273" y="68" text-anchor="middle">小上がり</text><text x="170" y="170" text-anchor="middle">テーブル 4名×4</text><text x="85" y="166" fill="#C8442E" text-anchor="middle">入口</text></g></svg>',
        [("カウンター", "7席。お一人でさっと。"), ("テーブル", "4名様×4卓。"), ("小上がり", "6名様まで。お子様連れに。")]),
  review(place, ["定食が手ごろ", "おかわり自由", "揚げたて"]),
  flow("takeout", "お弁当の持ち帰り", "定食のおかずを、お弁当にできます。", None, "", [("お電話で", "11時からお電話で受け付けます。前日のご予約も。"), ("受け取り", "時間を決めてお店で。容器代はかかりません。"), ("たくさんの時", "10個以上は前日までにご相談ください。")]),
  reserve("お弁当の予約", "受け取りの日・お弁当・時間を選ぶだけ。定休日は選べないようになっています。", mode="menu", menus=["ロースかつ弁当", "ミックスフライ弁当", "生姜焼き弁当", "唐揚げ弁当"], line_text="新しい定食と、臨時休業のお知らせをお届け。"),
  news([("12月01日", "年末は28日まで営業します。"), ("11月15日", "冬季限定のかきフライ定食を始めました。"), ("11月01日", "お弁当の前日予約を始めました。")], "店休日（毎週日曜）"),
  faq([("定休日はいつですか？", "毎週日曜日です。土曜はお昼だけ営業しています。"), ("ご飯のおかわりはできますか？", "ご飯とキャベツはおかわり自由です。"), ("ひとりでも入れますか？", "はい、カウンター席がございます。"),
       ("お弁当は何個から頼めますか？", "1個から承ります。"), ("出前はしていますか？", None), ("駐車場はありますか？", None), ("カードや電子マネーは使えますか？", None)]),
  access(place, "都営三田線 志村三丁目駅から歩いて約8分", "%E5%BF%97%E6%9D%91%E4%B8%89%E4%B8%81%E7%9B%AE%E9%A7%85"),
 ],
 css="""
.rv{}
.fv h1 .nm{font-size:clamp(56px,16vw,120px);color:#F2C14E;letter-spacing:.02em;white-space:nowrap}
h2{font-weight:400}
.tile a{border:2px solid #2a2118;border-radius:12px;box-shadow:3px 3px 0 #F2C14E}
.tile b{font-family:"Mochiy Pop One",sans-serif;font-weight:400}
.higawari{background:#3E6B48;color:#FBF7EC}
.week{list-style:none;margin-top:20px;display:grid;gap:8px}
.week li{display:grid;grid-template-columns:48px 1fr auto;gap:12px;align-items:center;background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.25);border-radius:10px;padding:10px 12px}
.week .d{font-family:"Mochiy Pop One",sans-serif;font-size:22px;width:44px;height:44px;display:grid;place-items:center;border-radius:50%;background:#FBF7EC;color:#3E6B48}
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
apply_sora(globals(), "teishoku")

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 kanban={"title": "まずは、この3つを。", "lead": "注文を受けてから揚げる、食堂の看板です。",
         "items": [("ロースかつ定食", "1,180円", "注文を受けてから揚げます。キャベツたっぷりで、おかわり自由です。", PX(884596, 900, 900), "ロースかつ定食のイメージ写真"),
                   ("生姜焼き定食", "980円", "甘辛いたれで、ご飯がすすむ人気の定食です。", PX(6249398, 900, 900), "生姜焼き定食のイメージ写真"),
                   ("アジフライ定食", "1,080円", "ふっくらしたアジを、揚げたてでお出しします。", PX(1310777, 900, 900), "アジフライ定食のイメージ写真")],
         "more": ("#menu", "定食をすべて見る")},
 story={"title": "ロースかつは、<br>四つの食べ方で。", "lead": "揚げたてのさくさくから、ご飯との組み合わせまで。",
        "src": PX(835814, 900, 1100), "alt": "ロースかつ定食のイメージ写真",
        "steps": [("起", "まずは衣のさくっとした音から。揚げたての香りが立ちます。"),
                  ("承", "そのまま一口。肉のやわらかさと、衣の香ばしさが広がります。"),
                  ("転", "キャベツにソースをからめて。さっぱりした口当たりで、次の一切れへ。"),
                  ("結", "ご飯をひと口。味噌汁と小鉢で、最後まで整った一食になります。")]},
 anshin={"title": "ご来店の前に", "lead": "お昼のお一人様から、お弁当のご予約まで。",
         "tags": ["お一人でもOK", "カウンター席あり", "小上がりあり（お子様連れ）", "ご飯おかわり自由", "お弁当の持ち帰りOK", "現金・電子マネー可"],
         "rows": [("席数", "カウンター7席・テーブル4名様×4卓・小上がり6名様まで"), ("個室・貸切", "個室はございません。小上がりは6名様までです。"),
                  ("お支払い", "現金・電子マネー・クレジットカード"), ("キャンセル規定", "お弁当のご予約は、前日までにお電話でご連絡ください。"),
                  ("予約の締め切り", "お弁当は前日まで（お席は、空きがあればお電話で承ります）")],
         "notes": ["お昼どきは、お席が混み合います。少しお待ちいただく場合があります。", "お弁当は、11時からお電話で承ります。", "定食の内容は、店頭でご確認ください。"]},
 people={"title": "厨房に立つのは、<br>この人です。", "lead": "祖母から続く食堂で、毎日のお昼をつくっています。",
         "items": [{"ini": "S", "role": "三代目", "name": "さいき", "stats": [("3", "代目", "食堂を続けています"), ("20", "年", "厨房での経験"), ("6", "時", "毎朝、キャベツを切り始める時刻")],
                    "quals": ["調理師", "食品衛生責任者"], "msg": "ご飯は、おかわり自由です。毎日、朝から炊いています。"}]},
 updates={"title": "最近の、<br>お店のこと。", "lead": "お弁当の予約と、お弁当のお知らせです。",
          "items": [("12.01", "お知らせ", "年末のお弁当は、前日までご予約を承ります", PX(884596, 600, 600), "ロースかつ定食のイメージ写真"),
                    ("11.20", "季節の新メニュー", "寒い季節に、豚汁の日替わりを始めました", PX(6249398, 600, 600), "生姜焼き定食のイメージ写真"),
                    ("11.03", "今日の仕入れ", "朝、とんかつ用のロース肉を仕入れて、筋を切りました", PX(1310777, 600, 600), "アジフライ定食のイメージ写真")]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'washi', 'pat': 'ichimatsu', 'alt': 'none', 'dark': 'wood', 'glow': '#fff6e6', 'op': '.08'}


# =====================================================================
# 店舗固有の差し替え（ここだけ書き換える。上のお手本の中身は削らない）
#   差し替えてよいもの：店名・地域・ジャンル語・マップ/座標・分かっている住所/電話/営業時間
#   差し替えないもの  ：品書き・価格・店主紹介・強み等のサンプル内容（build が「表示例」注記を付ける）
# =====================================================================
G.update(
    area_line="板橋区・坂下　定食・食堂・とんかつ・洋食",      # FVの小さな地域行
    name_small="",                          # 店名を2行にする時の上の行（不要なら "" ）
    name_big="とん政",                      # 店名（一番目立たせる）
    title_genre="とんかつ店（定食）",
    description="板橋区・坂下のとんかつ店（定食）「とん政」のご案内（営業用サンプル）。",
    share_title="とん政（とんかつ店（定食））",
)
# お手本の架空店舗の言葉 → この店の言葉（HTML全体を置換。長い語を先に）。名前・地域は build が自動でも置換する
SUBS = [('MARUYA — TEISHOKU & YOSHOKU', 'TON MASA — TONKATSU'), ('MARUYA — TEISHOKU &amp; YOSHOKU', 'TON MASA — TONKATSU'), ('あいの風とやま鉄道 高岡駅から歩いて6分', '都営三田線 志村三丁目駅から歩いて約8分'), ('毎週日曜日です。土曜はお昼だけ営業しています。', '毎週月曜日です。（営業時間はお店にご確認ください）'), ('1,180円', '1,500円'), ('現金・電子マネー可', '現金のみ（カード・電子マネーは不可）'), ('カウンター7席・テーブル4名様×4卓・小上がり6名様まで', '全16席（テーブル8席・座敷4席・カウンター4席）'), ('個室はございません。小上がりは6名様までです。', '個室はございません。座敷は4席です。'), ('小上がりあり（お子様連れ）', '座敷あり'), ('現金・電子マネー・クレジットカード', '現金（クレジットカード・電子マネー・QR決済は不可）'), ('カウンター席あり', 'カウンター席あり・全16席')]

SORA["eyebrow"] = "TON MASA — TONKATSU"
SORA["tate"] = "とんかつ、定食。"
