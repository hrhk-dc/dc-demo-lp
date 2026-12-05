"""実店舗デモ：demo-lp/2026-12-05/italian-nano-m4w8（お手本 genres/bistro.py の全コピーから作成）
お手本の構造・全セクション・機能は削らない。書き換えるのは末尾の「店舗固有の差し替え」ブロックだけ。
トップ画像・メニュー写真など：お手本の img/ と同じ枚数・配置が自動でコピーされる（ジャンルに合う画像）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "food-bistro", "イタリアン・フレンチ・ビストロ", "飲食店", 90
RESEARCH = ["Bisteria Satollo（ぐるなび）", "Bistrot a Vin Les Vignes（一休）", "ワインとおしゃれな料理のビストロ（ホットペッパー）", "BISTRONOMIE TKM（一休）", "Bistro Qualite Prix（食べログ）",
            "Sacree Fleur", "W Yokohama The Wine Hall", "俺のフレンチ 銀座", "ラ メゾン ダミ", "French Wine Bar undemi", "西洋料理 一川", "ビストロ若旦那", "ブラッスリータイユ"]

import json, pathlib
OUT = "demo-lp/2026-12-05/italian-nano-m4w8"
TEMPLATE = "bistro"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="2"/><feDisplacementMap in="SourceGraphic" scale="1.3"/></filter>'
 '<radialGradient id="gSteak" cx=".4" cy=".35"><stop offset="0" stop-color="#9B4A34"/><stop offset="1" stop-color="#4E1E14"/></radialGradient>'
 '<symbol id="plate" viewBox="0 0 200 110"><ellipse cx="100" cy="66" rx="94" ry="38" fill="#fff" stroke="#1F3B2D" stroke-width="2"/><ellipse cx="100" cy="64" rx="62" ry="24" fill="none" stroke="#e7e1d4" stroke-width="2"/></symbol>'
 f'<symbol id="steak" viewBox="0 0 200 110"><use href="#plate"/><path d="{blob(92,60,46,18,10,.1,3)}" fill="url(#gSteak)"/>' + "".join(f'<path d="M{70+i*14} 50l10 18" stroke="#2a0e08" stroke-width="3" opacity=".5"/>' for i in range(4)) + '<path d="M128 58q20-10 30 4" stroke="#6E9A4E" stroke-width="6" stroke-linecap="round" fill="none"/><circle cx="140" cy="70" r="6" fill="#E9B23A"/></symbol>'
 '<symbol id="pasta" viewBox="0 0 200 110"><use href="#plate"/>' + "".join(f'<path d="M{70+i*6} {50+(i%3)*4}q14 10 28 0t28 0" stroke="#F0D08A" stroke-width="3" fill="none"/>' for i in range(10)) + '<circle cx="90" cy="56" r="6" fill="#C8322B"/><circle cx="114" cy="62" r="6" fill="#C8322B"/><path d="M100 46l6-6 6 6" fill="#6E9A4E"/></symbol>'
 '<symbol id="pate" viewBox="0 0 200 110"><use href="#plate"/><path d="M60 52h60l10 20H70z" fill="#B97D5A" stroke="#6b3e22" stroke-width="2"/><path d="M60 52l10 20" stroke="#6b3e22" stroke-width="2"/><circle cx="84" cy="62" r="3" fill="#6E9A4E"/><circle cx="100" cy="60" r="3" fill="#6E9A4E"/><path d="M138 50q10 10 0 22M148 50q10 10 0 22" stroke="#C8322B" stroke-width="5" fill="none"/></symbol>'
 '<symbol id="glass" viewBox="0 0 60 120"><path d="M8 6h44q0 50-22 56Q8 56 8 6z" fill="#fff" fill-opacity=".35" stroke="#1F3B2D" stroke-width="2"/><path d="M30 62v44M14 112h32" stroke="#1F3B2D" stroke-width="3"/></symbol>'
 '<symbol id="bottle" viewBox="0 0 50 160"><path d="M18 0h14v40q14 10 14 30v86H4V70q0-20 14-30z" fill="#20372A" stroke="#0f1d15" stroke-width="2"/><rect x="8" y="90" width="34" height="40" fill="#F6F1E7"/><path d="M14 104h22M14 114h16" stroke="#7A1F2B" stroke-width="3"/></symbol>'
)

def glass(x, y, w, col, id_=""):
    i = f' id="{id_}"' if id_ else ""
    return f'<g transform="translate({x} {y})"><path{i} d="M{w*.15:.0f} {w*.6:.0f}h{w*.7:.0f}q-2 {w*.4:.0f}-{w*.35:.0f} {w*.42:.0f}q-{w*.33:.0f}-{w*.02:.0f}-{w*.35:.0f}-{w*.42:.0f}z" fill="{col}"/><use href="#glass" width="{w}" height="{w*2}"/></g>'

hero = ('<svg class="hero-ill" viewBox="0 0 360 270" role="img" aria-label="テーブルに置いた肉料理の皿と赤ワインのグラスとボトルのイメージイラスト"><rect x="0" y="0" width="360" height="270" fill="#F6F1E7"/>'
        + "".join(f'<rect x="{x}" y="0" width="30" height="170" fill="#1F3B2D" opacity=".9"/>' for x in range(0, 360, 60)) +
        '<g filter="url(#rough)"><rect x="0" y="170" width="360" height="100" fill="#EFE6D4"/><path d="M0 170h360" stroke="#1F3B2D" stroke-width="3"/>'
        '<use href="#steak" x="40" y="150" width="220" height="121"/>' + glass(250, 100, 60, "#7A1F2B") + '<use href="#bottle" x="300" y="70" width="44" height="140"/>'
        '</g></svg>')

def dish(label, sym):
    return f'<svg viewBox="0 0 200 110" role="img" aria-label="{label}のイメージイラスト"><g filter="url(#rough)"><use href="#{sym}"/></g></svg>'

PAIR = [("pate", "前菜の盛り合わせ", "泡（スパークリング）", "#F2E2A8", "すっきりした泡で、まず乾杯。パテの脂を軽くしてくれます。"),
        ("pasta", "トマトのパスタ", "軽めの赤", "#B84A4A", "トマトの酸味には、渋みのやさしい赤を。"),
        ("fish", "白身魚のポワレ", "白（辛口）", "#EDE3A0", "バターのソースには、香りのいい辛口の白を。"),
        ("steak", "牛ほほ肉の赤ワイン煮", "しっかりした赤", "#6B1522", "煮込みのコクに、重めの赤を合わせて。")]
pair = sec("pair", "pair", h2("今夜の一皿に、<br>合うワインは。", "料理を選ぶと、合わせたいワインのタイプが出ます。") +
  '<div class="pg"><div class="pbtn">' + "".join(f'<button type="button" aria-pressed="{"true" if i==3 else "false"}" data-w="{w}" data-c="{c}" data-d="{d}">{n}</button>' for i, (k, n, w, c, d) in enumerate(PAIR)) + '</div>'
  '<div class="pout"><svg viewBox="0 0 120 200" aria-hidden="true">' + glass(10, 10, 100, "#6B1522", "wine") + '</svg><div><b id="pw">しっかりした赤</b><p id="pd">煮込みのコクに、重めの赤を合わせて。</p><p class="pp">グラス 800円〜　ボトル 4,500円〜</p></div></div></div>'
  '<p class="note">組み合わせは一般的な目安です。その日のワインはスタッフにお尋ねください。</p>')

C = dict(main="#1F3B2D", main2="#2A4B3A", paper="#F6F1E7", wood="#EFE6D4", acc="#7A1F2B", ink="#1B2A22", gold="#E9B23A", line="#ddd3bf", on="#F6F1E7", sub="#5b6359")
G = dict(
 place=place, title_genre="ビストロ・ワイン", description="金沢・片町の「Bistro Mimosa」。季節の前菜と煮込み料理、グラスワインを気軽に。土日はランチも。",
 fonts_href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;1,600&family=Shippori+Mincho+B1:wght@500;700&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap",
 font_head='"Shippori Mincho B1",serif', font_body='"Zen Kaku Gothic New",sans-serif', font_name='"Cormorant Garamond",serif', name_weight=600, colors=C, radius="2px",
 tex=dict(paper=noise(.5,.45,.35,.05,".8",4), wood=noise(.5,.45,.35,.07,".8",6), main=stripes("#fff", .03, 16), alt=noise(.5,.45,.35,.05,".8",4)),
 defs=defs, area_line="金沢・片町　ワインと煮込みのビストロ", name_small="Bistro", name_big="Mimosa",
 catch="グラスワインを一杯と、<br>季節の前菜をひと皿から。", hero=hero, btn2=("#reserve", "席を予約する"),
 nav=[("#menu", "Menu", "menu"), ("#pair", "ワイン", "talk"), ("#reserve", "ご予約", "cal"), ("#access", "Access", "pin")],
 share_title="Bistro Mimosa（金沢のビストロ）", schema="Restaurant",
 sections=[
  scene("どんな時間に<br>しますか。", "平日のお昼ごはんから、ご予約の会食まで。", [("一杯だけ", "カウンターで<br>グラスワイン", "#pair", ICONS["talk"]), ("ふたりで", "アラカルトを<br>シェア", "#menu", ICONS["menu"]), ("記念日に", "コースと<br>デザート", "#menu", ICONS["first"]), ("お昼に", "平日の<br>ランチ", "#menu", ICONS["seat"])], style="tile"),
  menu_cards("Menu", "前菜からメインまで、取り分けやすい量でお出しします。", [
    ("パテ・ド・カンパーニュ", "1,100円", "人気", "豚肉とレバーの田舎風パテ。ピクルスを添えて", dish("パテ", "pate")),
    ("季節のパスタ", "1,600円", None, "いまは旬の野菜とトマトで", dish("パスタ", "pasta")),
    ("牛ほほ肉の赤ワイン煮", "2,900円", "看板", "赤ワインでじっくり。じゃがいものピュレと", dish("牛ほほ肉の赤ワイン煮", "steak"))],
    [("ランチパスタ", "800円"), ("ランチのデザート（各）", "200円"), ("ランチのグラスワイン", "200円"), ("記念日のデザートプレート", "＋800円")]),
  pair,
  work("季節を、<br>ひと皿に。", f'<svg viewBox="0 0 340 200" role="img" aria-label="厨房のまな板とワインボトルのイメージイラスト"><rect width="340" height="200" fill="#EFE6D4"/><g filter="url(#rough)"><rect x="20" y="110" width="300" height="70" fill="#C9A06A"/><use href="#pate" x="30" y="60" width="180" height="99"/><use href="#bottle" x="240" y="20" width="40" height="128"/><use href="#bottle" x="280" y="30" width="36" height="115"/></g></svg>',
       [("選ぶ", "野菜は近くの農家さんから、魚は朝の市場から。"), ("煮込む", "煮込み料理は前の日から仕込みます。"), ("合わせる", "ワインは料理に合わせて、グラスで12種類。")], "内容は、お店の実際のやり方に合わせて書き直します。"),
  greeting("ごあいさつ", ["フランスの街角にあるような、", "気軽に寄れるビストロを目指しています。", "ワインに詳しくなくても大丈夫。", "好みを聞いて、一杯お選びします。"], "シェフ", "Mimosa", None, vertical=False),
  space("席のご案内", '<svg viewBox="0 0 340 210" role="img" aria-label="店内の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#1F3B2D" stroke-width="2"><rect x="8" y="8" width="324" height="180"/><path d="M30 30h150v30" stroke-width="8" stroke="#C9A06A"/><path d="M250 188v-14h50v14" stroke="#7A1F2B"/></g><path d="M40 76h130" stroke="#1F3B2D" stroke-width="16" stroke-linecap="round" stroke-dasharray="0 26"/><path d="M40 76h130" stroke="#fff" stroke-width="12" stroke-linecap="round" stroke-dasharray="0 26"/>'
        + "".join(f'<circle cx="{x}" cy="{y}" r="18" fill="#EFE6D4" stroke="#1F3B2D" stroke-width="2"/>' for x, y in [(230,50),(290,50),(230,110),(290,110),(60,140),(130,140)]) +
        '<g font-family="Zen Kaku Gothic New,sans-serif" font-size="12" fill="#1F3B2D"><text x="105" y="104" text-anchor="middle">カウンター 6席</text><text x="260" y="148" text-anchor="middle">テーブル 2名×4</text><text x="95" y="178" text-anchor="middle">テーブル 4名×2</text><text x="275" y="166" text-anchor="middle" fill="#7A1F2B">入口</text></g></svg>',
        [("カウンター", "6席。おひとりでもどうぞ。"), ("テーブル", "2名様×4卓、4名様×2卓。"), ("貸切", "20名様までご相談ください。")]),
  review(place, ["ワインを選んでくれる", "前菜がおいしい", "記念日にも"]),
  reserve("席のご予約", line_text="おすすめワインや、季節のメニューをお知らせ。"),
  news([("12月01日", "年末のご予約を承ります。"), ("11月20日", "ジビエの煮込みを始めました。"), ("11月01日", "平日のランチを営業しています。")], "店休日（毎週月曜）"),
  faq([("定休日はいつですか？", "毎週月曜日です。"), ("ひとりでも入れますか？", "はい、カウンター席がございます。"), ("ワインに詳しくなくても大丈夫ですか？", "はい、好みを伺ってお選びします。"),
       ("記念日のデザートプレートは頼めますか？", "前日までにご予約ください。"), ("苦手な食材は変えてもらえますか？", None), ("子ども連れでも大丈夫ですか？", None), ("カードや電子マネーは使えますか？", None)]),
  access(place, "都営三田線 志村三丁目駅から歩いて約8分", "%E5%BF%97%E6%9D%91%E4%B8%89%E4%B8%81%E7%9B%AE%E9%A7%85", title="Access"),
 ],
 css="""
