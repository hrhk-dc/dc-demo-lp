"""実店舗デモ：demo-lp/2026-11-08/menya-tokishige-at15（お手本 genres/ramen.py から作成）
文章はすべてお店に合わせて書き換えること。お手本の架空店舗の内容を残さない。
トップ画像：Geminiで作った画像を OUT/img/hero-wide.webp（16:9）・hero-tall.webp（縦長）に置くと自動で使う。
ほかの写真：photo("https://images.unsplash.com/…", "説明") を svg の代わりに渡す（出典は place.json の images）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "food-ramen", "ラーメン・中華そば", "飲食店", 30
RESEARCH = ["一蘭（オーダー用紙）", "一風堂（期間限定・替玉）", "中華そば 勝本", "中華そば You Lee", "ほっこり中華そば もつけ", "中華そば らんまん",
            "中華そば 一星", "幸ちゃんラーメン", "七八（社内参考画像）", "麺屋時茂（DCデモ）"]

import json, pathlib
OUT = "demo-lp/2026-11-08/menya-tokishige-at15"
TEMPLATE = "ramen"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

rai = "".join(f'<path d="M{x} 0h10v10h-6v-4h-2v8h12v-14" />' for x in range(0, 1, 1))
defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="2"/></filter>'
 '<radialGradient id="gSoup" cx=".45" cy=".4" r=".7"><stop offset="0" stop-color="#C98A44"/><stop offset="1" stop-color="#7A4219"/></radialGradient>'
 '<linearGradient id="gBowlW" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#d9d0bf"/><stop offset=".45" stop-color="#fffaf0"/><stop offset="1" stop-color="#cbbfa9"/></linearGradient>'
 '<radialGradient id="gChashu" cx=".45" cy=".4" r=".7"><stop offset="0" stop-color="#E9B98C"/><stop offset=".7" stop-color="#B9754A"/><stop offset="1" stop-color="#7C3E1E"/></radialGradient>'
 '<radialGradient id="gYolk" cx=".45" cy=".45"><stop offset="0" stop-color="#F7A62A"/><stop offset="1" stop-color="#D9781A"/></radialGradient>'
 '<linearGradient id="gPot" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8f979c"/><stop offset=".4" stop-color="#e9edef"/><stop offset="1" stop-color="#7b8287"/></linearGradient>'
 '<pattern id="raimon" width="24" height="16" patternUnits="userSpaceOnUse"><path d="M2 14V2h12v8H8V6h2" fill="none" stroke="#C8322B" stroke-width="2"/><path d="M14 14h8V2" fill="none" stroke="#C8322B" stroke-width="2"/></pattern>'
 # 丼（外側・雷紋の帯）
 '<symbol id="don" viewBox="0 0 300 200"><ellipse cx="150" cy="186" rx="86" ry="10" fill="#000" opacity=".18"/><path d="M10 70c0 70 60 116 140 116s140-46 140-116z" fill="url(#gBowlW)" stroke="#161413" stroke-width="3"/>'
 '<path d="M24 104c20 38 66 62 126 62s106-24 126-62" fill="none" stroke="url(#raimon)" stroke-width="16"/><path d="M110 186h80v8h-80z" fill="#d6ccb9" stroke="#161413" stroke-width="2"/>'
 '<ellipse cx="150" cy="70" rx="140" ry="44" fill="#fffaf0" stroke="#161413" stroke-width="3"/><ellipse cx="150" cy="72" rx="126" ry="36" fill="url(#gSoup)"/></symbol>'
 '<symbol id="men" viewBox="0 0 300 200">' + "".join(f'<path d="M{70+i*14} {60+(i%2)*4}q7 8 0 16t0 16" fill="none" stroke="#F2D27A" stroke-width="5" stroke-linecap="round"/>' for i in range(11)) + '</symbol>'
 '<symbol id="abura" viewBox="0 0 300 200">' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.6}" fill="#F6D27A" opacity=".55"/>' for x, y, r in [(70,64,5),(96,90,4),(230,60,6),(214,94,4),(120,52,3),(190,100,3),(250,80,4),(60,84,3)]) + '</symbol>'
 f'<symbol id="chashu" viewBox="0 0 300 200"><path d="{blob(196,64,34,22,10,.08,3)}" fill="url(#gChashu)" stroke="#7C3E1E" stroke-width="1.5"/><path d="M174 60q20 10 44 0" stroke="#fff" stroke-opacity=".45" stroke-width="3" fill="none"/><path d="{blob(222,84,30,18,10,.08,4)}" fill="url(#gChashu)" stroke="#7C3E1E" stroke-width="1.5"/></symbol>'
 '<symbol id="nori" viewBox="0 0 300 200"><path d="M70 30l40-6 6 54-40 6z" fill="#1d2a1d" stroke="#0f160f"/><path d="M80 36l24-3" stroke="#3b5236" stroke-width="2"/></symbol>'
 '<symbol id="naruto" viewBox="0 0 300 200"><ellipse cx="128" cy="96" rx="16" ry="11" fill="#fff" stroke="#ddd"/><path d="M118 96q4-6 10-3t2 7-8 1" fill="none" stroke="#E5536A" stroke-width="2.4"/></symbol>'
 '<symbol id="menma" viewBox="0 0 300 200">' + "".join(f'<rect x="{x}" y="{y}" width="22" height="7" rx="2" fill="#C69A55" transform="rotate({a} {x} {y})"/>' for x, y, a in [(150,40,-10),(160,50,8),(146,54,-4)]) + '</symbol>'
 '<symbol id="tama" viewBox="0 0 300 200"><ellipse cx="100" cy="74" rx="18" ry="13" fill="#fff8ec" stroke="#d8cbb0"/><ellipse cx="100" cy="74" rx="10" ry="8" fill="url(#gYolk)"/><ellipse cx="82" cy="90" rx="17" ry="12" fill="#fff8ec" stroke="#d8cbb0"/><ellipse cx="82" cy="90" rx="9" ry="7" fill="url(#gYolk)"/></symbol>'
 '<symbol id="negi" viewBox="0 0 300 200">' + "".join(f'<rect x="{x}" y="{y}" width="7" height="5" rx="1.5" fill="{c}"/>' for x, y, c in [(150,74,"#5E9A3A"),(160,80,"#8EC062"),(142,84,"#5E9A3A"),(168,72,"#8EC062"),(154,90,"#5E9A3A"),(136,76,"#8EC062"),(172,88,"#5E9A3A"),(146,96,"#8EC062")]) + '</symbol>'
 '<symbol id="pot" viewBox="0 0 120 130"><rect x="10" y="20" width="100" height="100" rx="6" fill="url(#gPot)" stroke="#3b4044" stroke-width="2"/><ellipse cx="60" cy="20" rx="50" ry="10" fill="#5e3a1c" stroke="#3b4044" stroke-width="2"/><rect x="0" y="40" width="12" height="8" rx="3" fill="#3b4044"/><rect x="108" y="40" width="12" height="8" rx="3" fill="#3b4044"/></symbol>'
 '<symbol id="kenbaiki" viewBox="0 0 160 200"><rect x="6" y="6" width="148" height="188" rx="8" fill="#E6E2D8" stroke="#161413" stroke-width="3"/><rect x="18" y="18" width="124" height="22" fill="#161413"/><text x="80" y="34" text-anchor="middle" font-size="12" fill="#F2C230" font-family="sans-serif">食券</text>'
 + "".join(f'<rect x="{18+c*42}" y="{50+r*26}" width="38" height="20" rx="3" fill="{"#C8322B" if (r, c) == (0, 0) else "#fff"}" stroke="#161413" stroke-width="1.5"/>' for r in range(4) for c in range(3)) +
 '<rect x="40" y="160" width="80" height="16" rx="3" fill="#161413"/><rect x="60" y="172" width="40" height="4" fill="#F2C230"/></symbol>'
)

def bowl(label, parts, extra="", cls=""):
    u = "".join(f'<use href="#{p}" id="b-{p}"/>' if cls else f'<use href="#{p}"/>' for p in parts)
    return f'<svg viewBox="0 0 300 200" role="img" aria-label="{label}のイメージイラスト"{cls}><g filter="url(#rough)"><use href="#don"/>{u}</g>{extra}</svg>'

steam = '<g class="steam" fill="none" stroke="#fff" stroke-opacity=".6" stroke-width="3"><path d="M120 30q-8-12 0-24t0-24"/><path d="M160 26q-8-12 0-24t0-24"/><path d="M200 30q-8-12 0-24t0-24"/></g>'
hero = ('<svg class="hero-ill" viewBox="0 0 360 280" role="img" aria-label="黄色い丸の前に置かれた、中華そばの丼のイメージイラスト"><circle cx="180" cy="130" r="120" fill="#F2C230"/>'
        '<circle cx="180" cy="130" r="120" fill="none" stroke="#161413" stroke-width="3"/><g transform="translate(20 70)"><g filter="url(#rough)"><use href="#don" width="320" height="213"/>'
        + "".join(f'<use href="#{p}" width="320" height="213"/>' for p in ["men", "abura", "chashu", "menma", "naruto", "tama", "negi", "nori"]) +
        '</g></g><g transform="translate(20 40)">' + steam + '</g><text x="336" y="24" font-family="Dela Gothic One,sans-serif" font-size="22" fill="#C8322B" writing-mode="vertical-rl" style="writing-mode:vertical-rl">鶏と煮干し</text></svg>')

work_svg = ('<svg viewBox="0 0 340 200" role="img" aria-label="寸胴鍋でスープを炊くイメージイラスト"><rect width="340" height="200" fill="#161413"/><g filter="url(#rough)"><use href="#pot" x="30" y="40" width="130" height="140"/><use href="#pot" x="180" y="60" width="110" height="120"/>'
            '<path d="M20 186h300" stroke="#C8322B" stroke-width="6"/><rect x="40" y="176" width="110" height="10" fill="#333"/><rect x="190" y="176" width="90" height="10" fill="#333"/>'
            '<circle cx="70" cy="190" r="6" fill="#F06A2A"/><circle cx="110" cy="190" r="6" fill="#F06A2A"/><circle cx="235" cy="190" r="6" fill="#F06A2A"/></g>'
            '<g class="steam" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="3"><path d="M80 40q-8-12 0-24t0-24"/><path d="M120 44q-8-12 0-24t0-24"/><path d="M236 60q-8-12 0-24t0-24"/></g>'
            '<text x="300" y="30" font-family="Dela Gothic One,sans-serif" font-size="20" fill="#F2C230" style="writing-mode:vertical-rl">毎朝炊く</text></svg>')

ken_svg = ('<svg viewBox="0 0 320 200" role="img" aria-label="券売機のイメージイラスト"><g filter="url(#rough)"><use href="#kenbaiki" x="20" y="0" width="160" height="200"/>'
           '<rect x="200" y="60" width="90" height="40" rx="3" fill="#fff" stroke="#161413" stroke-width="2" transform="rotate(-8 245 80)"/><text x="245" y="86" text-anchor="middle" font-size="14" font-family="sans-serif" fill="#161413" transform="rotate(-8 245 80)">中華そば</text>'
           '<path d="M180 120q30-10 40-40" fill="none" stroke="#C8322B" stroke-width="3" stroke-dasharray="6 5"/></g></svg>')

plan_svg = ('<svg viewBox="0 0 340 210" role="img" aria-label="店内の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#161413" stroke-width="2"><rect x="8" y="8" width="324" height="190"/>'
            '<rect x="30" y="26" width="200" height="40" fill="#F2C230" opacity=".35"/><path d="M30 66h200"/><rect x="250" y="26" width="64" height="44" fill="#efe6d4"/><rect x="250" y="90" width="64" height="44" fill="#efe6d4"/><rect x="40" y="130" width="60" height="50" fill="#e6e2d8"/><path d="M250 198v-14h50v14" stroke="#C8322B"/></g>'
            '<path d="M42 80h176" stroke="#161413" stroke-width="16" stroke-linecap="round" stroke-dasharray="0 25"/><path d="M42 80h176" stroke="#fff" stroke-width="12" stroke-linecap="round" stroke-dasharray="0 25"/>'
            '<g font-family="Zen Kaku Gothic New,sans-serif" font-size="12" fill="#161413"><text x="130" y="50" text-anchor="middle">厨房</text><text x="130" y="108" text-anchor="middle">カウンター 8席</text><text x="282" y="52" text-anchor="middle">4名</text><text x="282" y="116" text-anchor="middle">4名</text><text x="70" y="160" text-anchor="middle">券売機</text><text x="275" y="178" text-anchor="middle" fill="#C8322B">入口</text></g></svg>')

OPTS = [("麺のかたさ", "katasa", ["やわめ", "ふつう", "かため"]), ("味の濃さ", "koisa", ["うすめ", "ふつう", "こいめ"]), ("油の量", "abura", ["少なめ", "ふつう", "多め"])]
konomi = sec("konomi", "konomi", h2("好みの一杯を、<br>えらんでみる。", "麺のかたさ・味の濃さ・油の量と、トッピングを選ぶと、丼の絵が変わります。") +
  '<div class="kgrid"><div class="kbowl">' + bowl("選んだ好みの一杯", ["men", "abura", "chashu", "menma", "naruto", "tama", "negi", "nori"], cls=' id="kb"') + '</div><div class="kopts">' +
  "".join(f'<fieldset><legend>{l}</legend>' + "".join(f'<label><input type="radio" name="{n}" value="{v}"{" checked" if v == "ふつう" else ""}><span>{v}</span></label>' for v in vs) + "</fieldset>" for l, n, vs in OPTS) +
  '<fieldset><legend>トッピング</legend>' + "".join(f'<label><input type="checkbox" name="top" value="{k}"{" checked" if k in ("chashu","menma","naruto","nori") else ""}><span>{v}</span></label>' for k, v in [("tama", "味玉 +120円"), ("negi", "ねぎ増し +100円"), ("chashu", "チャーシュー"), ("nori", "のり"), ("menma", "メンマ"), ("naruto", "なると")]) +
  '</fieldset><p class="kout" id="kout" aria-live="polite"></p></div></div><p class="note">好みの調整ができるかどうかは、お店に確認して記入します（表示はイメージです）。</p>')

C = dict(main="#161413", main2="#2A2420", paper="#F4EEDF", wood="#F2C230", acc="#C8322B", ink="#161413", gold="#F2C230", line="#d6cbb2", on="#F4EEDF", sub="#5f564a")

def U(i, w=900, h=600):
    return f"https://images.unsplash.com/{i}?auto=format&fit=crop&w={w}&h={h}&q=70"
HERO = dict(wide=U("photo-1526318896980-cf78c088247c", 1600, 900), tall=U("photo-1526318896980-cf78c088247c", 900, 1200), alt="湯気の立つラーメンのイメージ写真")
SORA = dict(eyebrow="MENYA TOKISHIGE — TORI PAITAN RAMEN", tate="炊き上げた、鶏白湯。",
            marquee=["鶏白湯らーめん", "醤油と塩の2種類", "草加市・高砂", "木曜定休"],
            wm={"scene": "Ramen", "menu": "Tori Paitan", "soup": "Soup", "access": "Welcome"}, dark="#161413")

SP = [("鶏白湯らーめん（醤油）", "強火で長時間炊き上げた鶏白湯スープ。（オーナーの投稿をもとにしています）"),
      ("鶏白湯らーめん（塩）", "手羽先からとった、トロトロの鶏白湯スープに、生野菜を盛り付けた一杯。（オーナーの投稿をもとにしています）")]
soup = sec("soup", "soup", h2("醤油か、塩か。", "2つのスープから選べます。ボタンで切り替えてみてください。") +
  '<div class="sp"><div class="spb" role="group" aria-label="スープを選ぶ"><button type="button" aria-pressed="true" data-k="0">醤油</button><button type="button" aria-pressed="false" data-k="1">塩</button></div>'
  '<div class="spo"><div class="spi"><div class="spimg on" data-i="0">' + photo(U("photo-1773817728546-f1a6c392d0f0"), "卵と青ねぎをのせた醤油ラーメンのイメージ写真", 900, 600) + '</div>'
  '<div class="spimg" data-i="1">' + photo(U("photo-1612927601601-6638404737ce"), "半分に切った卵とねぎをのせた塩ラーメンのイメージ写真", 900, 600) + '</div></div>'
  '<div><b id="spn">' + SP[0][0] + '</b><p id="spd">' + SP[0][1] + '</p></div></div></div>'
  '<p class="cap">※写真はイメージです。ご契約後、お店の写真に差し替えます。</p><p class="note">内容は、お店の実際のメニューに合わせて書き直します。</p>')

G = dict(
 place=place, hero=hero, hero_img=HERO, title_genre="ラーメン・鶏白湯", description="埼玉県草加市高砂の「麺屋時茂 草加本店」。強火で長時間炊き上げた鶏白湯スープのラーメン。醤油と塩から選べます。木曜定休。",
 fonts_href="", font_head='"Shippori Mincho",serif', font_body='"Noto Serif JP",serif', font_name='"Shippori Mincho",serif', name_weight=700, colors=C,
 tex=dict(paper=noise(.4,.33,.2,.10,".9",7), wood=noise(.3,.2,0,.12,".9",9), main=dots("#F2C230", .07, 14, 1.2), alt=grid("#161413", .05, 22)),
 defs=defs, area_line="草加市・高砂　鶏白湯ラーメン", name_small="鶏白湯ラーメン", name_big="麺屋時茂",
 catch="強火で長時間、<br>鶏白湯を炊き上げた一杯。<br>醤油と塩から選べます。", btn2=("#menu", "品書きを見る"), fixed2=("#reserve", "予約"),
 nav=[("#menu", "品書き", "menu"), ("#soup", "スープ", "first"), ("#reserve", "ご予約", "cal"), ("#access", "営業時間", "pin")],
 share_title="麺屋時茂 草加本店（草加市のラーメン）", schema="Restaurant",
 sections=[
  scene("どんな一杯に<br>しますか。", "はじめてなら鶏白湯の醤油。食べ比べなら塩も。", [("はじめてなら", "鶏白湯<br>らーめん", "#menu"), ("好みで", "醤油と塩を<br>えらぶ", "#soup"), ("食べ比べ", "2つの味を<br>楽しむ", "#soup"), ("ご来店前に", "営業時間を<br>確認", "#access")], style="tile"),
  menu_cards("品書き", "オーナーの投稿などで紹介されている、お店の看板です。", [
    ("鶏白湯らーめん（醤油）", "", "看板", "強火で長時間炊き上げた鶏白湯スープ", photo(U("photo-1773817728546-f1a6c392d0f0"), "卵と青ねぎをのせた醤油ラーメンのイメージ写真", 900, 600)),
    ("鶏白湯らーめん（塩）", "", None, "手羽先からとったトロトロのスープに、生野菜を盛り付け", photo(U("photo-1772217261042-0175d0b2fcb0"), "豚肉と卵をのせたラーメンのイメージ写真", 900, 600)),
    ("鶏白湯つけ麺", "", None, "ネット記事に記載あり。現在の提供はお店にご確認ください", photo(U("photo-1706128999187-327ac1ef054e"), "木のテーブルに置かれた麺と具材のボウルのイメージ写真", 900, 600))],
    None, note="価格は未確認のため載せていません。実際のメニュー・料金は、店頭・お電話でご確認ください。", cols=3),
  soup,
  work("鶏を、<br>強火で炊き上げる。", photo(U("photo-1734313276354-75c96b3c0c36"), "箸と卵をのせたラーメンのイメージ写真", 900, 600), [("炊く", "強火で長時間、鶏白湯のスープを炊き上げているという紹介があります。"), ("塩", "塩は、手羽先からとったトロトロのスープに生野菜を盛り付けるとのことです。"), ("選ぶ", "醤油と塩の2種類から選べ、食べ比べも楽しめます。")], "内容は、お店の実際のやり方に合わせて書き直します。"),
  greeting("ごあいさつ", ["鶏白湯のスープを、", "強火でじっくり炊き上げています。", "醤油と塩、食べ比べも楽しんでください。", "近くに来たら、どうぞ一杯。"], "店主", "麺屋時茂", None, vertical=False),
  reserve("ご来店のご予約", "日にち・人数・時間を選ぶだけのイメージです。実際にご予約を受け付けるかどうかは、お店のご方針に合わせます。", line_text="今日のスープの状況や、臨時休業をお知らせ。"),
  news([("12月01日", "年末年始の営業日をお知らせします。"), ("11月20日", "限定メニューをお知らせします。"), ("11月01日", "営業時間の変更は、ここでお知らせします。")], "店休日（毎週木曜）"),
  faq([("定休日はいつですか？", "木曜日と表示されています（Googleマップ）。祝日の営業は、お店にご確認ください。"), ("営業時間を教えてください", "11:00〜15:00、17:30〜22:00と表示されています（Googleマップ）。"),
       ("醤油と塩、どちらがおすすめですか？", "どちらも鶏白湯のスープです。食べ比べて選べます。詳しくはお店にお尋ねください。"), ("つけ麺はありますか？", "ネット記事にはありますが、現在の提供はお店にご確認ください。"),
       ("駐車場はありますか？", None), ("子ども連れでも大丈夫ですか？", None), ("持ち帰りはできますか？", None)]),
  access(place, "最寄り駅・道順は、お店に確認して記入します", "%E5%9F%BC%E7%8E%89%E7%9C%8C%E8%8D%89%E5%8A%A0%E5%B8%82%E9%AB%98%E7%A0%822%E4%B8%81%E7%9B%AE5-5"),
 ],
 css="""
