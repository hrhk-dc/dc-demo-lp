"""実店舗デモ：demo-lp/2026-11-19/alfa-planning-a4cd（お手本 genres/chintai.py から作成）
文章はすべてお店に合わせて書き換えること。お手本の架空店舗の内容を残さない。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "fudosan-chintai", "賃貸仲介", "不動産", 10
RESEARCH = ["LIFULL HOME'S：おとり物件の実態調査（遭遇率が高い・更新時間の表示）", "LIFULL：意図しないおとり物件（成約済みの掲載が残る）", "OCEANS：不動産屋の選び方（地元の老舗・おとり物件に注意）",
            "幻冬舎GOLD：地域密着型の不動産会社の強み（その土地ならではの情報）", "e-estate：仲介と買取のちがい（fudosan-baibai と共通）"]

import json, pathlib
OUT = "demo-lp/2026-11-19/alfa-planning-a4cd"
TEMPLATE = "chintai"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))
# 営業時間は未確認。予約画面のイメージ用に仮の時間を入れる（表と営業中バッジはCSSで非表示）
place["hours"] = [{"day": d, "text": "9:30〜18:00"} for d in "月火水木金土日"]

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="23"/><feDisplacementMap in="SourceGraphic" scale="1.2"/></filter>'
 '<symbol id="apt" viewBox="0 0 120 150"><rect x="10" y="20" width="100" height="126" stroke="#24405A" stroke-width="2.5"/><path d="M4 22h112" stroke="#24405A" stroke-width="5"/>'
 + "".join(f'<rect x="{x}" y="{y}" width="20" height="18" fill="#FFF8E7" stroke="#24405A" stroke-width="1.5"/>' for y in (36, 70, 104) for x in (24, 52, 80)) + '</symbol>'
 '<symbol id="key" viewBox="0 0 60 30"><circle cx="12" cy="15" r="9" fill="none" stroke="#24405A" stroke-width="4"/><path d="M21 15h34M46 15v8M54 15v6" stroke="#24405A" stroke-width="4"/></symbol>'
)

hero = ('<svg class="hero-ill" viewBox="0 0 360 260" role="img" aria-label="日の当たるアパートと鍵のイメージイラスト"><rect width="360" height="260" rx="20" fill="#FCE9B8"/><g filter="url(#rough)">'
        '<circle cx="300" cy="56" r="30" fill="#F2A33A"/><path d="M0 220q90-20 180 0t180 0v40H0z" fill="#9CC28E"/>'
        '<use href="#apt" x="40" y="70" width="120" height="150" fill="#fff"/><use href="#apt" x="160" y="40" width="140" height="180" fill="#F6D8A8"/>'
        '<rect x="226" y="180" width="26" height="40" fill="#24405A"/><use href="#key" x="40" y="214" width="70" height="35"/></g></svg>')

calc = sec("calc", "calc", h2("家賃を入れると、<br>初期費用の目安が出ます。", "表示例です。敷金・礼金などは物件ごとにちがいます。") +
  '<div class="cl"><label class="clr"><span>家賃（管理費こみ）</span><span class="cli"><input type="number" id="clr" value="55000" step="1000" min="20000" inputmode="numeric" aria-label="家賃（円）">円</span></label>'
  '<div class="cls"><label><span>敷金</span><select id="cls"><option value="0">なし</option><option value="1" selected>1か月</option><option value="2">2か月</option></select></label>'
  '<label><span>礼金</span><select id="clk"><option value="0" selected>なし</option><option value="1">1か月</option></select></label></div>'
  '<ul class="cll" id="cll" aria-live="polite"></ul><p class="clt">合計の目安<b id="clt"></b></p></div>'
  '<p class="note">仲介手数料（家賃の0.5か月分＋税）、前家賃1か月、火災保険2万円、鍵交換1.65万円で計算した例です。実際の金額・内訳は、お店の条件に合わせて書き直します。</p>')

C = dict(main="#24405A", main2="#2f5070", paper="#FFF8E7", wood="#FCE9B8", acc="#E0782F", ink="#1f2f3c", gold="#F2A33A", line="#ecdcb6", on="#FFF8E7", sub="#5c6670")
G = dict(
 place=place, title_genre="不動産・お部屋さがし", description="埼玉県戸田市上戸田の不動産会社、アルファープランニング。お部屋さがし・不動産のご相談はお電話でどうぞ。",
 fonts_href="https://fonts.googleapis.com/css2?family=M+PLUS+Rounded+1c:wght@500;800&family=BIZ+UDPGothic:wght@400;700&display=swap",
 font_head='"M PLUS Rounded 1c",sans-serif', font_body='"BIZ UDPGothic",sans-serif', name_weight=800, colors=C, radius="14px", rv_menu=True,
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs=defs, area_line="埼玉県戸田市上戸田　お部屋さがし・不動産のご相談", name_small="有限会社", name_big="アルファープランニング",
 catch="戸田市で、<br>お部屋さがしのご相談を。", hero=hero, btn2=("#calc", "初期費用を計算"), fixed2=("#reserve", "来店予約"),
 nav=[("#calc", "初期費用", "bag"), ("#first", "流れ", "first"), ("#faq", "質問", "talk"), ("#access", "アクセス", "pin")],
 share_title="有限会社 アルファープランニング（戸田市）", schema="RealEstateAgent",
 sections=[
  scene("どんなお部屋を、<br>さがしていますか。", "", [("学生", "大学や<br>専門学校の近く", "#first", ICONS["first"]), ("ひとり暮らし", "会社まで<br>通いやすく", "#first", ICONS["seat"]), ("ふたり・家族", "2LDKから<br>一戸建てまで", "#first", ICONS["house"]), ("ペット", "犬・猫と<br>暮らせる部屋", "#first", ICONS["talk"])], style="tile"),
  calc,
  flow("first", "お部屋さがしの流れ（例）", "", None, "",
       [("ご相談", "ご希望の場所・家賃・広さ・入居時期をお聞かせください。"), ("物件のご紹介", "ご希望に合うお部屋をご紹介します。"), ("内見", "気になるお部屋を見に行きます。"), ("お申し込み・ご契約", "初期費用や条件を確認したうえで進めます。"), ("鍵のお渡し", "ご入居日にお渡しします。")]),
  sec("about", "about", h2("戸田の町の、<br>相談相手に。", "お部屋さがしのご相談は、お電話でも受け付けています。") +
      '<svg viewBox="0 0 340 170" role="img" aria-label="地図とアパートのイメージイラスト" style="width:100%;height:auto;margin-top:14px"><rect width="340" height="170" rx="16" fill="#FCE9B8"/><g filter="url(#rough)"><rect x="30" y="24" width="170" height="122" rx="8" fill="#fff" stroke="#24405A" stroke-width="2"/><path d="M30 80h170M110 24v122M60 24l40 122" stroke="#ecdcb6" stroke-width="8"/><circle cx="140" cy="62" r="10" fill="#E0782F"/><use href="#apt" x="224" y="22" width="90" height="120" fill="#F6D8A8"/></g></svg><ul class="ab"><li><b>まずはお電話で</b><span>お気軽にご相談ください。</span></li><li><b>地元の不動産会社</b><span>戸田市上戸田に事務所があります。</span></li><li><b>わかりやすく</b><span>初期費用などは、ご契約前に内訳をお伝えします。</span></li></ul>'),
  sec("ill", "ill", '<svg viewBox="0 0 340 150" role="img" aria-label="鍵と家のイメージイラスト" style="width:100%;height:auto"><rect width="340" height="150" rx="16" fill="#FCE9B8"/><g filter="url(#rough)"><use href="#apt" x="40" y="14" width="90" height="112" fill="#fff"/><use href="#apt" x="140" y="26" width="100" height="100" fill="#F6D8A8"/><use href="#key" x="250" y="52" width="70" height="35"/><path d="M20 134h300" stroke="#24405A" stroke-width="3"/></g></svg>' + CAP),
  reserve("来店・内見の予約", "日にち・ご用件・時間を選ぶだけ。（時間はイメージです。実際の営業時間に合わせて設定します）", mode="menu", menus=["来店して相談", "内見", "電話で相談"], line_text="ご希望に合うお部屋が出たら、LINEでお知らせします。"),
  faq([("初期費用はどれくらいかかりますか？", "物件によってちがいます。上の計算は表示例です。くわしくはお問い合わせください。"), ("ネットで見た物件を内見できますか？", None), ("保証人がいなくても借りられますか？", None),
       ("遠方からでも契約できますか？", None), ("土日も内見できますか？", None), ("駐車場はありますか？", None)]),
  access(place, "営業時間・定休日は、お電話でご確認ください。", "%E3%82%AF%E3%83%AD%E3%82%B9%E3%83%AD%E3%83%BC%E3%83%895%E7%A7%80%E6%A0%84%20%E6%88%B8%E7%94%B0%E5%B8%82", title="営業時間・アクセス"),
 ],
 css="""