.fv h1 .nm{font-size:clamp(80px,21vw,170px);font-style:italic;letter-spacing:0;line-height:.9;color:#E9B23A}
.fv h1 small{font-family:"Cormorant Garamond",serif;letter-spacing:.4em;font-size:22px}
h2{letter-spacing:.08em}
.tile a{border-radius:2px}
.pair{background:var(--paper)}
.pg{display:grid;gap:16px;margin-top:22px}
.pbtn{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.pbtn button{min-height:56px;border:1px solid #1F3B2D;background:#fff;font:inherit;font-weight:700;cursor:pointer;padding:6px}
.pbtn button[aria-pressed="true"]{background:#1F3B2D;color:#F6F1E7}
.pout{display:grid;grid-template-columns:110px 1fr;gap:14px;align-items:center;background:#fff;border:1px solid #ddd3bf;padding:14px}
.pout svg{width:100%}
#wine{transition:fill .5s}
.pout b{font-family:"Shippori Mincho B1",serif;font-size:22px;color:#7A1F2B}
.pp{font-size:13px;color:#5b6359;margin-top:6px}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.mcard{border-radius:2px}
.aisatsu{background:#1B2A22!important}
.rep{background:#7A1F2B!important}
@media(min-width:760px){.pg{grid-template-columns:1fr 1fr;align-items:center}}
.s-sc em{background:var(--s-paper);color:#6b4a14!important;padding:3px 10px;border-radius:2px;font-weight:700;opacity:1!important}
.dark .s-sc em{background:rgba(20,10,10,.78);color:#f3d99a!important}
""",
 js="""(function(){const bs=[...document.querySelectorAll(".pbtn button")],w=document.getElementById("wine");bs.forEach(b=>b.onclick=()=>{bs.forEach(x=>x.setAttribute("aria-pressed",x===b));w.setAttribute("fill",b.dataset.c);document.getElementById("pw").textContent=b.dataset.w;document.getElementById("pd").textContent=b.dataset.d})})();""",
)


from sora_conf import apply_sora
apply_sora(globals(), "bistro")

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 kanban={"title": "まずは、この3つを。", "lead": "仕込みに時間をかけた、ビストロの定番です。",
         "items": [("牛ほほ肉の赤ワイン煮", "2,900円", "赤ワインでじっくり煮込みます。じゃがいものピュレと一緒に。", PX(17749744, 900, 900), "料理のイメージ写真"),
                   ("パテ・ド・カンパーニュ", "1,100円", "豚肉とレバーの田舎風パテ。ピクルスを添えて。", PX(590477, 900, 900), "料理のイメージ写真"),
                   ("季節のパスタ", "1,600円", "いまは旬の野菜とトマトで。季節で中身が変わります。", PX(5710181, 900, 900), "料理のイメージ写真")],
         "more": ("#menu", "メニューをすべて見る")},
 story={"title": "牛ほほ肉は、<br>四つの場面で味わいます。", "lead": "ひと皿の中で、赤ワインの味が少しずつ変わります。",
        "src": PX(16167168, 900, 1100), "alt": "料理のイメージ写真",
        "steps": [("起", "まずは香り。赤ワインと香味野菜の、深い香りが立ちます。"),
                  ("承", "ほほ肉をひと口。ナイフがすっと入るほど、やわらかく煮えています。"),
                  ("転", "じゃがいものピュレを添えて。やさしい甘みで、ワインのこくがまろやかに。"),
                  ("結", "最後はソースを残らずパンで。一皿の味を、ゆっくり締めくくれます。")]},
 anshin={"title": "ご来店の前に", "lead": "記念日の一皿から、ワインのご相談まで。",
         "tags": ["当日予約OK", "カウンター席あり", "貸切（20名様まで）", "記念日の対応OK", "ワインのご相談OK", "カード可"],
         "rows": [("席数", "カウンター6席・テーブル2名様×4卓、4名様×2卓"), ("個室・貸切", "個室はございません。貸切は20名様までご相談ください。"),
                  ("お支払い", "現金・クレジットカード・電子マネー"), ("キャンセル規定", "当日のキャンセルは、お電話でご連絡ください。"),
                  ("予約の締め切り", "前日の17時まで（当日は空きがあればお電話で承ります）")],
         "notes": ["記念日のご予約は、お祝いの内容をお知らせください。", "ワインは、お好みを伝えていただければ一杯からお選びします。", "貸切のお料理は、人数に合わせてご相談ください。"]},
 people={"title": "料理をつくるのは、<br>この人です。", "lead": "フランスの街角のような、気軽なビストロを目指して。",
         "items": [{"ini": "I", "role": "シェフ", "name": "いしづか", "stats": [("18", "年", "料理の経験"), ("6", "時間", "牛ほほ肉を煮込む時間"), ("12", "年", "ワインを選ぶ仕事")],
                    "quals": ["洋食店・ビストロでの修業", "ソムリエ資格（勉強中）"], "msg": "ワインに詳しくなくても大丈夫です。好みを聞いて、一杯お選びします。"}]},
 updates={"title": "最近の、<br>お店のこと。", "lead": "冬のパスタと、年末のコースのお知らせです。",
          "items": [("12.01", "お知らせ", "年末のご予約を承ります", PX(16167168, 600, 600), "料理のイメージ写真"),
                    ("11.20", "季節の新メニュー", "冬のパスタは、旬のかぶと白菜で仕立てました", PX(5710181, 600, 600), "料理のイメージ写真"),
                    ("11.03", "今日の仕入れ", "朝、牛ほほ肉を仕入れて、赤ワイン煮の仕込みを始めました", PX(590477, 600, 600), "料理のイメージ写真")]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'linen', 'pat': 'gingham', 'alt': 'pinstripe', 'dark': 'velvet', 'darkpat': 'pinstripe', 'glow': '#fff2df', 'op': '.10'}


# =====================================================================
# 店舗固有の差し替え（ここだけ書き換える。上のお手本の中身は削らない）
#   差し替えてよいもの：店名・地域・ジャンル語・マップ/座標・分かっている住所/電話/営業時間
#   差し替えないもの  ：品書き・価格・店主紹介・強み等のサンプル内容（build が「表示例」注記を付ける）
# =====================================================================
G.update(
    area_line="板橋区・坂下（高島平）　イタリアン・フレンチ・ビストロ",      # FVの小さな地域行
    name_small="",                          # 店名を2行にする時の上の行（不要なら "" ）
    name_big="イタリアンNano",                      # 店名（一番目立たせる）
    title_genre="イタリアン（家庭的な小皿イタリアン）",
    description="板橋区・坂下（高島平）のイタリアン（家庭的な小皿イタリアン）「イタリアンNano」のご案内（営業用サンプル）。",
    share_title="イタリアンNano（イタリアン（家庭的な小皿イタリアン））",
)
# お手本の架空店舗の言葉 → この店の言葉（HTML全体を置換。長い語を先に）。名前・地域は build が自動でも置換する
SUBS = [('BISTRO MIMOSA — ITALIAN &amp; FRENCH', 'ITALIAN NANO — HOME-STYLE ITALIAN'), ('BISTRO MIMOSA — ITALIAN & FRENCH', 'ITALIAN NANO — HOME-STYLE ITALIAN'), ('グラスワインを一杯と、<br>季節の前菜をひと皿から。', '小盛りの手作りイタリアンを、<br>気軽にひと皿から。'), ('JR金沢駅からバスで10分・片町バス停から歩いて3分', '都営三田線 志村三丁目駅から歩いて約8分'), ('金沢の野菜とトマトで', '旬の野菜とトマトで'), ('金沢のかぶと白菜で仕立てました', '旬の野菜で仕立てました'), ('毎週月曜日です。', '毎週土曜・日曜です。（営業時間は表をご覧ください）'), ('土日ランチコース', '平日ランチ（パスタ）'), ('2,800円', '800円'), ('土日のランチ', '平日のランチ'), ('カード可', 'QR決済可'), ('現金・クレジットカード・電子マネー', '現金・QRコード決済（クレジットカードは不可）'), ('カウンター6席・テーブル2名様×4卓、4名様×2卓', '全14席・オープンテラスあり'), ('貸切は20名様までご相談ください。', '貸切は20名様までご相談ください（家庭的な小盛りのお料理）。'), ('季節の前菜と煮込み', '家庭的な小盛りのイタリアン')]

SORA["eyebrow"] = "ITALIAN NANO — HOME-STYLE ITALIAN"
SORA["tate"] = "小盛りの、手作りイタリアン。"
