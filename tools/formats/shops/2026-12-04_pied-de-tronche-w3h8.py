"""実店舗デモ：demo-lp/2026-12-04/pied-de-tronche-w3h8（お手本 genres/bakery.py の全コピーから作成）
お手本の構造・全セクション・機能は削らない。書き換えるのは末尾の「店舗固有の差し替え」ブロックだけ。
トップ画像・メニュー写真など：お手本の img/ と同じ枚数・配置が自動でコピーされる（ジャンルに合う画像）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "food-bakery", "パン・洋菓子・和菓子", "飲食店", 80
RESEARCH = ["パン アンコール（静岡新聞）", "スマイリングベーカリー にこにこ（取り置き予約）", "静岡の町のパン屋（静岡新聞）", "Wixのカフェ・ベーカリーテンプレート", "カフェ・焼き菓子の調査（food-cafe と共通）"]

import json, pathlib
OUT = "demo-lp/2026-12-04/pied-de-tronche-w3h8"
TEMPLATE = "bakery"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="8"/><feDisplacementMap in="SourceGraphic" scale="1.5"/></filter>'
 '<linearGradient id="gCrust" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#D8913E"/><stop offset="1" stop-color="#A55F22"/></linearGradient>'
 '<linearGradient id="gCroi" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E7A54C"/><stop offset="1" stop-color="#B66A26"/></linearGradient>'
 '<symbol id="shoku" viewBox="0 0 160 120"><path d="M20 110V54q0-40 30-40h60q30 0 30 40v56z" fill="url(#gCrust)" stroke="#4A2E1E" stroke-width="3"/><path d="M36 50q0-24 22-24M76 50q0-24 22-24" stroke="#F2C98A" stroke-width="4" fill="none" opacity=".6"/><path d="M20 110h120" stroke="#4A2E1E" stroke-width="3"/></symbol>'
 '<symbol id="croi" viewBox="0 0 160 100"><path d="M10 70Q40 20 80 20t70 50q-20 10-30 0-10-30-40-30t-40 30q-10 10-30 0z" fill="url(#gCroi)" stroke="#4A2E1E" stroke-width="3"/>' + "".join(f'<path d="M{x} {y}q6 14 0 30" stroke="#8A4A1A" stroke-width="2" fill="none"/>' for x, y in [(50,34),(66,26),(82,24),(98,26),(114,34)]) + '</symbol>'
 '<symbol id="shio" viewBox="0 0 160 100"><path d="' + blob(80, 56, 64, 30, 12, .05, 3) + '" fill="url(#gCroi)" stroke="#4A2E1E" stroke-width="3"/>' + "".join(f'<path d="M{40+i*20} 36q10 20 4 40" stroke="#8A4A1A" stroke-width="2" fill="none"/>' for i in range(5)) + "".join(f'<rect x="{x}" y="{y}" width="3" height="3" fill="#fff"/>' for x, y in [(60,40),(84,36),(104,44),(74,52),(96,30)]) + '</symbol>'
 '<symbol id="anpan" viewBox="0 0 160 100"><ellipse cx="80" cy="62" rx="62" ry="32" fill="url(#gCrust)" stroke="#4A2E1E" stroke-width="3"/><ellipse cx="66" cy="48" rx="18" ry="6" fill="#fff" opacity=".25"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="1.6" fill="#2a1a10"/>' for x, y in [(76,40),(82,38),(88,42),(80,44),(86,36)]) + '</symbol>'
 '<symbol id="kago" viewBox="0 0 300 140"><path d="M10 50h280l-24 84H34z" fill="#C9A06A" stroke="#4A2E1E" stroke-width="3"/>' + "".join(f'<path d="M{20+i*20} 54l{(-1)**i*8} 76" stroke="#8A6A3E" stroke-width="2"/>' for i in range(14)) + '<path d="M10 50h280" stroke="#4A2E1E" stroke-width="5"/></symbol>'
 '<symbol id="oven" viewBox="0 0 200 160"><rect x="10" y="10" width="180" height="140" rx="10" fill="#3A3A3A" stroke="#1d1d1d" stroke-width="3"/><rect x="26" y="36" width="148" height="70" rx="6" fill="#F2A34A"/><rect x="26" y="36" width="148" height="70" rx="6" fill="none" stroke="#1d1d1d" stroke-width="3"/>'
 '<path d="M30 92h140" stroke="#8A4A1A" stroke-width="3"/><rect x="40" y="16" width="16" height="10" rx="3" fill="#bbb"/><rect x="64" y="16" width="16" height="10" rx="3" fill="#bbb"/><rect x="26" y="118" width="148" height="10" rx="5" fill="#bbb"/></symbol>'
)

def ill(label, sym, vb="0 0 160 100"):
    return f'<svg viewBox="{vb}" role="img" aria-label="{label}のイメージイラスト"><g filter="url(#rough)"><use href="#{sym}"/></g></svg>'

hero = ('<svg class="hero-ill" viewBox="0 0 360 270" role="img" aria-label="かごに入った焼きたての食パン・クロワッサン・塩パンのイメージイラスト"><circle cx="180" cy="120" r="112" fill="#F7D07A"/>'
        + "".join(f'<path d="M180 120L{180+150*__import__("math").cos(a*0.5236):.0f} {120+150*__import__("math").sin(a*0.5236):.0f}" stroke="#fff" stroke-width="10" opacity=".25"/>' for a in range(12)) +
        '<g filter="url(#rough)"><use href="#shoku" x="90" y="40" width="150" height="112"/><use href="#croi" x="20" y="110" width="150" height="94"/><use href="#shio" x="190" y="110" width="140" height="88"/><use href="#anpan" x="110" y="130" width="130" height="81"/>'
        '<use href="#kago" x="20" y="150" width="320" height="120"/></g><g class="steam" fill="none" stroke="#fff" stroke-width="3"><path d="M150 40q-8-12 0-24t0-24"/><path d="M180 36q-8-12 0-24t0-24"/></g></svg>')

YAKI = [("7:30", "食パン（角・山）", "shoku"), ("8:00", "クロワッサン", "croi"), ("9:00", "塩パン", "shio"), ("10:30", "あんぱん・クリームパン", "anpan"), ("11:30", "惣菜パン", "croi"), ("13:00", "塩パン（2回目）", "shio"), ("15:00", "食パン（2回目）", "shoku")]
C = dict(main="#4A2E1E", main2="#5E3C28", paper="#FBF6EC", wood="#F1E4C8", acc="#C2542D", ink="#3A2418", gold="#F7D07A", line="#e3d4b5", on="#FBF6EC", sub="#6e5b4a")
G = dict(
 place=place, title_genre="パン屋・焼きたて", description="岡崎・康生の「パン工房 むぎのわ」。朝7時半から焼きたて。食パンと塩パンの取り置きもできます。",
 fonts_href="https://fonts.googleapis.com/css2?family=Kiwi+Maru:wght@500&family=Zen+Maru+Gothic:wght@400;500;700;900&display=swap",
 font_head='"Zen Maru Gothic",sans-serif', font_body='"Zen Maru Gothic",sans-serif', font_name='"Kiwi Maru",serif', name_weight=500, colors=C, radius="18px", rv_menu=True,
 tex=dict(paper=dots("#C2542D", .05, 22, 1.4), wood=noise(.5,.4,.25,.08,".7",3), main=dots("#fff", .06, 20, 1.4), alt=stripes("#C2542D", .04, 14)),
 defs=defs, ticker=["朝7時半から焼きたて", "食パンの取り置きは前日まで（表示例）"],
 area_line="岡崎・康生通り　朝7時半から焼きたて", name_small="パン工房", name_big="むぎのわ",
 catch="朝いちばんの食パンから、<br>おやつの時間のあんぱんまで。", hero=hero, btn2=("#menu", "パンを見る"), fixed2=("#reserve", "取り置き"),
 nav=[("#menu", "パン", "menu"), ("#reserve", "取り置き", "bag"), ("#access", "営業時間", "pin")],
 share_title="パン工房 むぎのわ（岡崎のパン屋）", schema="Bakery",
 sections=[
  scene("どんなパンを<br>さがしてますか。", "朝ごはん、お昼、おやつ、手みやげ。", [("朝ごはんに", "食パン<br>クロワッサン", "#menu", ICONS["first"]), ("お昼に", "惣菜パン<br>サンド", "#menu", ICONS["bag"]), ("おやつに", "あんぱん<br>焼き菓子", "#menu", ICONS["talk"]), ("取っておく", "前日までに<br>取り置き", "#reserve", ICONS["cal"])], style="tile"),
  menu_cards("人気のパン", "価格は1個の値段です。", [
    ("むぎのわ食パン", "450円", "看板", "1斤。もちもち。厚切りでトーストに", ill("食パン", "shoku", "0 0 160 120")),
    ("塩パン", "180円", "人気", "外はかりっと、中はバターがじゅわっと", ill("塩パン", "shio")),
    ("クロワッサン", "260円", None, "バターを折り込んで、層をたっぷり", ill("クロワッサン", "croi"))],
    [("あんぱん", "200円"), ("カレーパン", "250円"), ("食パン（2斤）", "880円"), ("焼き菓子", "150円〜")], dark=False),
  work("前の晩から、<br>生地を寝かせて。", ill("パン窯", "oven", "0 0 200 160"), [("こねる", "生地は前の晩にこねて、ひと晩ゆっくり寝かせます。"), ("焼く", "朝4時から窯に火を入れます。"), ("並べる", "焼きたてから順に、棚に並べていきます。")], "内容は、お店の実際のやり方に合わせて書き直します。"),
  greeting("ごあいさつ", ["夫婦ふたりで、小さなパン屋をしています。", "朝いちばんの食パンが焼き上がる時間が、", "いちばん好きな時間です。", "通りがかりに、においにつられて入ってきてください。"], "店主", "むぎのわ", None, vertical=False),
  review(place, ["朝から焼きたて", "食パンが人気", "塩パンは早めに"]),
  flow("buy", "お買いものの流れ", "トングとトレーでお好きなパンを選んでください。", ill("パンのかご", "kago", "0 0 300 140"), "",
       [("トレーにのせる", "棚のパンをトングでトレーへ。"), ("レジで", "袋の大きさや、食パンのスライス（4・6・8枚）をお伝えください。"), ("取り置きのパン", "名前をお伝えいただければ、すぐお渡しします。")]),
  reserve("パンの取り置き", "受け取りの日・パン・時間を選ぶだけ。定休日は選べないようになっています。", mode="menu", menus=["食パン 1斤", "食パン 2斤", "塩パン 6個", "おまかせ詰め合わせ"], line_text="焼き上がりや、売り切れのお知らせ。取り置きもLINEで。"),
  news([("12月01日", "クリスマスのシュトーレンの予約をはじめました。"), ("11月15日", "冬の新作、ほうじ茶あんぱんが出ました。"), ("11月01日", "年末年始の営業日のご案内。")], "店休日（毎週月・火曜）"),
  faq([("定休日はいつですか？", "営業時間は10:00〜18:00です。定休日はお店にご確認ください（表示例）。"), ("取り置きは何日前までですか？", "前日までにご予約ください。"), ("食パンはスライスできますか？", "4枚・6枚・8枚切りにできます。"),
       ("イートインはありますか？", None), ("卵や乳を使わないパンはありますか？", None), ("駐車場はありますか？", None), ("カードや電子マネーは使えますか？", None)]),
  access(place, "所在地：埼玉県蕨市中央4丁目12-22（Googleマップで道順を確認できます）", "%E5%9F%BC%E7%8E%89%E7%9C%8C%E8%95%A8%E5%B8%82%E4%B8%AD%E5%A4%AE4%E4%B8%81%E7%9B%AE12-22"),
 ],
 css="""
