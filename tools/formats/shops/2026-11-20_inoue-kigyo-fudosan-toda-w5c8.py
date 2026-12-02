"""実店舗デモ：demo-lp/2026-11-20/inoue-kigyo-fudosan-toda-w5c8（お手本 genres/baibai.py から作成）
文章はすべてお店に合わせて書き換えること。お手本の架空店舗の内容を残さない。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "fudosan-baibai", "売買・買取", "不動産", 20
RESEARCH = ["e-estate：家を売るならどこがいい（仲介と買取のちがい・査定額だけで選ばない）", "幻冬舎GOLD：地域密着型の不動産会社の見つけ方", "OCEANS：地元の老舗不動産の見分け方",
            "国土交通省 宅地建物取引業法（仲介手数料の上限）", "賃貸仲介の調査（fudosan-chintai と共通）"]

import json, pathlib
OUT = "demo-lp/2026-11-20/inoue-kigyo-fudosan-toda-w5c8"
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
  '<div class="cmp"><div><b>仲介</b><p>買う人をさがして売る方法です。時間はかかりますが、相場に近い値段をめざせます。</p></div><div><b>買取</b><p>不動産会社が直接買い取る方法です。早く売れますが、値段は仲介より低くなりやすく、仲介手数料はかかりません。</p></div></div>'
  '<p class="note">上限の計算：200万円以下の部分は5%、200万〜400万円の部分は4%、400万円をこえる部分は3%（＋消費税）。法律の上限で、これより安い場合もあります。一般的な説明です。お店での取り扱いは、お問い合わせください。</p>')

C = dict(main="#1E3328", main2="#2a4436", paper="#FBF6EC", wood="#E3EADF", acc="#8C3B2E", ink="#1b2a22", gold="#B89B5E", line="#dcd6c3", on="#FBF6EC", sub="#5d665f")
G = dict(
 place=place, title_genre='不動産', description='埼玉県戸田市本町の「（有）井上企業 不動産部」。不動産のご相談。電話・住所・営業時間のご案内。',
 fonts_href="https://fonts.googleapis.com/css2?family=Zen+Old+Mincho:wght@700;900&family=BIZ+UDPGothic:wght@400;700&display=swap",
 font_head='"Zen Old Mincho",serif', font_body='"BIZ UDPGothic",sans-serif', name_weight=900, colors=C, radius="4px", rv_menu=True,
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs=defs, area_line='戸田市・本町\u3000不動産のご相談', name_small="有限会社井上企業", name_big="不動産部",
 catch='住まいや土地のことを、<br>気軽にご相談ください。', hero=hero, btn2=("#reserve", "ご相談を予約"), fixed2=("#reserve", "相談予約"),
 nav=[("#tesu", "手数料", "bag"), ("#menu", "事業内容", "menu"), ("#first", "流れ", "first"), ("#access", "アクセス", "pin")],
 share_title='（有）井上企業 不動産部（戸田市の不動産）', schema="RealEstateAgent",
 sections=[
  scene("どんなご相談が<br>ありますか。", "ご相談内容のイメージです。実際の取り扱い内容は、お店に確認して入れます。", [("売りたい", "家や土地の<br>売却", "#tesu", ICONS["house"]), ("買いたい", "住まいや<br>土地さがし", "#menu", ICONS["pin"]), ("借りたい", "お部屋<br>さがし", "#menu", ICONS["seat"]), ("相談したい", "まずは<br>お電話で", "#access", ICONS["talk"])], style="tile"),
  sim,
  price_table("事業内容", "事業内容と料金は、お店に確認して入れます。", [
    ("不動産のご相談", [("売買", "", "要確認"), ("賃貸", "", "要確認"), ("管理", "", "要確認")])],
    note="取り扱い内容・料金は未確認のため載せていません。"),
  flow("first", "ご相談の流れ", "", '<svg viewBox="0 0 340 130" role="img" aria-label="家と書類を並べたイメージイラスト"><rect width="340" height="130" fill="#E3EADF"/><g filter="url(#rough)"><use href="#doc" x="40" y="20" width="62" height="80"/><use href="#ie" x="130" y="18" width="110" height="94" fill="#D9C8A4"/><use href="#doc" x="262" y="26" width="52" height="68"/></g></svg>', "",
       [("ご連絡", "まずはお電話でご相談ください。"), ("ご希望を伺う", "お住まいや土地について、ご希望やお困りごとを伺います。"), ("ご提案", "ご希望に合わせて、進め方をご説明します。")]),
  work("住まいの話を、<br>聞かせてください。", '<svg viewBox="0 0 340 200" role="img" aria-label="家と書類のイメージイラスト"><rect width="340" height="200" fill="#E3EADF"/><g filter="url(#rough)"><rect x="20" y="160" width="300" height="12" fill="#B89B5E" stroke="#1E3328" stroke-width="2"/><use href="#ie" x="40" y="30" width="170" height="146" fill="#FBF6EC"/><use href="#doc" x="236" y="60" width="64" height="82"/></g></svg>',
       [("聞く", "ご希望や、お困りごとを伺います。"), ("調べる", "ご希望に合う物件や、進め方を調べます。"), ("伝える", "わかりやすくご説明します。")], "内容は、お店の実際のやり方に合わせて書き直します。"),
  reserve("ご相談のご予約", "日にち・ご用件・時間を選ぶだけのイメージです。実際のご予約方法は、お店のご方針に合わせます。", mode="menu", menus=["売買の相談", "賃貸の相談", "その他"], line_text="新しい物件や、お知らせをお届け。"),
  news([("12月01日", "年末年始の営業日をお知らせします。"), ("11月20日", "新しい物件情報をお知らせします。"), ("11月01日", "営業時間の変更は、ここでお知らせします。")], "定休日（水曜）"),
  faq([("定休日はいつですか？", "Googleマップでは、水曜日が定休日と表示されています。"), ("営業時間を教えてください", "Googleマップでは、火曜と木曜は10:00〜18:00と表示されています。ほかの曜日は、お店にご確認ください。"), ("どんな相談ができますか？", None),
       ("査定は無料ですか？", None), ("駐車場はありますか？", None), ("遠方からでも相談できますか？", None)]),
  access(place, "最寄り駅・道順は、お店に確認して記入します", "%E5%9F%BC%E7%8E%89%E7%9C%8C%E6%88%B8%E7%94%B0%E5%B8%82%E6%9C%AC%E7%94%BA4-12-20", title="営業時間・アクセス"),
 ],
 css="""
