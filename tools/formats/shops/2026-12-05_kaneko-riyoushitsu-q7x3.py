"""実店舗デモ：demo-lp/2026-12-05/kaneko-riyoushitsu-q7x3（お手本 genres/barber.py の全コピーから作成）
お手本の構造・全セクション・機能は削らない。書き換えるのは末尾の「店舗固有の差し替え」ブロックだけ。
トップ画像・メニュー写真など：お手本の img/ と同じ枚数・配置が自動でコピーされる（ジャンルに合う画像）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "beauty-barber", "理容室・バーバー", "美容院", 20
RESEARCH = ["OR BARBER（楽天ビューティ）", "OAZO BARBER（ホットペッパー）", "The BARBER High Grooming（秩父）", "EPAZABU BARBER", "Solis Barber（札幌）", "THE BARBER 渋谷",
            "Men's salon Mr.BABY", "Barber House Lavie 阿佐ヶ谷", "ラフカッターズ 立川"]

import json, pathlib
OUT = "demo-lp/2026-12-05/kaneko-riyoushitsu-q7x3"
TEMPLATE = "barber"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="3"/><feDisplacementMap in="SourceGraphic" scale="1.2"/></filter>'
 '<pattern id="poleP" width="40" height="40" patternUnits="userSpaceOnUse" patternTransform="rotate(30)"><rect width="40" height="40" fill="#fff"/><rect width="13" height="40" fill="#B3262D"/><rect x="20" width="13" height="40" fill="#1F3A68"/></pattern>'
 '<symbol id="pole" viewBox="0 0 60 220"><rect x="20" y="0" width="20" height="12" rx="4" fill="#C9CED3" stroke="#1d1d1d" stroke-width="2"/><rect x="12" y="10" width="36" height="190" rx="18" fill="url(#poleP)" stroke="#1d1d1d" stroke-width="2"/><rect x="20" y="198" width="20" height="16" rx="4" fill="#C9CED3" stroke="#1d1d1d" stroke-width="2"/></symbol>'
 '<symbol id="bchair" viewBox="0 0 200 200"><rect x="50" y="10" width="100" height="90" rx="16" fill="#5A2A1E" stroke="#1d1d1d" stroke-width="3"/><rect x="40" y="96" width="120" height="30" rx="10" fill="#6E3424" stroke="#1d1d1d" stroke-width="3"/>'
 '<rect x="26" y="80" width="18" height="50" rx="8" fill="#C9CED3" stroke="#1d1d1d" stroke-width="2"/><rect x="156" y="80" width="18" height="50" rx="8" fill="#C9CED3" stroke="#1d1d1d" stroke-width="2"/><rect x="90" y="126" width="20" height="44" fill="#C9CED3" stroke="#1d1d1d" stroke-width="2"/><ellipse cx="100" cy="178" rx="56" ry="10" fill="#C9CED3" stroke="#1d1d1d" stroke-width="2"/></symbol>'
 '<symbol id="razor" viewBox="0 0 160 40"><rect x="4" y="12" width="80" height="16" rx="3" fill="#E6EAED" stroke="#1d1d1d" stroke-width="2"/><path d="M84 18l70-6v14l-70-4z" fill="#1d1d1d"/><circle cx="84" cy="20" r="4" fill="#C9A24A"/></symbol>'
 '<symbol id="brush" viewBox="0 0 60 100"><path d="M10 40q20-50 40 0z" fill="#F3EEE4" stroke="#1d1d1d" stroke-width="2"/><rect x="18" y="40" width="24" height="54" rx="8" fill="#5A2A1E" stroke="#1d1d1d" stroke-width="2"/></symbol>'
)

hero = ('<svg class="hero-ill" viewBox="0 0 360 270" role="img" aria-label="サインポールと理容椅子、かみそりとシェービングブラシのイメージイラスト"><rect width="360" height="270" fill="#E9E4DA"/>'
        '<rect x="70" y="20" width="220" height="150" rx="6" fill="#CFD8DC" stroke="#1d1d1d" stroke-width="3"/><path d="M110 40l60 100M150 30l60 110" stroke="#fff" stroke-width="10" opacity=".5"/><g filter="url(#rough)">'
        '<use href="#pole" x="10" y="20" width="60" height="220" class="spin"/><use href="#bchair" x="90" y="80" width="190" height="190"/><use href="#razor" x="250" y="190" width="110" height="28"/><use href="#brush" x="300" y="120" width="50" height="84"/>'
        '<rect x="0" y="250" width="360" height="20" fill="#1d1d1d"/></g></svg>')

OPT = [("cut", "カット（シャンプー込み）", 3800, 40, True), ("shave", "顔そり", 1200, 20, True), ("mayu", "眉カット", 500, 10, False), ("spa", "ヘッドスパ", 1500, 15, False), ("gray", "白髪ぼかし", 2500, 30, False)]
combo = sec("combo", "combo", h2("メニューを、<br>組み合わせる。", "やりたいものを選ぶと、合計と、だいたいの時間が出ます。") +
  '<div class="cb"><div class="cbo">' + "".join(f'<label><input type="checkbox" value="{p}" data-t="{t}" data-n="{n}"{" checked" if on else ""}><span><b>{n}</b><em>{p:,}円・{t}分</em></span></label>' for k, n, p, t, on in OPT) + '</div>'
  '<div class="cbr" aria-live="polite"><p>合計</p><p class="cbt"><b id="cbt">5,000</b>円</p><p id="cbm" class="cbm"></p><p class="cap">料金は表示例です。学生・お子様の料金もご契約時に記入します。</p></div></div>')

C = dict(main="#1F3A68", main2="#28487A", paper="#F4F1EA", wood="#E9E4DA", acc="#B3262D", ink="#1d1d1d", gold="#C9A24A", line="#d8d2c4", on="#F4F1EA", sub="#5a5a5a")
G = dict(
 place=place, title_genre="理容室・顔そり", description="仙台・一番町の理容室「BARBER 三好」。カットと顔そり、眉カットまで。平日は朝9時から夜8時まで。",
 fonts_href="https://fonts.googleapis.com/css2?family=Oswald:wght@600&family=Zen+Kaku+Gothic+New:wght@400;500;700;900&display=swap",
 font_head='"Zen Kaku Gothic New",sans-serif', font_body='"Zen Kaku Gothic New",sans-serif', font_name='"Oswald","Zen Kaku Gothic New",sans-serif', name_weight=600, colors=C, radius="3px", rv_menu=True,
 tex=dict(paper="none", wood=stripes("#1F3A68", .04, 12), main=stripes("#fff", .04, 16), alt="none"),
 defs=defs, ticker=["平日 朝9時から夜8時まで", "当日のご予約もお電話でどうぞ（表示例）"],
 area_line="仙台・一番町　創業五十年の理容室", name_html='<small>BARBER</small><span class="nm">三好</span>',
 catch="カットと顔そりで、<br>月曜の朝をさっぱりと。", hero=hero, btn2=("#reserve", "ネットで予約する"), fixed2=("#reserve", "予約"),
 nav=[("#menu", "料金", "menu"), ("#combo", "組み合わせ", "seat"), ("#reserve", "ご予約", "cal"), ("#access", "アクセス", "pin")],
 share_title="BARBER 三好（仙台の理容室）", schema="BarberShop",
 sections=[
  scene("今日は、<br>どうしますか。", "", [("いつもの", "カットと<br>顔そり", "#menu", ICONS["seat"]), ("仕事前に", "朝9時から<br>平日", "#access", ICONS["first"]), ("白髪が", "ぼかし<br>カラー", "#menu", ICONS["menu"]), ("お子様", "キッズ<br>カット", "#menu", ICONS["house"])], style="tile"),
  price_table("料金", "すべて税込です。", [("カット", [("カット（シャンプー・顔そり込み）", "60分", "5,000円"), ("カットのみ", "40分", "3,800円"), ("学生カット", "40分", "3,000円"), ("キッズカット（小学生まで）", "30分", "2,500円")]),
    ("身だしなみ", [("顔そり", "20分", "1,200円"), ("眉カット", "10分", "500円"), ("ヘッドスパ", "15分", "1,500円"), ("白髪ぼかし", "30分", "2,500円")])]),
  combo,
  work("仕上げは、<br>かみそりで。", '<svg viewBox="0 0 340 200" role="img" aria-label="かみそりとシェービングブラシと蒸しタオルのイメージイラスト"><rect width="340" height="200" fill="#E9E4DA"/><g filter="url(#rough)"><rect x="30" y="110" width="280" height="70" rx="10" fill="#fff" stroke="#1d1d1d" stroke-width="2"/>' + "".join(f'<path d="M{50+i*50} 120q20 30 0 50" stroke="#d8d2c4" stroke-width="10" fill="none"/>' for i in range(5)) + '<use href="#razor" x="40" y="40" width="200" height="50"/><use href="#brush" x="250" y="20" width="60" height="100"/></g><g class="steam" fill="none" stroke="#9aa" stroke-width="3"><path d="M120 110q-8-12 0-24"/><path d="M180 110q-8-12 0-24"/></g></svg>',
       [("切る", "仕事や暮らしに合わせて、朝の手入れが楽な長さに。"), ("剃る", "蒸しタオルで温めてから、かみそりで丁寧に。"), ("整える", "眉と襟足まで整えて、仕上げます。")]),
  greeting("ごあいさつ", ["父の代から五十年、この通りで鋏を握っています。", "いつもの髪型を、いつも通りに。", "それがいちばんむずかしくて、大事な仕事だと思っています。"], "二代目", "三好", None, vertical=False),
  space("店内のご案内", '<svg viewBox="0 0 340 200" role="img" aria-label="店内の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#1d1d1d" stroke-width="2"><rect x="8" y="8" width="324" height="170"/><path d="M30 28h220" stroke-width="6" stroke="#CFD8DC"/><rect x="260" y="28" width="56" height="60" fill="#E9E4DA"/><path d="M40 178v-12h50v12" stroke="#B3262D"/></g>'
        + "".join(f'<rect x="{x}" y="44" width="34" height="34" rx="6" fill="#5A2A1E"/>' for x in (40, 110, 180)) + '<rect x="40" y="120" width="120" height="30" fill="#fff" stroke="#1d1d1d"/>'
        '<g font-family="Zen Kaku Gothic New,sans-serif" font-size="12" fill="#1d1d1d"><text x="125" y="100" text-anchor="middle">理容椅子 3台</text><text x="288" y="62" text-anchor="middle">半個室</text><text x="100" y="140" text-anchor="middle">待合</text><text x="65" y="158" fill="#B3262D" text-anchor="middle">入口</text></g></svg>',
        [("理容椅子", "3台。"), ("半個室", "1台。人目が気になる方に。"), ("駐車場", "店の前に2台。")]),
  review(place, ["顔そりが丁寧", "髪型の提案", "朝から通える"]),
  reserve("ネット予約", "日にち・メニュー・時間を選ぶだけ。", mode="menu", menus=["カット＋顔そり", "カットのみ", "顔そりのみ", "白髪ぼかし"], line_text="空いている時間や、臨時休業をお知らせ。"),
  news([("12月01日", "年末は大変混み合います。早めのご予約を。"), ("11月15日", "冬季限定の温かいヘッドスパを始めました。"), ("11月01日", "年末年始の営業日のご案内。")], "店休日（毎週月曜）"),
  faq([("予約なしでも行けますか？", "空いていればご案内します。お電話いただくと待ち時間をお伝えできます。"), ("顔そりだけでも頼めますか？", "はい、顔そりのみも承ります。"), ("子どものカットもできますか？", "はい、小学生までのキッズカットがあります。"),
       ("女性も顔そりを頼めますか？", None), ("駐車場はありますか？", "店の前に2台あります。"), ("カードや電子マネーは使えますか？", None)]),
  access(place, "地下鉄 広瀬通駅から歩いて4分", "%E5%BA%83%E7%80%AC%E9%80%9A%E9%A7%85"),
 ],
 css="""
