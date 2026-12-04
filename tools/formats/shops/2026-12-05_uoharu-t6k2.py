"""実店舗デモ：demo-lp/2026-12-05/uoharu-t6k2（お手本 genres/hanyou.py をもとに、鮮魚の販売店向けに作成）
販売店なので寿司・割烹ではなく汎用（hanyou）を土台にした。料金・品目・文章は表示例。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "other-hanyou", "汎用（例：クリーニング）", "その他", 10
RESEARCH = ["鮮魚店・魚屋の公式サイト（品ぞろえ・予約・受け取りの流れ）", "ホットペッパー・食べログなどの口コミ傾向（鮮度・目利き・相談できる）"]

import json, pathlib
OUT = "demo-lp/2026-12-05/uoharu-t6k2"
TEMPLATE = "hanyou"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="47"/><feDisplacementMap in="SourceGraphic" scale="1"/></filter>'
 '<symbol id="fish" viewBox="0 0 90 60"><path d="M6 30Q28 4 58 16L84 4v52L58 44Q28 56 6 30z" stroke="#24524A" stroke-width="2"/><circle cx="20" cy="27" r="3" fill="#24524A" stroke="none"/><path d="M34 18q8 12 0 24M46 20q8 10 0 20" fill="none" stroke="#24524A" stroke-width="2"/></symbol>'
 '<symbol id="bubble" viewBox="0 0 40 40"><circle cx="20" cy="20" r="16" fill="#fff" stroke="#24524A" stroke-width="2"/><path d="M10 16q2-6 8-8" stroke="#9fd0c3" stroke-width="3" fill="none"/></symbol>'
 '<symbol id="ice" viewBox="0 0 40 40"><rect x="6" y="6" width="28" height="28" rx="5" fill="#fff" stroke="#24524A" stroke-width="2"/><path d="M12 14l8-4" stroke="#9fd0c3" stroke-width="3" fill="none"/></symbol>'
)

hero = ('<svg class="hero-ill" viewBox="0 0 360 260" role="img" aria-label="氷の上に並んだ魚のイメージイラスト"><rect width="360" height="260" rx="24" fill="#DDF0EA"/><g filter="url(#rough)">'
        '<rect x="20" y="150" width="320" height="70" rx="10" fill="#fff" stroke="#24524A" stroke-width="3"/>'
        + "".join(f'<use href="#ice" x="{x}" y="{y}" width="30" height="30"/>' for x, y in [(34,162),(110,176),(190,164),(270,176)])
        + "".join(f'<use href="#fish" x="{x}" y="{y}" width="96" height="64" fill="{c}"/>' for x, y, c in [(24,70,"#BFE3F2"),(130,52,"#F7E3B5"),(236,74,"#F5C6C0")])
        + '<use href="#bubble" x="300" y="30" width="30" height="30"/><use href="#bubble" x="28" y="26" width="22" height="22"/><path d="M0 236h360" stroke="#24524A" stroke-width="3"/></g></svg>')

YK = [("fish", "本日の刺身（1パック）", 580, 1), ("fish", "切り身（2切れ）", 480, 1), ("fish", "干物（3枚）", 880, 1), ("fish", "煮魚用の丸ごと一尾", 1200, 1), ("fish", "刺身盛り合わせ（2〜3人前）", 1980, 1), ("fish", "お祝い・集まり用の盛り合わせ", 4400, 2)]
yoken = sec("hayami", "hayami", h2("ほしい魚を選ぶと、<br>料金の目安が出ます。", "数は＋と－で変えられます。") +
  '<div class="hy"><ul class="hyl">' + "".join(f'<li data-p="{p}" data-d="{d}"><span class="hyn">{n}<small>{p:,}円〜</small></span><span class="hyc"><button type="button" aria-label="{n}をへらす">−</button><output>0</output><button type="button" aria-label="{n}をふやす">＋</button></span></li>' for k, n, p, d in YK) + '</ul>'
  '<div class="hyr" aria-live="polite"><p>料金の目安<b id="hyp">0円</b></p><p>お取り置き<b id="hyd">—</b></p></div></div>'
  '<p class="note">品目と料金は表示例です（税込）。魚はその日の仕入れで変わります。前日までにご連絡いただければ、取り置きます。</p>')

C = dict(main="#24524A", main2="#2e6359", paper="#F8FBF9", wood="#DDF0EA", acc="#E8833A", ink="#1d332f", gold="#9fd0c3", line="#d6e6e0", on="#F8FBF9", sub="#58686a")
G = dict(
 place=place, title_genre="鮮魚・刺身・干物", description="戸田市・喜沢の鮮魚店「魚春」のご案内（営業用サンプル）。その日の魚を、おろし方の相談もできる販売店です。",
 fonts_href="https://fonts.googleapis.com/css2?family=M+PLUS+Rounded+1c:wght@500;800&family=BIZ+UDPGothic:wght@400;700&display=swap",
 font_head='"M PLUS Rounded 1c",sans-serif', font_body='"BIZ UDPGothic",sans-serif', name_weight=800, colors=C, radius="14px", rv_menu=False,
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs=defs, area_line="戸田市・喜沢　鮮魚の店", name_small="", name_big="魚春",
 catch="その日の魚を、<br>お好みの形でお渡しします。", hero=hero, btn2=("#hayami", "品ぞろえと料金"), fixed2=("#hayami", "料金"),
 nav=[("#hayami", "料金", "bag"), ("#menu", "サービス", "menu"), ("#first", "ご利用の流れ", "first"), ("#access", "アクセス", "pin")],
 share_title="魚春（戸田市の鮮魚店）", schema="FishStore",
 sections=[
  scene("こんな時に、<br>使ってください。", "", [("夕食に", "今日の魚を<br>相談して選ぶ", "#hayami", ICONS["bag"]), ("おろし方", "さばく・切る<br>お声がけください", "#first", ICONS["talk"]), ("お祝い", "盛り合わせを<br>前日までに", "#hayami", ICONS["cal"]), ("贈り物", "干物などを<br>ご相談ください", "#hayami", ICONS["house"])], style="tile"),
  yoken,
  price_table("そのほかのサービス", "すべて税込です。表示例です。", [
    ("お魚の下ごしらえ", [("三枚おろし", "", "無料"), ("刺身用に切る", "", "無料"), ("内臓・うろこ取り", "", "無料")]),
    ("お取り置き・ご予約", [("前日までのお取り置き", "お電話で", "無料"), ("お祝い用の盛り合わせ", "前日まで", "ご相談")])],
    note="取り扱いの魚・料金・サービスは、お店に確認して書き直します。"),
  flow("first", "はじめての方へ", "", None, "",
       [("のぞいてみる", "店頭に並ぶ、その日の魚をご覧ください。"), ("相談する", "食べ方や人数を伝えると、合う魚を教えます。"), ("さばいてもらう", "おろし方・切り方を希望に合わせます。"), ("持ち帰る", "保冷してお渡しします。")]),
  work("魚を選ぶ時に、<br>いっしょに見ます。", '<svg viewBox="0 0 340 200" role="img" aria-label="店頭で魚を選ぶイメージイラスト"><rect width="340" height="200" fill="#DDF0EA"/><g filter="url(#rough)"><rect x="20" y="130" width="300" height="40" fill="#fff" stroke="#24524A" stroke-width="2.5"/><use href="#fish" x="50" y="70" width="110" height="74" fill="#BFE3F2"/><use href="#fish" x="170" y="80" width="100" height="66" fill="#F7E3B5"/><use href="#ice" x="274" y="136" width="30" height="30"/><use href="#ice" x="30" y="136" width="30" height="30"/></g></svg>',
       [("見る", "目と身の張りを見て、その日いいものを選びます。"), ("聞く", "食べ方・人数・好みを聞いてから、おすすめを出します。"), ("さばく", "おろし方や切り方は、希望に合わせます。")]),
  greeting("ごあいさつ", ["その日の魚を、", "いちばんいい状態で", "お渡ししたいと思っています。", "食べ方は気軽に", "相談してください。"], "店主", "（お名前）", None, vertical=False, kari="仮の文章です。ご契約時に、店主のお言葉で書き直します。"),
  space("店内のご案内", '<svg viewBox="0 0 340 200" role="img" aria-label="店内の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#24524A" stroke-width="2"><rect x="8" y="8" width="324" height="170" rx="12"/><rect x="24" y="40" width="200" height="40" rx="6" fill="#DDF0EA"/><rect x="24" y="110" width="200" height="34" rx="6"/><rect x="250" y="80" width="64" height="80" rx="6"/><path d="M80 178v-12h60v12" stroke="#E8833A"/></g>'
        '<g font-family="BIZ UDPGothic,sans-serif" font-size="12" fill="#1d332f"><text x="124" y="64" text-anchor="middle">鮮魚ケース</text><text x="124" y="132" text-anchor="middle">会計カウンター</text><text x="282" y="124" text-anchor="middle">仕込み場</text><text x="110" y="158" fill="#E8833A" text-anchor="middle">入口</text></g></svg>',
        [("店頭の魚", "その日の仕入れで、並ぶ魚が変わります。"), ("仕込み場", "おろし方・切り方をその場で行います。"), ("お渡し", "保冷してお渡しします。")]),
  review(place, ["鮮度がいい", "相談しやすい", "さばいてくれる"]),
  reserve("お取り置きのご予約", "前日までにご連絡いただければ、取り置きます。", mode="people", line_text="入荷のお知らせや、臨時休業をお届けします。"),
  news([("12月01日", "年末の盛り合わせのご予約を承ります（表示例）。"), ("11月15日", "冬の魚が入り始めました（表示例）。"), ("11月01日", "年末年始の営業日のご案内（表示例）。")], "定休日"),
  faq([("どんな魚がありますか？", "その日の仕入れで変わります。お電話でお問い合わせください。"), ("魚をさばいてもらえますか？", None), ("前日までに取り置きできますか？", "はい、お電話でご連絡ください。"),
       ("お祝い用の盛り合わせは頼めますか？", None), ("カードや電子マネーは使えますか？", None), ("駐車場はありますか？", None)]),
  access(place, "戸田市・喜沢にあります", "%E6%88%B8%E7%94%B0%E5%B8%82%E5%96%9C%E6%B2%A2", title="営業時間・アクセス"),
 ],
 css="""