.fv h1 .nm{font-size:clamp(64px,18vw,140px);color:#F7D07A;white-space:nowrap;letter-spacing:.04em}
.fv{border-radius:0 0 50% 50% / 0 0 24px 24px}
h2{font-weight:900}
.tile a{border-radius:22px;border:2px solid #4A2E1E;box-shadow:4px 4px 0 #F7D07A}
.yaki{background:var(--wood)}
.ytl{list-style:none;margin-top:22px;position:relative;padding-left:12px}
.ytl::before{content:"";position:absolute;left:52px;top:10px;bottom:10px;width:3px;background:#4A2E1E;opacity:.25}
.ytl li{display:grid;grid-template-columns:52px 60px 1fr auto;gap:10px;align-items:center;padding:8px 0}
.ytl time{font-weight:900;font-size:16px}
@media(max-width:380px){.ytl li{grid-template-columns:50px 46px 1fr auto;gap:6px}.ytl em{padding:2px 7px;font-size:11px}}
@media(max-width:340px){.ytl li{grid-template-columns:46px 36px 1fr auto;gap:4px}.ytl em{padding:2px 5px;font-size:10px}.ytl time{font-size:14px}}
.yi svg{width:60px;display:block}
.ytl b{font-size:16px}
.ytl em{white-space:nowrap;font-style:normal;font-size:12px;font-weight:700;border-radius:999px;padding:2px 10px}
.ytl li.done em{background:#fff;color:#6e5b4a}
.ytl li.hot em{background:#C2542D;color:#fff;animation:blink 1.6s infinite}
.ytl li.next em{background:#F7D07A;color:#3A2418}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.mcard{border:2px solid #4A2E1E}
.mill{background:#FBF6EC;border-radius:14px}
.job{border-top-color:#C2542D;border-radius:14px}
.aisatsu{background:#4A2E1E!important}
""",
 js="""(function(){const {m}=nowJST();const lis=[...document.querySelectorAll("#ytl li")];let nextSet=false;
lis.forEach(li=>{const t=toMin(li.dataset.t),e=li.querySelector("em");if(m>=t&&m<t+60){li.classList.add("hot");e.textContent="焼きたて"}else if(m>=t+60){li.classList.add("done");e.textContent="並んでいます"}else if(!nextSet){li.classList.add("next");e.textContent="次の焼き上がり";nextSet=true}});})();""",
)


from sora_conf import apply_sora
apply_sora(globals(), "bakery")

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 kanban={"title": "まずは、この3つを。", "lead": "毎朝、焼きたてを棚に並べています。",
         "items": [("むぎのわ食パン", "450円", "1斤。もちもちの食感で、厚切りにしてトーストにもおすすめです。", PX(30667030, 900, 900), "パンのイメージ写真"),
                   ("塩パン", "180円", "外はかりっと、中はバターがじゅわっと。焼きたてが一番です。", PX(18946615, 900, 900), "パンのイメージ写真"),
                   ("クロワッサン", "260円", "バターを折り込んで、層をたっぷりと。", PX(20140442, 900, 900), "パンのイメージ写真")],
         "more": ("#menu", "人気のパンをすべて見る")},
 story={"title": "むぎのわ食パンは、<br>四つの楽しみ方があります。", "lead": "朝の一枚から、夜のトーストまで。",
        "src": PX(25068164, 900, 1100), "alt": "パンのイメージ写真",
        "steps": [("起", "焼きたての香り。耳をはさむと、ぱりっと音がします。"),
                  ("承", "そのまま一口。中のふわっとした白い部分が、もちもちと広がります。"),
                  ("転", "厚切りにしてトーストへ。表面がかりっと、中はしっとりに仕上がります。"),
                  ("結", "バターをのせて、最後の一枚まで。朝のごはんがやさしく締まります。")]},
 anshin={"title": "ご来店の前に", "lead": "お持ち帰りのパンを、ご予約なしでも。",
         "tags": ["取り置きOK", "予約なしでOK", "焼き菓子あり", "テイクアウト", "お子様連れOK", "カード可・電子マネー可"],
         "rows": [("席数", "店内は、お持ち帰り中心です（イートインはございません）"), ("個室・貸切", "貸切・イートインはございません。"),
                  ("お支払い", "現金・クレジットカード・電子マネー・QR決済"), ("キャンセル規定", "取り置きは前日までにお電話でご連絡ください。"),
                  ("予約の締め切り", "前日の18時まで（当日の取り置きは、お電話で承ります）")],
         "notes": ["焼き上がりの時間は、店頭の時計と一緒に出ています。", "人気のパンは、昼過ぎに少なくなることがあります。", "取り置きのパンは、お受け取りの時間までに店頭でお声がけください。"]},
 people={"title": "パンを焼くのは、<br>この二人です。", "lead": "夫婦ふたりで、毎朝の窯の火を守っています。",
         "items": [{"ini": "N", "role": "店主", "name": "ながい", "stats": [("12", "年", "パン職人の経験"), ("4", "時", "朝、窯に火を入れる時刻"), ("2", "人", "夫婦でつくるお店")],
                    "quals": ["製パン技能の修業", "菓子店での修業"], "msg": "前の晩にこねた生地を、朝いちばんに焼いています。"}]},
 updates={"title": "最近の、<br>お店のこと。", "lead": "冬の新しいパンと、年末の予定です。",
          "items": [("12.01", "お知らせ", "年末年始の営業日を、店頭でご案内しています", PX(30667030, 600, 600), "パンのイメージ写真"),
                    ("11.20", "季節の新メニュー", "冬限定の、くるみとレーズンのパンを始めました", PX(18946615, 600, 600), "パンのイメージ写真"),
                    ("11.03", "今日の仕入れ", "朝、国産の小麦粉を仕入れて、生地を寝かせました", PX(20140442, 600, 600), "パンのイメージ写真")]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'kraft', 'pat': 'wheat', 'alt': 'dots', 'dark': 'velvet', 'glow': '#fff4dc', 'op': '.12'}


# =====================================================================
# 店舗固有の差し替え（ここだけ書き換える。上のお手本の中身は削らない）
#   差し替えてよいもの：店名・地域・ジャンル語・マップ/座標・分かっている住所/電話/営業時間
#   差し替えないもの  ：品書き・価格・店主紹介・強み等のサンプル内容（build が「表示例」注記を付ける）
# =====================================================================
G.update(
    area_line="蕨市・中央　洋菓子・パン",      # FVの小さな地域行
    name_small="",                          # 店名を2行にする時の上の行（不要なら "" ）
    name_big="ピエ・デ・トロンシェ トロンシェ",                      # 店名（一番目立たせる）
    title_genre="洋菓子・パン",
    description="蕨市・中央の洋菓子店・ベーカリー「ピエ・デ・トロンシェ トロンシェ」のご案内（営業用サンプル）。",
    share_title="ピエ・デ・トロンシェ トロンシェ（洋菓子・パン）",
)
# お手本の架空店舗の言葉 → この店の言葉（HTML全体を置換。長い語を先に）。名前・地域は build が自動でも置換する
SUBS = [("パン工房 むぎのわ", "ピエ・デ・トロンシェ トロンシェ"), ("むぎのわ食パン", "食パン"), ("むぎのわ", "トロンシェ")]