.fv h1 .nm{font-size:clamp(84px,26vw,170px);letter-spacing:.06em}
.fv h1 small{font-family:"Oswald",sans-serif;font-size:30px;letter-spacing:.4em}
.spin{animation:none}
h2{font-weight:900}
.tile a{border-radius:3px;border-top:6px solid #B3262D}
.combo{background:var(--paper)}
.cb{display:grid;gap:14px;margin-top:20px}
.cbo{display:grid;gap:8px}
.cbo input{position:absolute;opacity:0}
.cbo span{display:flex;justify-content:space-between;gap:8px;align-items:center;background:#fff;border:2px solid #d8d2c4;padding:12px 14px;cursor:pointer}
.cbo span::before{content:"";width:20px;height:20px;border:2px solid #1F3A68;flex:0 0 auto}
.cbo b{flex:1}.cbo em{font-style:normal;font-size:14px;color:#5a5a5a}
.cbo input:checked+span{border-color:#1F3A68;background:#eef2f8}
.cbo input:checked+span::before{background:#1F3A68;box-shadow:inset 0 0 0 3px #fff}
.cbo input:focus-visible+span{outline:3px solid #B3262D}
.cbr{background:#1F3A68;color:#F4F1EA;padding:18px}
.cbt b{font-family:"Oswald",sans-serif;font-size:54px;color:#C9A24A;margin-right:4px}
.cbm{font-size:14px}
.cbr .cap{color:#d8dde8}
.aisatsu{background:#1d1d1d!important}
.rep{background:#B3262D!important}
@media(min-width:760px){.cb{grid-template-columns:1.2fr 1fr;align-items:start}}
""",
 js="""(function(){const o=document.querySelector(".cbo");function upd(){const c=[...o.querySelectorAll("input:checked")];const p=c.reduce((a,x)=>a+ +x.value,0),t=c.reduce((a,x)=>a+ +x.dataset.t,0);
document.getElementById("cbt").textContent=p.toLocaleString();document.getElementById("cbm").textContent=c.length?`${c.map(x=>x.dataset.n.replace(/（.*）/,"")).join("・")}　だいたい${t}分`:"メニューを選んでください"}
o.addEventListener("change",upd);upd();})();""",
)


import sora_conf
sora_conf.CONF["barber"] = dict(sora_conf.CONF["barber"], eyebrow="KANEKO RIYOU — CUT & SHAVE")
from sora_conf import apply_sora
apply_sora(globals(), "barber")

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 anshin={"title": "ご来店の前に", "lead": "はじめての方も、気軽にどうぞ。",
         "tags": ["当日受付OK", "指名OK", "半個室あり", "2回目以降の特典あり", "駐車場2台", "カード・電子マネー可"],
         "rows": [("席数", "理容椅子3台・半個室1台"), ("お支払い", "現金・クレジットカード・交通系IC・QR決済"), ("キャンセル", "前日までにお電話で"), ("当日のご予約", "空きがあればお電話で承ります")]},
 updates={"title": "最近の、<br>お店のこと。", "lead": "ブログとInstagramの投稿を並べています。",
          "items": [("12.01", "スタイル", "年末に向けた、さっぱりしたサイドの作り方", PX(30911662, 600, 600), "理容室の店内のイメージ写真"),
                    ("11.20", "ブログ", "顔そりのあとに、乾燥が気になる方へ", PX(3654937, 600, 600), "顔そりのイメージ写真"),
                    ("11.01", "お知らせ", "年末年始の営業日について", PX(13138476, 600, 600), "店内のイメージ写真")]},
 people={"title": "担当するのは、<br>この人です。", "lead": "いつもの髪型を、いつも通りに。経験を数字でお伝えします。",
         "items": [{"ini": "M", "role": "二代目・理容師", "name": "みよし", "stats": [("35", "年", "理容師歴"), ("8", "千人", "担当したお客様"), ("50", "年", "お店の歴史")],
                    "quals": ["理容師免許"], "msg": "顔そりは、蒸しタオルで温めてから丁寧に行います。"}]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'concrete', 'pat': 'diag', 'alt': 'none', 'dark': 'leather', 'darkpat': 'pinstripe', 'glow': '#ffffff', 'op': '.05'}


# =====================================================================
# 店舗固有の差し替え（ここだけ書き換える。上のお手本の中身は削らない）
#   差し替えてよいもの：店名・地域・ジャンル語・マップ/座標・分かっている住所/電話/営業時間
#   差し替えないもの  ：品書き・価格・店主紹介・強み等のサンプル内容（build が「表示例」注記を付ける）
# =====================================================================
G.update(
    area_line="板橋区・高島平　理容室",
    name_small="",
    name_big="金子理容室",
    name_html='<span class="nm">金子理容室</span>',
    title_genre="理容室・バーバー",
    description="東京都板橋区高島平の理容室「金子理容室」のご案内（営業用サンプル）。",
    share_title="金子理容室（板橋区の理容室）",
)
SUBS = [("地下鉄 広瀬通駅から歩いて4分","お店までの道順は、お電話でもご案内します"),("%E5%BA%83%E7%80%AC%E9%80%9A%E9%A7%85","%E3%80%92175-0082%20%E6%9D%B1%E4%BA%AC%E9%83%BD%E6%9D%BF%E6%A9%8B%E5%8C%BA%E9%AB%98%E5%B3%B6%E5%B9%B39%E4%B8%81%E7%9B%AE5-14%20%E9%87%91%E5%AD%90%E7%90%86%E5%AE%B9%E5%AE%A4"),("BARBER MIYOSHI","KANEKO RIYOU"),("MIYOSHI","KANEKO")]
