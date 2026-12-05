"""実店舗デモ：demo-lp/2026-12-05/haga-fudosan-p5w3（お手本 genres/chintai.py の全コピーから作成）
お手本の構造・全セクション・機能は削らない。書き換えるのは末尾の「店舗固有の差し替え」ブロックだけ。
トップ画像・メニュー写真など：お手本の img/ と同じ枚数・配置が自動でコピーされる（ジャンルに合う画像）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "fudosan-chintai", "賃貸仲介", "不動産", 10
RESEARCH = ["LIFULL HOME'S：おとり物件の実態調査（遭遇率が高い・更新時間の表示）", "LIFULL：意図しないおとり物件（成約済みの掲載が残る）", "OCEANS：不動産屋の選び方（地元の老舗・おとり物件に注意）",
            "幻冬舎GOLD：地域密着型の不動産会社の強み（その土地ならではの情報）", "e-estate：仲介と買取のちがい（fudosan-baibai と共通）"]

import json, pathlib
OUT = "demo-lp/2026-12-05/haga-fudosan-p5w3"
TEMPLATE = "chintai"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="23"/><feDisplacementMap in="SourceGraphic" scale="1.2"/></filter>'
 '<symbol id="apt" viewBox="0 0 120 150"><rect x="10" y="20" width="100" height="126" stroke="#24405A" stroke-width="2.5"/><path d="M4 22h112" stroke="#24405A" stroke-width="5"/>'
 + "".join(f'<rect x="{x}" y="{y}" width="20" height="18" fill="#FFF8E7" stroke="#24405A" stroke-width="1.5"/>' for y in (36, 70, 104) for x in (24, 52, 80)) + '</symbol>'
 '<symbol id="key" viewBox="0 0 60 30"><circle cx="12" cy="15" r="9" fill="none" stroke="#24405A" stroke-width="4"/><path d="M21 15h34M46 15v8M54 15v6" stroke="#24405A" stroke-width="4"/></symbol>'
)

hero = ('<svg class="hero-ill" viewBox="0 0 360 260" role="img" aria-label="日の当たるアパートと鍵のイメージイラスト"><rect width="360" height="260" rx="20" fill="#FCE9B8"/><g filter="url(#rough)">'
        '<circle cx="300" cy="56" r="30" fill="#F2A33A"/><path d="M0 220q90-20 180 0t180 0v40H0z" fill="#9CC28E"/>'
        '<use href="#apt" x="40" y="70" width="120" height="150" fill="#fff"/><use href="#apt" x="160" y="40" width="140" height="180" fill="#F6D8A8"/>'
        '<rect x="226" y="180" width="26" height="40" fill="#24405A"/><use href="#key" x="40" y="214" width="70" height="35"/></g></svg>')

calc = sec("calc", "calc", h2("家賃を入れると、<br>初期費用の目安が出ます。", "敷金・礼金は物件ごとにちがいます。ここでは例として計算します。") +
  '<div class="cl"><label class="clr"><span>家賃（管理費こみ）</span><span class="cli"><input type="number" id="clr" value="55000" step="1000" min="20000" inputmode="numeric" aria-label="家賃（円）">円</span></label>'
  '<div class="cls"><label><span>敷金</span><select id="cls"><option value="0">なし</option><option value="1" selected>1か月</option><option value="2">2か月</option></select></label>'
  '<label><span>礼金</span><select id="clk"><option value="0" selected>なし</option><option value="1">1か月</option></select></label></div>'
  '<ul class="cll" id="cll" aria-live="polite"></ul><p class="clt">合計の目安<b id="clt"></b></p></div>'
  '<p class="note">仲介手数料（家賃の0.5か月分＋税）、前家賃1か月、火災保険2万円、鍵交換1.65万円で計算した例です。実際の内訳は、お店の条件に合わせて書き直します。</p>')

C = dict(main="#24405A", main2="#2f5070", paper="#FFF8E7", wood="#FCE9B8", acc="#E0782F", ink="#1f2f3c", gold="#F2A33A", line="#ecdcb6", on="#FFF8E7", sub="#5c6670")
G = dict(
 place=place, title_genre="賃貸・お部屋さがし", description="板橋区・坂下の不動産「羽賀不動産」。空室を確認してからご紹介します。初期費用の内訳も先にお伝えします。",
 fonts_href="https://fonts.googleapis.com/css2?family=M+PLUS+Rounded+1c:wght@500;800&family=BIZ+UDPGothic:wght@400;700&display=swap",
 font_head='"M PLUS Rounded 1c",sans-serif', font_body='"BIZ UDPGothic",sans-serif', name_weight=800, colors=C, radius="14px", rv_menu=True,
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs=defs, area_line="熊本市中央区　学生・単身・ファミリーのお部屋さがし", name_small="まちの不動産", name_big="ひなた",
 catch="空いているお部屋だけを、<br>ご紹介します。", hero=hero, btn2=("#calc", "初期費用を計算"), fixed2=("#reserve", "来店予約"),
 nav=[("#calc", "初期費用", "bag"), ("#menu", "料金", "menu"), ("#first", "流れ", "first"), ("#access", "アクセス", "pin")],
 share_title="まちの不動産 ひなた（熊本）", schema="RealEstateAgent",
 sections=[
  scene("どんなお部屋を、<br>さがしていますか。", "", [("学生", "大学や<br>専門学校の近く", "#first", ICONS["first"]), ("ひとり暮らし", "会社まで<br>通いやすく", "#first", ICONS["seat"]), ("ふたり・家族", "2LDKから<br>一戸建てまで", "#first", ICONS["house"]), ("ペット", "犬・猫と<br>暮らせる部屋", "#first", ICONS["talk"])], style="tile"),
  calc,
  price_table("料金", "すべて税込です。", [
    ("仲介手数料", [("借りる方", "", "家賃の0.55か月分"), ("ご案内・ご相談", "", "無料")]),
    ("そのほか", [("鍵の交換（物件による）", "", "16,500円〜"), ("引っ越し業者のご紹介", "", "無料")])],
    note="仲介手数料は宅地建物取引業法で上限が決められています。宅地建物取引業の免許番号は、ご契約後に記入します。"),
  flow("first", "お部屋さがしの流れ", "", None, "",
       [("ご希望を聞く", "家賃・場所・広さ・入居時期を伺います。"), ("空室の確認", "ご紹介の前に、管理会社に空いているかを確認します。"), ("内見", "車でご案内します。周りのお店や夜の様子もお伝えします。"), ("申し込み・契約", "初期費用の内訳を、紙でお渡しします。"), ("鍵のお渡し", "入居日にお渡しします。")]),
  work("その町に、<br>住んでいる目線で。", '<svg viewBox="0 0 340 200" role="img" aria-label="地図とアパートのイメージイラスト"><rect width="340" height="200" rx="16" fill="#FCE9B8"/><g filter="url(#rough)"><rect x="30" y="30" width="170" height="140" rx="8" fill="#fff" stroke="#24405A" stroke-width="2"/><path d="M30 90h170M110 30v140M60 30l40 140" stroke="#ecdcb6" stroke-width="8"/>'
       '<circle cx="140" cy="70" r="10" fill="#E0782F"/><path d="M140 80l0 10" stroke="#E0782F" stroke-width="3"/><use href="#apt" x="220" y="40" width="96" height="130" fill="#F6D8A8"/></g></svg>',
       [("確かめる", "載せる前に、空いているかを確かめます。"), ("歩く", "駅やスーパーまで、実際に歩いた時間をお伝えします。"), ("伝える", "日当たりや音など、気になるところも正直に。")]),
  greeting("ごあいさつ", ["ネットで見つけた部屋が、", "もう埋まっていた。そんな話をよく聞きます。", "うちでは、空いている部屋だけをご紹介します。", "気軽に相談に来てください。"], "代表・宅地建物取引士", "日向 大輔", None, vertical=False),
  space("店内のご案内", '<svg viewBox="0 0 340 200" role="img" aria-label="店内の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#24405A" stroke-width="2"><rect x="8" y="8" width="324" height="170" rx="10"/>' + "".join(f'<rect x="{x}" y="40" width="80" height="44" rx="6" fill="#FCE9B8"/>' for x in (30, 130)) + '<rect x="240" y="30" width="76" height="70" rx="6"/><rect x="30" y="112" width="180" height="40" rx="6"/><path d="M250 178v-12h50v12" stroke="#E0782F"/></g>'
        '<g font-family="BIZ UDPGothic,sans-serif" font-size="12" fill="#1f2f3c"><text x="70" y="66" text-anchor="middle">相談席</text><text x="170" y="66" text-anchor="middle">相談席</text><text x="278" y="70" text-anchor="middle">キッズ</text><text x="120" y="137" text-anchor="middle">物件資料の棚</text><text x="275" y="158" fill="#E0782F" text-anchor="middle">入口</text></g></svg>',
        [("相談席", "2席。ゆっくりご相談いただけます。"), ("キッズスペース", "お子さま連れでもどうぞ。"), ("駐車場", "店の前に3台。")]),
  review(place, ["初期費用の説明", "周りの環境まで", "空いている部屋だけ"]),
  reserve("来店・内見の予約", "日にち・ご用件・時間を選ぶだけ。", mode="menu", menus=["来店して相談", "内見", "オンライン相談", "契約"], line_text="ご希望に合うお部屋が出たら、LINEでお知らせします。"),
  news([("12月01日", "春の新生活に向けた相談を受け付けています。"), ("11月15日", "ペットと暮らせるお部屋が増えました。"), ("11月01日", "オンラインでの相談を始めました。")], "定休日（水曜）"),
  faq([("初期費用はどれくらいかかりますか？", "家賃のおよそ4〜5か月分が目安です。上の計算もお使いください。"), ("ネットで見た物件を内見できますか？", "空いているか確認して、ご案内します。"), ("保証人がいなくても借りられますか？", None),
       ("遠方からでも契約できますか？", None), ("土日も内見できますか？", None), ("駐車場はありますか？", "店の前に3台あります。")]),
  access(place, "最寄り駅・道順は、お店に確認して記入します", "%E6%9D%B1%E4%BA%AC%E9%83%BD%E6%9D%BF%E6%A9%8B%E5%8C%BA%E5%9D%82%E4%B8%8B1%E4%B8%81%E7%9B%AE12-4%20%E7%BE%BD%E8%B3%80%E4%B8%8D%E5%8B%95%E7%94%A3", title="営業時間・アクセス"),
 ],
 css="""