.fv{background:#FFF8E7;color:#1f2f3c}
.fv .area,.fv .catch{color:#1f2f3c}
.fv h1 .nm{font-size:clamp(26px,7.4vw,56px);color:#E0782F;white-space:nowrap;letter-spacing:-.02em}
.fv .status{background:#fff;border-color:#ecdcb6}.fv .btn.line{color:#1f2f3c;border-color:#1f2f3c}.fv .cap{color:#5c6670}
.tile a{background:#fff;border:2px solid #FCE9B8}
.calc{background:#24405A;color:#FFF8E7}.calc h2,.calc .lead{color:#FFF8E7}
.cl{background:#FFF8E7;color:#1f2f3c;border-radius:18px;padding:18px;margin-top:18px}
.clr{display:grid;gap:6px;font-weight:700}
.cli{display:flex;align-items:center;gap:6px;font-size:20px}
.clr>*{min-width:0}
.cli input{flex:1;min-width:0;width:100%;box-sizing:border-box;font:700 28px "M PLUS Rounded 1c",sans-serif;padding:8px 12px;border:2px solid #24405A;border-radius:12px}
.cls{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:12px}
.cls label{display:grid;gap:4px;font-weight:700}
.cls select{font:inherit;min-height:48px;border:2px solid #24405A;border-radius:12px;padding:0 10px;background:#fff}
.cll{list-style:none;padding:0;margin:14px 0 0}
.cll li{display:flex;justify-content:space-between;padding:8px 0;border-bottom:1px dashed #ecdcb6}
.clt{display:flex;justify-content:space-between;align-items:baseline;margin:10px 0 0;font-weight:700}
.clt b{font:800 30px "M PLUS Rounded 1c",sans-serif;color:#E0782F}
.calc .note{color:#d5dde6}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.menu{background:#FCE9B8}
.status,.hours{display:none}
.ab{list-style:none;padding:0;margin:16px 0 0;display:grid;gap:10px}
.ab li{background:#fff;border-left:5px solid #E0782F;border-radius:10px;padding:12px 14px;display:grid;gap:4px}
.ab b{color:#24405A;font-size:18px}
.job{border-top-color:#E0782F}.job b{color:#24405A}
""",
 js="""(function(){const $=id=>document.getElementById(id);function u(){const r=Math.max(0,+$("clr").value||0),s=+$("cls").value,k=+$("clk").value;
const rows=[["敷金",r*s],["礼金",r*k],["仲介手数料",Math.round(r*.55)],["前家賃（1か月）",r],["火災保険",20000],["鍵交換",16500]];
$("cll").innerHTML=rows.map(x=>`<li><span>${x[0]}</span><span>${x[1].toLocaleString()}円</span></li>`).join("");$("clt").textContent=rows.reduce((a,x)=>a+x[1],0).toLocaleString()+"円"}
["clr","cls","clk"].forEach(i=>$(i).oninput=u);u();})();""",
)