.fv{background:#FBF6EC;color:#1b2a22}
.fv .area,.fv .catch{color:#1b2a22}
.fv h1 .nm{font-size:clamp(52px,17vw,120px);color:#1E3328;white-space:nowrap}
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
G["css"] += '.fv-photo::after{background:linear-gradient(180deg,rgba(20,24,30,.22) 0%,rgba(20,24,30,.38) 45%,rgba(20,24,30,.82) 100%)}.fv-photo h1,.fv-photo h1 .nm,.fv-photo .area,.fv-photo .kana{color:#fff}.fv .status,.fv-photo .status{color:#1d2b3a}.fv-photo .wrap p:not(.status),.fv-photo .cap,.fv-photo .catch{color:#fff!important}.fv-photo .btn.line{color:#fff!important;border-color:rgba(255,255,255,.85)!important}'
G["css"] += ".fv-photo .wrap{text-shadow:0 2px 14px rgba(0,0,0,.55)}"
G["mq"] = ["戸田市本町の不動産会社", "売買・賃貸・管理のご相談（表示例）", "水曜は定休日", "火曜・木曜は10:00〜18:00", "電話 048-442-2500", "取り扱い物件・料金は、お店に確認して記入します（表示例）"]
G["mq_style"] = {"bg": "#1E3328", "fg": "#F6EDD6", "sep": "◆", "sepc": "#C9A55C", "font": "serif", "border": "border-top:2px solid #C9A55C;border-bottom:2px solid #C9A55C"}
G["gallery"] = {"title": "住まいのイメージ", "items": [{"src": "img/g1.webp", "cap": "住宅街の町並み（イメージ）", "w": 800, "h": 600}, {"src": "img/g2.webp", "cap": "戸建て住宅（イメージ）", "w": 800, "h": 600}, {"src": "img/g3.webp", "cap": "鍵のお渡し（イメージ）", "w": 800, "h": 600}, {"src": "img/g4.webp", "cap": "住まいのある通り（イメージ）", "w": 800, "h": 600}]}