.fv{background:#FFF8E7;color:#1f2f3c}
.fv .area,.fv .catch{color:#1f2f3c}
.fv h1 .nm{font-size:clamp(84px,26vw,170px);color:#E0782F;white-space:nowrap}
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
.job{border-top-color:#E0782F}.job b{color:#24405A}
""",
 js="""(function(){const $=id=>document.getElementById(id);function u(){const r=Math.max(0,+$("clr").value||0),s=+$("cls").value,k=+$("clk").value;
const rows=[["敷金",r*s],["礼金",r*k],["仲介手数料",Math.round(r*.55)],["前家賃（1か月）",r],["火災保険",20000],["鍵交換",16500]];
$("cll").innerHTML=rows.map(x=>`<li><span>${x[0]}</span><span>${x[1].toLocaleString()}円</span></li>`).join("");$("clt").textContent=rows.reduce((a,x)=>a+x[1],0).toLocaleString()+"円"}
["clr","cls","clk"].forEach(i=>$(i).oninput=u);u();})();""",
)

from sora_conf import apply_sora
apply_sora(globals(), "chintai")

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 anshin={"title": "ご相談の前に", "lead": "はじめての方も、お電話やご来店で気軽に。",
         "tags": ["相談無料", "来店・内見OK", "オンライン相談OK", "駐車場あり（3台）", "キッズスペースあり", "ペット可の物件あり"],
         "rows": [("相談・見積もり", "無料（ご相談・ご案内は無料です）"), ("対応エリア", "板橋区の坂下まわりを中心に（表示例）"),
                  ("お支払い", "仲介手数料は、ご契約の時に現金または振込でお支払いいただきます"), ("駐車場", "店の前に3台"),
                  ("キャンセル規定", "内見は前日までにお電話でご連絡ください。")],
         "notes": ["ご希望の家賃・場所・広さを、ご来店前に教えていただけるとスムーズです。", "物件の空き状況は、ご相談の時点で管理会社に確認します。", "仲介手数料は、宅地建物取引業法の上限の範囲でご案内します。"]},
 kanban={"title": "よく選ばれる、<br>3つのお部屋。", "lead": "ご希望が多い間取りの例です（表示例）。空き状況はご相談の時に確認します。", "tag": "人気の間取り",
         "items": [("1K・学生さん向け", "家賃 42,000円〜", "大学や専門学校まで自転車で通える場所を中心に。", PX(31656143, 900, 900), "お部屋のイメージ写真"),
                   ("1LDK・ひとり暮らし", "家賃 58,000円〜", "広めのキッチンと収納つき。会社まで通いやすい駅の近く。", PX(34134899, 900, 900), "お部屋のイメージ写真"),
                   ("2LDK・ふたり／ファミリー", "家賃 72,000円〜", "スーパーや公園が近く、駐車場つきの物件も。", PX(12955837, 900, 900), "お部屋のイメージ写真")],
         "more": ("#reserve", "希望を伝えて相談する")},
 story={"title": "ご相談から、<br>鍵のお渡しまで。", "lead": "順番にお伝えします。急かすことはありません。", "src": PX(31424880, 900, 600), "alt": "お部屋のイメージ写真",
        "steps": [("ご希望を聞く", "家賃・場所・広さ・入居時期をうかがいます。"), ("空室の確認", "ご紹介の前に、管理会社に空いているかを確認します。"), ("内見", "車でご案内します。周りのお店や夜の様子もお伝えします。"), ("申し込み・契約", "初期費用の内訳を、紙でお渡しします。"), ("鍵のお渡し", "入居日に、鍵をお渡しします。")]},
 fee={"title": "初期費用の、<br>内訳の例", "lead": "家賃55,000円の場合の例です（表示例・税込）。物件ごとに変わります。",
      "rows": [("敷金（1か月）", "55,000円"), ("礼金", "0円〜55,000円"), ("仲介手数料", "30,250円"), ("前家賃（1か月）", "55,000円"), ("火災保険", "20,000円"), ("鍵の交換", "16,500円")],
      "notes": ["上の計算機で、家賃を変えて試せます。", "仲介手数料は、宅地建物取引業法の上限の範囲でご案内します。"]},
 people={"title": "ご案内するのは、<br>この人です。", "lead": "内見の時は、車でご案内します。",
         "items": [{"ini": "T", "role": "担当・宅地建物取引士", "name": "たかさき", "stats": [("12", "年", "賃貸仲介の経験"), ("800", "件", "ご案内した物件の数"), ("2", "つ", "保有する資格")],
                    "quals": ["宅地建物取引士", "賃貸不動産経営管理士"], "msg": "空いている部屋だけを、ご紹介します。"}]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'paper', 'pat': 'blueprint', 'alt': 'dots', 'dark': 'velvet', 'darkpat': 'grid', 'glow': '#ffffff', 'op': '.10'}


# =====================================================================
# 店舗固有の差し替え（ここだけ書き換える。上のお手本の中身は削らない）
#   差し替えてよいもの：店名・地域・ジャンル語・マップ/座標・分かっている住所/電話/営業時間
#   差し替えないもの  ：品書き・価格・店主紹介・強み等のサンプル内容（build が「表示例」注記を付ける）
# =====================================================================
G.update(
    area_line="板橋区・坂下　賃貸仲介",      # FVの小さな地域行
    name_small="",                          # 店名を2行にする時の上の行（不要なら "" ）
    name_big="羽賀不動産",                      # 店名（一番目立たせる）
    title_genre="不動産",
    description="板橋区・坂下の不動産「羽賀不動産」のご案内（営業用サンプル）。",
    share_title="羽賀不動産（不動産）",
)
# お手本の架空店舗の言葉 → この店の言葉（HTML全体を置換。長い語を先に）。名前・地域は build が自動でも置換する
SUBS = []