.fv{background:#F8FBF9;color:#1d332f}
.fv .area,.fv .catch{color:#1d332f}
.fv h1 .nm{font-size:clamp(84px,26vw,170px);color:#24524A;white-space:nowrap}
.fv .status{background:#fff;border-color:#d6e6e0}.fv .btn.line{color:#1d332f;border-color:#1d332f}.fv .cap{color:#58686a}
.tile a{background:#fff;border:2px solid #DDF0EA}
.hayami{background:#fff}
.hy{background:#DDF0EA;border-radius:16px;padding:14px;margin-top:18px}
.hyl{list-style:none;padding:0;margin:0;display:grid;gap:8px}
.hyl li{display:flex;justify-content:space-between;align-items:center;gap:10px;background:#fff;border-radius:12px;padding:8px 10px 8px 14px}
.hyn{font-weight:700;line-height:1.4}.hyn small{display:block;font-weight:400;color:#58686a}
.hyc{display:flex;align-items:center;gap:6px}
.hyc button{width:44px;height:44px;border-radius:50%;border:2px solid #24524A;background:#fff;font:700 20px sans-serif;color:#24524A;cursor:pointer}
.hyc output{min-width:24px;text-align:center;font:800 20px "M PLUS Rounded 1c",sans-serif}
.hyr{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:12px}
.hyr p{margin:0;background:#24524A;color:#fff;border-radius:12px;padding:10px 12px;font-size:13px}
.hyr b{display:block;font:800 22px "M PLUS Rounded 1c",sans-serif;color:#fff}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.menu{background:#DDF0EA}
.job{border-top-color:#E8833A}.job b{color:#24524A}
""",
 js="""(function(){const L=[...document.querySelectorAll(".hyl li")],W="日月火水木金土";
function u(){let s=0,m=0;L.forEach(li=>{const n=+li.querySelector("output").value;s+=n*+li.dataset.p;if(n)m=Math.max(m,+li.dataset.d)});
document.getElementById("hyp").textContent=s.toLocaleString()+"円";if(!m){document.getElementById("hyd").textContent="—";return}
const d=new Date(Date.now()+9*36e5);d.setUTCDate(d.getUTCDate()+m);document.getElementById("hyd").textContent=`${d.getUTCMonth()+1}/${d.getUTCDate()}（${W[d.getUTCDay()]}）以降`}
L.forEach((li,i)=>{const o=li.querySelector("output");o.value=i===0?1:0;const[b1,b2]=li.querySelectorAll("button");b1.onclick=()=>{o.value=Math.max(0,+o.value-1);u()};b2.onclick=()=>{o.value=+o.value+1;u()}});u();})();""",
)

from sora_conf import apply_sora
from sora_conf import CONF
CONF["uoharu"] = dict(CONF["hanyou"], hero=30055277, photos=[29307537, 19443554, 28687366, 29969426, 30055277],
    alt="値札と魚が並ぶ鮮魚店の店頭のイメージ写真", eyebrow="FRESH FISH — YOUR LOCAL SHOP", tate="その日の魚を、その日のうちに。",
    wm={'scene': 'Welcome', 'hayami': 'Guide', 'menu': 'Menu', 'access': 'Welcome'},
    str=[("仕入れ", "その日の魚を、<br>目で見て選ぶ。", "毎日の仕入れで、並ぶ魚が変わります。<br>旬の魚を、お店でご覧ください。", 2, "氷の上に並んだ魚のイメージ写真"),
         ("相談", "食べ方に合わせて、<br>選びます。", "人数や食べ方をお聞きして、合う魚をご案内します。<br>おろし方・切り方もご相談ください。", 3, "鮮魚ケースのイメージ写真"),
         ("鮮度", "冷たいまま、<br>お渡しします。", "保冷してお渡しします。<br>前日までのお取り置きもできます（表示例）。", 4, "氷の上の魚のイメージ写真")])
apply_sora(globals(), "uoharu")


from sora_conf import PX
G["kata"] = dict(
 people={"title": "お店に立つのは、<br>この人です。", "lead": "紹介の内容は表示例です。ご契約時に、店主の実際の紹介に書き直します。",
         "items": [{"ini": "店", "role": "店主", "name": "（お名前）", "stats": [("毎朝", "", "魚を見て仕入れます"), ("相談", "", "食べ方・おろし方をお聞きします"), ("前日", "", "までのお取り置きOK")],
                    "quals": ["鮮魚の販売"], "msg": "その日の魚を、いちばんいい状態でお渡しします。"}]},
 slider={"title": "店頭のイメージ", "lead": "写真はイメージです。横にスワイプできます。",
         "items": [(PX(19443554, 800, 1000), "氷の上に並んだ魚のイメージ写真", "氷の上の魚（イメージ）"), (PX(28687366, 800, 1000), "鮮魚ケースのイメージ写真", "鮮魚ケース（イメージ）"),
                   (PX(29307537, 800, 1000), "並べて売られている魚のイメージ写真", "並べて販売する魚（イメージ）"), (PX(30055277, 800, 1000), "値札と魚が並ぶ店頭のイメージ写真", "店頭の売り場（イメージ）")]},
 story={"title": "ご利用は、<br>4つの流れです。", "lead": "お取り置きから、お受け取りまでの流れです（表示例）。",
        "steps": [("ご連絡", "前日までにお電話で、ほしい魚と人数をお伝えします。"), ("取り置き", "当日の仕入れで、ご希望に近い魚を用意します。"),
                  ("さばく", "おろし方・切り方は、希望に合わせます。"), ("お受け取り", "保冷してお渡しします。")]},
 anshin={"title": "ご利用の前に", "lead": "内容は表示例です。お店に確認して書き直します。",
         "tags": ["相談OK", "さばきOK", "お取り置きOK", "お一人でもOK"],
         "rows": [("相談", "無料"), ("対応エリア", "戸田市・喜沢"), ("お支払い", "お店に確認します"), ("営業時間", "お店に確認します")],
         "notes": ["魚はその日の仕入れで変わります。", "お取り置きは、前日までにご連絡ください。"]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'soft', 'pat': 'dots', 'alt': 'waves', 'dark': 'velvet', 'glow': '#ffffff', 'op': '.10'}


# =====================================================================
# 店舗固有の差し替え（ここだけ書き換える。上のお手本の中身は削らない）
#   差し替えてよいもの：店名・地域・ジャンル語・マップ/座標・分かっている住所/電話/営業時間
#   差し替えないもの  ：品書き・価格・店主紹介・強み等のサンプル内容（build が「表示例」注記を付ける）
# =====================================================================
G.update(
    area_line="戸田市・喜沢　鮮魚の店",      # FVの小さな地域行
    name_small="",                          # 店名を2行にする時の上の行（不要なら "" ）
    name_big="魚春",                      # 店名（一番目立たせる）
    title_genre="鮮魚・刺身・干物",
    description="戸田市・喜沢の鮮魚店「魚春」のご案内（営業用サンプル）。",
    share_title="魚春（戸田市の鮮魚店）",
)
# お手本の架空店舗の言葉 → この店の言葉（HTML全体を置換。長い語を先に）。名前・地域は build が自動でも置換する
SUBS = []
