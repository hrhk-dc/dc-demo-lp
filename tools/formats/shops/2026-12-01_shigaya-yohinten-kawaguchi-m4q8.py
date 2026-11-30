"""実店舗デモ：demo-lp/2026-12-01/shigaya-yohinten-kawaguchi-m4q8（お手本 genres/select.py から作成）
文章はすべてお店に合わせて書き換えること。お手本の架空店舗の内容を残さない。
トップ画像：Geminiで作った画像を OUT/img/hero-wide.webp（16:9）・hero-tall.webp（縦長）に置くと自動で使う。
ほかの写真：photo("https://images.unsplash.com/…", "説明") を svg の代わりに渡す（出典は place.json の images）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "apparel-select", "セレクト・婦人服", "アパレル", 10
RESEARCH = ["Square：セレクトショップの開業（誰に向けたお店かを明確に）", "GINZA：地方のセレクトショップ特集（店主の個性とSNS発信）", "J-Net21：セレクトショップの業種ガイド",
            "kigyolog：セレクトショップの集客（店主のこだわりに共感するリピーター）", "cultureclub：入りやすい店づくり（会話が生まれるカウンター）"]

import json, pathlib
OUT = "demo-lp/2026-12-01/shigaya-yohinten-kawaguchi-m4q8"
TEMPLATE = "select"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="9"/><feDisplacementMap in="SourceGraphic" scale="1"/></filter>'
 '<symbol id="hanger" viewBox="0 0 80 40"><path d="M40 14q0-8 6-8t6 6-12 8L6 34h68L40 20" fill="none" stroke="#3D3A36" stroke-width="2.5" stroke-linejoin="round"/></symbol>'
 '<symbol id="rack" viewBox="0 0 300 200"><path d="M20 20h260M30 20v176M270 20v176M20 196h260" stroke="#3D3A36" stroke-width="3"/></symbol>'
 '<symbol id="tee" viewBox="0 0 80 90"><path d="M24 4l-20 14 10 14 8-6v60h36V26l8 6 10-14-20-14q-6 8-16 8t-16-8z" stroke="#3D3A36" stroke-width="2"/></symbol>'
 '<symbol id="dress" viewBox="0 0 80 120"><path d="M28 4h24l4 30 20 82H4l20-82z" stroke="#3D3A36" stroke-width="2"/></symbol>'
)

hero = ('<svg class="hero-ill" viewBox="0 0 360 260" role="img" aria-label="ハンガーラックに服が並ぶ店内のイメージイラスト"><rect width="360" height="260" fill="#EDE6DC"/><g filter="url(#rough)">'
        '<use href="#rack" x="30" y="20" width="300" height="200"/>'
        + "".join(f'<use href="#hanger" x="{x}" y="34" width="50" height="25"/><use href="#{k}" x="{x}" y="50" width="50" height="{h}" fill="{c}"/>' for x, k, h, c in [(50, "tee", 60, "#C7B49A"), (104, "dress", 90, "#7E8C7A"), (158, "tee", 60, "#F6F1EA"), (212, "dress", 90, "#B9786B"), (262, "tee", 60, "#3D3A36")]) +
        '<path d="M0 240h360" stroke="#3D3A36" stroke-width="2"/></g></svg>')


SC = [("普段", "毎日の買い物や、お出かけに。", "#C7B49A", "#6E7C8C", "シャツ＋パンツ（例）"),
      ("お出かけ", "ご友人とのお食事や、旅行に。", "#B9786B", "#3D3A36", "ブラウス＋スカート（例）"),
      ("きちんと", "少しあらたまった場に。", "#F6F1EA", "#3D3A36", "ジャケット＋パンツ（例）"),
      ("ゆったり", "家のまわりで、楽に過ごす日に。", "#7E8C7A", "#7E8C7A", "上下おそろい（例）")]
coord = sec("coord", "coord", h2("どんな日に、<br>着たいですか。", "場面をえらぶと、色合わせのイメージが出ます（表示例）。") +
  '<div class="cd"><svg viewBox="0 0 160 240" aria-hidden="true"><circle cx="80" cy="30" r="18" fill="#EED9C4" stroke="#3D3A36" stroke-width="2"/><path d="M62 24q18-22 36 0" fill="#3D3A36"/>'
  '<path id="cdt" d="M50 54h60l14 70H36z" fill="#C7B49A" stroke="#3D3A36" stroke-width="2"/><path id="cdb" d="M44 120h72l10 104H96l-16-80-16 80H34z" fill="#6E7C8C" stroke="#3D3A36" stroke-width="2"/></svg>'
  '<div><div class="cdb">' + "".join(f'<button type="button" aria-pressed="{"true" if i==0 else "false"}" data-t="{t}" data-b="{b}" data-n="{n}" data-d="{d}">{s}</button>' for i, (s, d, t, b, n) in enumerate(SC)) + '</div>'
  '<p class="cdn" aria-live="polite"><b id="cdn"></b><span id="cdd"></span></p></div></div>'
  '<p class="note">色合わせの例です。実際の取り扱い商品は、お店に確認して記入します。</p>')

C = dict(main="#3D3A36", main2="#4c4843", paper="#F7F3EE", wood="#EDE6DC", acc="#B9786B", ink="#2E2B28", gold="#C7B49A", line="#e3dbcf", on="#F7F3EE", sub="#6b655e")

import engine as _e
_orig_page = _e.page
def _page(G):
    h = _orig_page(G)
    h = h.replace('<a class="btn acc" href="tel:None">電話する　None</a>', '<a class="btn acc" href="https://maps.app.goo.gl/pBkkVKb4aM9XfZ8Z7" target="_blank" rel="noopener">Googleマップで開く</a>')
    h = h.replace('<a class="tel" href="tel:None">電話する</a>', '<a class="tel" href="#access">営業時間</a>')
    h = h.replace('<p><a class="tel" href="tel:None">None</a></p>', '<p>電話番号：お店に確認して記入します</p>')
    h = h.replace('"telephone": null, ', '').replace('"telephone": null,', '')
    return h
_e.page = _page

G = dict(
 place=place, title_genre="婦人服", description="埼玉県川口市芝の婦人服店「シガヤ洋品店」のご案内（営業用サンプル）。住所・地図・定休日（日曜）を掲載しています。",
 fonts_href="https://fonts.googleapis.com/css2?family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap",
 font_head='"Zen Kaku Gothic New",sans-serif', font_body='"Zen Kaku Gothic New",sans-serif', font_name='"Zen Kaku Gothic New",sans-serif', name_weight=700, colors=C, radius="2px", rv_menu=False,
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs=defs, ticker=["日曜はお休みです（Googleマップの掲載より）", "取り扱い商品・料金は、お店に確認して記入します"],
 area_line="川口市芝　婦人服店", name_small="婦人服・ブティック", name_big="シガヤ洋品店",
 catch="川口市芝の婦人服のお店。<br>日曜はお休みです。<br>（Googleマップの掲載より）", hero=hero, btn2=("#coord", "コーデの例をみる"), fixed2=("#access", "アクセス"),
 nav=[("#coord", "コーデ", "bag"), ("#reserve", "ご来店", "cal"), ("#faq", "ご質問", "first"), ("#access", "アクセス", "pin")],
 share_title="シガヤ洋品店（川口市の婦人服店）", schema="ClothingStore",
 sections=[
  scene("お出かけ前に、<br>ご確認ください。", "場所と営業日を、まとめました。", [("イメージを", "コーデの<br>例を見る", "#coord", ICONS["bag"]), ("気になる", "ご質問", "#faq", ICONS["talk"]), ("場所と", "営業時間", "#access", ICONS["pin"])], style="tile"),
  coord,
  reserve("ご来店・取りおきのご相談（表示例）", "実際のご予約・取りおきの方法は、お店のご方針に合わせます。", mode="none", line_text="入荷や臨時休業のお知らせを送る使い方のイメージです（表示例）。"),
  news([("12月01日", "営業日・営業時間のお知らせは、ここに載せます（表示例）。"), ("12月10日", "新しく入った服のご案内も、ここに載せられます（表示例）。")], "定休日（日曜）"),
  faq([("定休日はいつですか？", "日曜日とGoogleマップに掲載されています。祝日などの扱いは、お店に確認して記入します。"),
       ("営業時間を教えてください", "Googleマップ上は18:00までの営業と表示されています（曜日は未確認）。くわしい時間は、お店に確認して記入します。"),
       ("どんな服を扱っていますか？", None), ("サイズはいくつまでありますか？", None), ("お直しはできますか？", None), ("駐車場はありますか？", None), ("支払い方法は？", None)]),
  access(place, "最寄り駅からの徒歩時間は、お店に確認して記入します", "%E5%9F%BC%E7%8E%89%E7%9C%8C%E5%B7%9D%E5%8F%A3%E5%B8%82%E8%8A%9D%EF%BC%94%E4%B8%81%E7%9B%AE%EF%BC%98%E2%88%92%EF%BC%98", title="営業時間・アクセス"),
 ],
 css="""