.fv h1 .nm{font-size:clamp(48px,14vw,110px);letter-spacing:.04em;color:#F2C230;line-height:1.05}
.sp{display:grid;gap:18px;margin-top:24px}
.spb{display:flex;gap:10px}
.spb button{flex:1;min-height:56px;border:1px solid #161413;background:#fff;font:inherit;font-weight:700;font-size:18px;cursor:pointer}
.spb button[aria-pressed="true"]{background:#161413;color:#F2C230}
.spo{display:grid;gap:14px;background:#FFFDF8;border:1px solid var(--line);padding:14px}
.spimg{display:none}.spimg.on{display:block}.spimg img{width:100%;height:auto;aspect-ratio:3/2;object-fit:cover;display:block}
.spo b{font-family:"Shippori Mincho",serif;font-size:22px;color:#C8322B}
.spo p{margin-top:6px;color:var(--sub)}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.aisatsu{background:#161413!important}
@media(min-width:760px){.spo{grid-template-columns:1fr 1fr;align-items:center}}
""",
 js="""(function(){const SP=""" + json.dumps(SP, ensure_ascii=False) + """,bs=[...document.querySelectorAll(".spb button")],im=[...document.querySelectorAll(".spimg")];bs.forEach(b=>b.onclick=()=>{const k=+b.dataset.k;bs.forEach(x=>x.setAttribute("aria-pressed",x===b));im.forEach((e,i)=>e.classList.toggle("on",i===k));document.getElementById("spn").textContent=SP[k][0];document.getElementById("spd").textContent=SP[k][1]})})();""",
)
