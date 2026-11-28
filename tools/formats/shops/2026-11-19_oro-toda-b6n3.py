"""実店舗デモ：demo-lp/2026-11-19/oro-toda-b6n3（お手本 genres/bistro.py から作成）
文章はすべてお店に合わせて書き換えること。お手本の架空店舗の内容を残さない。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "food-bistro", "イタリアン・フレンチ・ビストロ", "飲食店", 90
RESEARCH = ["Bisteria Satollo（ぐるなび）", "Bistrot a Vin Les Vignes（一休）", "ワインとおしゃれな料理のビストロ（ホットペッパー）", "BISTRONOMIE TKM（一休）", "Bistro Qualite Prix（食べログ）",
            "Sacree Fleur", "W Yokohama The Wine Hall", "俺のフレンチ 銀座", "ラ メゾン ダミ", "French Wine Bar undemi", "西洋料理 一川", "ビストロ若旦那", "ブラッスリータイユ"]

import json, pathlib
OUT = "demo-lp/2026-11-19/oro-toda-b6n3"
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

PAIR = [("pate", "前菜", "泡（スパークリング）", "#F2E2A8", "すっきりした泡で、まず乾杯。前菜に合わせやすいタイプです。"),
        ("pasta", "トマトのパスタ", "軽めの赤", "#B84A4A", "トマトの酸味には、渋みのやさしい赤を。"),
        ("fish", "魚料理", "白（辛口）", "#EDE3A0", "さっぱりした料理には、香りのいい辛口の白を。"),
        ("steak", "肉料理", "しっかりした赤", "#6B1522", "肉のうまみには、コクのある赤を合わせて。")]
pair = sec("pair", "pair", h2("今夜の一皿に、<br>合うワインは。", "料理を選ぶと、合わせたいワインのタイプが出ます。") +
  '<div class="pg"><div class="pbtn">' + "".join(f'<button type="button" aria-pressed="{"true" if i==3 else "false"}" data-w="{w}" data-c="{c}" data-d="{d}">{n}</button>' for i, (k, n, w, c, d) in enumerate(PAIR)) + '</div>'
  '<div class="pout"><svg viewBox="0 0 120 200" aria-hidden="true">' + glass(10, 10, 100, "#6B1522", "wine") + '</svg><div><b id="pw">しっかりした赤</b><p id="pd">肉のうまみには、コクのある赤を合わせて。</p></div></div></div>'
  '<p class="note">組み合わせは一般的な目安です。お店のワインの種類・価格は、店頭のメニューをご覧ください。</p>')

def U(i, w=900, h=600):
    return f"https://images.unsplash.com/{i}?auto=format&fit=crop&w={w}&h={h}&q=70"
HERO = dict(wide=U("photo-1532117472055-4d0734b51f31", 1600, 900), tall=U("photo-1532117472055-4d0734b51f31", 900, 1200), alt="ワイングラスと料理が並ぶ夜のテーブルのイメージ写真")
SORA = dict(eyebrow="ORO — ITALIAN & WINE BAR", tate="ゆっくり過ごす、夜のイタリアン。",
            marquee=["夜は24時まで", "グラスワインと一緒に", "戸田市・本町のイタリア料理", "ご予約はお電話から"],
            wm={"scene": "Serata", "menu": "Menu", "pair": "Vino", "access": "Oro"}, dark="#1B2A22")

C = dict(main="#1F3B2D", main2="#2A4B3A", paper="#F6F1E7", wood="#EFE6D4", acc="#7A1F2B", ink="#1B2A22", gold="#E9B23A", line="#ddd3bf", on="#F6F1E7", sub="#5b6359")
G = dict(
 place=place, title_genre="イタリア料理", description="埼玉県戸田市本町のイタリア料理店「oro（オーロ）」。夜は24時まで。営業時間・電話・アクセスをまとめました。",
 fonts_href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;1,600&family=Shippori+Mincho+B1:wght@500;700&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap",
 font_head='"Shippori Mincho B1",serif', font_body='"Zen Kaku Gothic New",sans-serif', font_name='"Cormorant Garamond",serif', name_weight=600, colors=C, radius="2px",
 tex=dict(paper=noise(.5,.45,.35,.05,".8",4), wood=noise(.5,.45,.35,.07,".8",6), main=stripes("#fff", .03, 16), alt=noise(.5,.45,.35,.05,".8",4)),
 defs=defs, area_line="戸田市・本町　イタリア料理", name_small="Italian", name_big="oro",
 catch="イタリアンと、<br>ゆっくり過ごす夜に。<br>グラスワインと一緒にどうぞ。", hero=hero, hero_img=HERO, btn2=("#reserve", "席を予約する"),
 nav=[("#menu", "Menu", "menu"), ("#pair", "ワイン", "talk"), ("#reserve", "ご予約", "cal"), ("#access", "Access", "pin")],
 share_title="oro（戸田市のイタリア料理）", schema="Restaurant",
 sections=[
  scene("どんな夜に<br>しますか。", "仕事帰りの一杯から、ふたりの食事まで。", [("一杯だけ", "グラス<br>ワイン", "#pair", ICONS["talk"]), ("ふたりで", "料理を<br>シェア", "#menu", ICONS["menu"]), ("ゆっくり", "夜は24時<br>まで", "#access", ICONS["first"]), ("席を", "ご予約<br>のイメージ", "#reserve", ICONS["cal"])], style="tile"),
  menu_cards("Menu", "ジャンル別の見せ方のイメージです。料理名と価格は、お店のメニューに合わせて入れます。", [
    ("前菜", "", None, "お店の前菜の名前と、ひと言の説明を入れます", photo(U("photo-1616299915952-04c803388e5f"), "白いお皿に盛られた前菜のイメージ写真", 900, 600)),
    ("パスタ", "", None, "お店のパスタの名前と、ひと言の説明を入れます", photo(U("photo-1498579150354-977475b7ea0b"), "トマトを添えたパスタのイメージ写真", 900, 600))],
    None, note="料理のイメージです。実際のメニュー・価格は、お店に確認して入れます。"),
  pair,
  greeting("ごあいさつ", ["イタリアンを、", "気負わず楽しんでいただける店でありたいと思っています。", "ゆっくりと、夜のひとときをお過ごしください。"], "店主", "oro", None, vertical=False),
  reserve("席のご予約", "日にち・人数・時間を選ぶだけのイメージです。実際のご予約方法は、お店のご方針に合わせます。", line_text="今週のおすすめや、臨時休業をお知らせ。"),
  news([("12月01日", "年末年始の営業日をお知らせします。"), ("11月20日", "季節のおすすめをお知らせします。"), ("11月01日", "営業時間の変更は、ここでお知らせします。")], "店休日（要確認）"),
  faq([("営業時間を教えてください", "Googleマップでは、水曜は17:00〜24:00と表示されています。ほかの曜日は、お店にご確認ください。"), ("定休日はいつですか？", None), ("ひとりでも入れますか？", None), ("コースはありますか？", None),
       ("記念日のお祝いはできますか？", None), ("駐車場はありますか？", None), ("カードや電子マネーは使えますか？", None)]),
  access(place, "最寄り駅・道順は、お店に確認して記入します", "%E5%9F%BC%E7%8E%89%E7%9C%8C%E6%88%B8%E7%94%B0%E5%B8%82%E6%9C%AC%E7%94%BA%EF%BC%94%E4%B8%81%E7%9B%AE%EF%BC%91%EF%BC%91%E2%88%92%EF%BC%91%EF%BC%94", title="Access"),
 ],
 css="""
.fv h1 .nm{font-size:clamp(110px,34vw,230px);font-style:italic;letter-spacing:0;line-height:.9;color:#E9B23A}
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
""",
 js="""(function(){const bs=[...document.querySelectorAll(".pbtn button")],w=document.getElementById("wine");bs.forEach(b=>b.onclick=()=>{bs.forEach(x=>x.setAttribute("aria-pressed",x===b));w.setAttribute("fill",b.dataset.c);document.getElementById("pw").textContent=b.dataset.w;document.getElementById("pd").textContent=b.dataset.d})})();""",
)