.fv{background:#F7F3EE;color:#2E2B28}
.fv .area,.fv .catch{color:#2E2B28}
.fv h1 .nm{font-size:clamp(44px,13vw,96px);line-height:1;color:#3D3A36;font-weight:700;display:block}
.fv .status{background:#fff;border-color:#e3dbcf}.fv .btn.line{color:#2E2B28;border-color:#2E2B28}.fv .cap{color:#6b655e}
.tile a{background:#fff;border:1px solid #e3dbcf}
.coord{background:#fff}
.cd{display:grid;grid-template-columns:120px 1fr;gap:16px;align-items:center;margin-top:18px}
.cd path{transition:fill .4s}
.cdb{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.cdb button{min-height:52px;border:1px solid #3D3A36;background:#fff;font:inherit;font-weight:700;cursor:pointer}
.cdb button[aria-pressed="true"]{background:#3D3A36;color:#fff}
.cdn{margin:14px 0 0;line-height:1.8}.cdn b{display:block;font-size:17px}
.note{font-size:13px;color:var(--sub);margin-top:10px}
@media(min-width:760px){.cd{grid-template-columns:200px 1fr}}
""",
 js="""(function(){const bs=[...document.querySelectorAll(".cdb button")];function s(b){bs.forEach(x=>x.setAttribute("aria-pressed",x===b));document.getElementById("cdt").setAttribute("fill",b.dataset.t);document.getElementById("cdb").setAttribute("fill",b.dataset.b);
document.getElementById("cdn").textContent=b.dataset.n;document.getElementById("cdd").textContent=b.dataset.d}bs.forEach(b=>b.onclick=()=>s(b));s(bs[0]);})();""",
)

# 2026-11-30 確認修正：白いステータス表示の文字色、トップ画像の上の文字を読みやすく
G["css"] += '.fv .status,.fv-photo .status{color:#1d2b3a}.fv-photo::after{background:linear-gradient(180deg,rgba(20,24,30,.5) 0%,rgba(20,24,30,.58) 45%,rgba(20,24,30,.88) 100%)}.fv-photo h1,.fv-photo h1 .nm,.fv-photo .area,.fv-photo .kana{color:#fff}'
G["css"] += '.fv-photo .wrap p:not(.status),.fv-photo .cap,.fv-photo .catch{color:#fff!important}.fv-photo .btn.line{color:#fff!important;border-color:rgba(255,255,255,.85)!important}'
G["mq"] = ["川口市芝の婦人服店", "日曜は定休日", "コーディネートの例（表示例）", "サイズ・お直しは、お店に確認して記入します", "Googleマップで場所を確認できます"]
G["mq_style"] = {"bg": "#EADFD3", "fg": "#4B3B33", "sep": "✿", "sepc": "#B7787A", "font": "serif"}
G["gallery"] = {"title": "お店の雰囲気", "items": [{"src": "img/g1.webp", "cap": "コートや小物の展示（イメージ）", "w": 800, "h": 600}, {"src": "img/g2.webp", "cap": "壁にかけた上着（イメージ）", "w": 800, "h": 600}, {"src": "img/g3.webp", "cap": "ハンガーに並ぶシャツ（イメージ）", "w": 800, "h": 600}, {"src": "img/g4.webp", "cap": "デニムの棚（イメージ）", "w": 800, "h": 600}]}
