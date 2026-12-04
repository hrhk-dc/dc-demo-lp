"""実店舗デモ：demo-lp/2026-12-05/aioi-shimura-q3n8（お手本 genres/ramen.py の全コピーから作成）
お手本の構造・全セクション・機能は削らない。書き換えるのは末尾の「店舗固有の差し替え」ブロックだけ。
トップ画像・メニュー写真など：お手本の img/ と同じ枚数・配置が自動でコピーされる（ジャンルに合う画像）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "food-ramen", "ラーメン・中華そば", "飲食店", 30
RESEARCH = ["一蘭（オーダー用紙）", "一風堂（期間限定・替玉）", "中華そば 勝本", "中華そば You Lee", "ほっこり中華そば もつけ", "中華そば らんまん",
            "中華そば 一星", "幸ちゃんラーメン", "七八（社内参考画像）", "麺屋時茂（DCデモ）"]

import json, pathlib
OUT = "demo-lp/2026-12-05/aioi-shimura-q3n8"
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
            '<g font-family="Zen Kaku Gothic New,sans-serif" font-size="12" fill="#161413"><text x="130" y="50" text-anchor="middle">厨房</text><text x="130" y="108" text-anchor="middle">カウンター 8席</text><text x="282" y="52" text-anchor="middle">4名</text><text x="282" y="116" text-anchor="middle">4名</text><text x="70" y="160" text-anchor="middle">券売機</text><text x="275" y="176" text-anchor="middle" fill="#C8322B">入口</text></g></svg>')

OPTS = [("麺のかたさ", "katasa", ["やわめ", "ふつう", "かため"]), ("味の濃さ", "koisa", ["うすめ", "ふつう", "こいめ"]), ("油の量", "abura", ["少なめ", "ふつう", "多め"])]
konomi = sec("konomi", "konomi", h2("好みの一杯を、<br>えらんでみる。", "麺のかたさ・味の濃さ・油の量と、トッピングを選ぶと、丼の絵が変わります。") +
  '<div class="kgrid"><div class="kbowl">' + bowl("選んだ好みの一杯", ["men", "abura", "chashu", "menma", "naruto", "tama", "negi", "nori"], cls=' id="kb"') + '</div><div class="kopts">' +
  "".join(f'<fieldset><legend>{l}</legend>' + "".join(f'<label><input type="radio" name="{n}" value="{v}"{" checked" if v == "ふつう" else ""}><span>{v}</span></label>' for v in vs) + "</fieldset>" for l, n, vs in OPTS) +
  '<fieldset><legend>トッピング</legend>' + "".join(f'<label><input type="checkbox" name="top" value="{k}"{" checked" if k in ("chashu","menma","naruto","nori") else ""}><span>{v}</span></label>' for k, v in [("tama", "味玉 +120円"), ("negi", "ねぎ増し +100円"), ("chashu", "チャーシュー"), ("nori", "のり"), ("menma", "メンマ"), ("naruto", "なると")]) +
  '</fieldset><p class="kout" id="kout" aria-live="polite"></p></div></div><p class="note">好みの調整ができるかどうかは、お店に確認して記入します（表示はイメージです）。</p>')

C = dict(main="#161413", main2="#2A2420", paper="#F7E9C4", wood="#F0D88A", acc="#D1342B", ink="#161413", gold="#F2C230", line="#dccb9c", on="#F4EEDF", sub="#5f5440")
# 写真（2026-11-22 方針：トップは写真、ほかもフリー写真。Gemini画像ができたら img/hero-*.webp を差し替える）
def U(i, w=900, h=600):
    return f"https://images.unsplash.com/{i}?auto=format&fit=crop&w={w}&h={h}&q=70"
_L = "Unsplash License（商用利用可・クレジット不要）"

IMAGES = [{'use': 'トップ', 'url': 'img/hero-wide.webp, img/hero-tall.webp', 'source': 'Unsplash', 'page': 'https://unsplash.com/photos/a-bowl-of-ramen-with-meat-eggs-noodles-and-vegetables-NHEL1M1Cv-A', 'license': 'Unsplash License（商用利用可・クレジット不要）'},
          {'use': 'こだわり（麺）', 'url': 'img/work.webp', 'source': 'Unsplash', 'page': 'https://unsplash.com/photos/a-bowl-of-ramen-with-chopsticks-and-an-egg-KRYuPwvyEys', 'license': 'Unsplash License（商用利用可・クレジット不要）'}]
IMAGES += [{"use": "品書き（中華そば）", "url": "https://images.unsplash.com/photo-1526318896980-cf78c088247c", "source": "Unsplash", "page": "https://unsplash.com/s/photos/ramen-bowl（検索結果から選定）", "license": _L}, {"use": "品書き（特製）", "url": "https://images.unsplash.com/photo-1612927601601-6638404737ce", "source": "Unsplash", "page": "https://unsplash.com/s/photos/ramen-bowl（検索結果から選定）", "license": _L}, {"use": "品書き（塩）", "url": "https://images.unsplash.com/photo-1779453873118-0321c47aa1fd", "source": "Unsplash", "page": "https://unsplash.com/s/photos/ramen-bowl（検索結果から選定）", "license": _L}]
work_ph = photo("img/work.webp", "丼から箸で麺を持ち上げたラーメンのイメージ写真")

G = dict(
 place=place, hero_alt="チャーシューと味玉をのせた醤油ラーメンのイメージ写真", title_genre="ラーメン・中華そば", description="宇都宮・馬場通りの「中華そば 一灯」。鶏と煮干しのスープに自家製の中細麺。スープがなくなり次第終了です。",
 fonts_href="https://fonts.googleapis.com/css2?family=Dela+Gothic+One&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap",
 font_head='"Dela Gothic One",sans-serif', font_body='"Zen Kaku Gothic New",sans-serif', font_name='"Dela Gothic One",sans-serif', name_weight=400, colors=C,
 tex=dict(paper=noise(.4,.33,.2,.10,".9",7), wood=noise(.3,.2,0,.12,".9",9), main=dots("#F2C230", .07, 14, 1.2), alt=grid("#161413", .05, 22)),
 defs=defs, ticker=["スープがなくなり次第、その日の営業を終了します", "11月限定　柚子塩そば（表示例）"],
 area_line="宇都宮・馬場通り　鶏と煮干しの中華そば", name_small="中華そば", name_big="一灯",
 catch="毎朝、鶏と煮干しを炊いて。<br>なくなったら、<br>その日はおしまい。", hero=hero, btn2=("#menu", "品書きを見る"), fixed2=("#menu", "品書き"),
 nav=[("#menu", "品書き", "menu"), ("#first", "初めての方へ", "first"), ("#access", "営業時間", "pin")],
 share_title="中華そば 一灯（宇都宮のラーメン）", schema="Restaurant",
 sections=[
  scene("どんな一杯に<br>しますか。", "はじめてなら中華そば。おなかが空いていたら特製を。", [("はじめてなら", "まずは<br>中華そばを", "#menu"), ("しっかり", "特製で<br>全部のせ", "#menu"), ("好みで", "麺や味を<br>えらぶ", "#konomi")], style="tile"),
  menu_cards("品書き", "スープは一種類。醤油と塩から選べます。", [
    ("中華そば", "850円", "人気", "鶏と煮干しの醤油。チャーシュー・メンマ・ねぎ・のり", photo(U("photo-1526318896980-cf78c088247c"), "醤油ラーメンのイメージ写真", 900, 600)),
    ("特製中華そば", "1,200円", "看板", "チャーシュー増し・味玉・ワンタン入り", photo(U("photo-1612927601601-6638404737ce"), "卵とねぎをのせたラーメンのイメージ写真", 900, 600)),
    ("塩そば", "850円", None, "白醤油と塩で、スープの香りをそのまま", photo(U("photo-1779453873118-0321c47aa1fd"), "豚肉と卵をのせたラーメンのイメージ写真", 900, 600))],
    [("味玉", "120円"), ("チャーシュー増し", "300円"), ("大盛り", "150円"), ("ライス", "150円")]),
  konomi,
  work("鶏と、煮干しと、<br>自家製の麺。", work_ph, [("炊く", "毎朝、鶏ガラと煮干しを寸胴で炊きます。"), ("打つ", "麺は店の奥で打つ中細麺。スープに合わせて加水を変えます。"), ("合わす", "醤油ダレは三種の醤油を合わせています。")], "仕込みの内容は、お店の実際のやり方に合わせて書き直します。"),
  flow("first", "初めての方へ", "食券を買ってから、席へどうぞ。混む時間は外でお待ちいただきます。", ken_svg, "",
       [("券売機で食券を", "入口左の券売機で食券をお買い求めください。"), ("お好みを伝える", "麺のかたさ・味の濃さは、食券を渡す時にどうぞ。"), ("お帰りの時は", "器はカウンターの上に置いたままで大丈夫です。")]),
  greeting("ごあいさつ", ["毎朝六時に火を入れて、", "鶏と煮干しを炊いています。", "スープがなくなったら、その日はおしまい。", "そのぶん、", "一杯ずつ同じ味で出せるようにしています。", "近くに来たら、どうぞ一杯。"], "店主", "一灯", None, vertical=False),
  space("席のご案内", plan_svg, [("カウンター", "8席。お一人でもどうぞ。"), ("テーブル", "4名様×2卓。お子様連れのご家族に。"), ("お待ちの時", "店の外に一列でお並びください。")]),
  review(place, ["スープが飲みやすい", "麺がおいしい", "回転が早い"]),
  reserve("LINEでお知らせ", "限定麺の日やスープ切れの早じまいを、LINEですぐにお知らせできます。", mode="none", line_text="限定麺の日や、臨時休業・早じまいをお知らせ。"),
  news([("11月20日", "11月限定の柚子塩そばを始めました。"), ("11月10日", "スープ切れのため、夜の部を早じまいしました。"), ("11月01日", "年末年始の営業日のご案内。")], "店休日（毎週水曜）"),
  faq([("定休日はいつですか？", "毎週水曜日です。スープがなくなり次第終了します。"), ("どのくらい並びますか？", "お昼の12時台が混み合います。"), ("麺の大盛りはできますか？", "できます（＋150円）。"),
       ("子ども用の取り分けのお椀はありますか？", None), ("券売機は電子マネーに対応していますか？", None), ("駐車場はありますか？", None)]),
  access(place, "JR宇都宮駅から歩いて12分", "%E5%AE%87%E9%83%BD%E5%AE%AE%E9%A7%85"),
 ],
 css="""
.fv-photo::after{background:linear-gradient(180deg,rgba(0,0,0,.5) 0%,rgba(0,0,0,.6) 45%,rgba(0,0,0,.85) 100%)}
.fv-photo h1 .nm{-webkit-text-stroke:6px #161413;paint-order:stroke fill;text-shadow:0 6px 24px rgba(0,0,0,.7)}
.fv{border-bottom:10px solid transparent;border-image:repeating-linear-gradient(90deg,#C8322B 0 12px,#161413 12px 24px) 10}
.fv h1 .nm{font-size:clamp(90px,28vw,180px);letter-spacing:0;color:#F2C230;line-height:1}
.fv h1 small{font-size:22px}
h2{font-weight:400;letter-spacing:.04em}
.pnav{color:#161413}
.scene .cards.tile{grid-template-columns:repeat(3,1fr);gap:10px}
@media(max-width:400px){.scene .cards.tile{gap:6px}.scene .cards.tile a{padding-left:6px;padding-right:6px}.scene .cards.tile b{font-size:14px;letter-spacing:0}}.tile a{padding:18px 4px 16px}.tile b{font-size:15px}.tile small{font-size:11px}
@media(max-width:600px){.scene .cards.tile{grid-template-columns:repeat(3,minmax(0,1fr))!important}.scene .cards.tile>:last-child:nth-child(odd){grid-column:auto!important}}
.tile a{border:2px solid #161413;box-shadow:4px 4px 0 #161413;border-radius:0}
.tile b{font-family:"Dela Gothic One",sans-serif;font-weight:400}
.menu.dark{background:#C8322B!important}
.mcard{background:#F4EEDF!important;color:#161413;border:2px solid #161413;border-radius:0}
.mcard .badge{background:#161413}
.konomi{background:var(--paper)}
.kgrid{display:grid;gap:18px;margin-top:24px}
.kbowl svg{width:100%;max-width:420px;display:block;margin:0 auto}
#kb use{transition:opacity .25s}
fieldset{border:none;margin-bottom:12px}
legend{font-weight:700;margin-bottom:6px}
fieldset label{display:inline-block;margin:0 6px 6px 0}
fieldset input{position:absolute;opacity:0}
fieldset span{display:inline-flex;align-items:center;min-height:44px;padding:0 14px;border:2px solid #161413;background:#fff;cursor:pointer}
fieldset input:checked+span{background:#161413;color:#F2C230}
fieldset input:focus-visible+span{outline:3px solid #C8322B}
.kout{background:#F2C230;border:2px solid #161413;padding:10px 14px;font-weight:700;min-height:3em}
.note{font-size:13px;color:var(--sub);margin-top:12px}
.aisatsu{background:#161413!important}
.job{border-top-color:#C8322B}.job b{font-family:"Dela Gothic One",sans-serif;font-weight:400}
.tier .rank{font-weight:400}
@media(min-width:760px){.kgrid{grid-template-columns:1fr 1fr;align-items:center}}
""",
 js="""(function(){const f=document.querySelector(".kopts"),out=document.getElementById("kout"),b=document.getElementById("kb");
const men=b.querySelector("#b-men"),ab=b.querySelector("#b-abura");
function upd(){const v=n=>f.querySelector(`input[name=${n}]:checked`).value;
 const tops=[...f.querySelectorAll("input[name=top]")];tops.forEach(t=>{const u=b.querySelector("#b-"+t.value);if(u)u.style.opacity=t.checked?1:0});
 men.style.filter=v("katasa")==="かため"?"saturate(.6) brightness(1.1)":v("katasa")==="やわめ"?"saturate(1.3) brightness(.95)":"";
 ab.style.opacity={"少なめ":.2,"ふつう":.7,"多め":1}[v("abura")];
 const soup=b.querySelector("ellipse[fill='url(#gSoup)']");
 const extra=tops.filter(t=>t.checked&&(t.value==="tama"||t.value==="negi")).map(t=>t.nextElementSibling.textContent.split(" ")[0]);
 out.textContent=`麺${v("katasa")}・味${v("koisa")}・油${v("abura")}`+(extra.length?`／${extra.join("・")}`:"")+"　で注文するイメージです";}
f.addEventListener("change",upd);upd();})();""",
)

SORA = dict(eyebrow="ITTO — CHUKA SOBA", tate="鶏と煮干し、炊き上げ。", wm={"scene": "Ramen", "menu": "Soba", "first": "First", "access": "Welcome"}, dark="#161413", card="#FFF8E4")


# --- 参考デモ（Cafe Sora）と同じ並びにする ---
from sora_struct import strengths as _st, restructure as _rs
G["sections"] = _rs(G["sections"] + [_st("当店の強みは、<br>この3つです。", "派手なことはしません。代わりに、この3つを毎日続けています。", [('スープ', '鶏と煮干しを、<br>毎朝、炊き上げる。', '仕込みは朝から。<br>日によって、少しずつ味が変わります。', 'https://images.unsplash.com/photo-1526318896980-cf78c088247c?auto=format&fit=crop&w=700&h=760&q=70', 'ラーメンのイメージ写真'), ('麺', '自家製の、<br>細めのストレート麺。', 'かたさはお好みで。<br>食券を買うときにお伝えください。', 'https://images.unsplash.com/photo-1612927601601-6638404737ce?auto=format&fit=crop&w=700&h=760&q=70', 'ラーメンのイメージ写真'), ('一杯', '丼の中が、<br>そのまま看板。', 'トッピングで、好みの一杯に。<br>はじめての方は、基本の一杯からどうぞ。', 'https://images.unsplash.com/photo-1779453873118-0321c47aa1fd?auto=format&fit=crop&w=700&h=760&q=70', 'ラーメンのイメージ写真')])])
SORA["wm"] = {**SORA.get("wm", {}), "strengths": "Strengths", "seats": "Seats"}

SORA["css"] = 'body{background:#F7E9C4}.scene,.str,.demae{background:#FBF0D2}.s-band{background-image:repeating-linear-gradient(90deg,rgba(209,52,43,.22) 0 14px,transparent 14px 28px),repeating-linear-gradient(0deg,rgba(209,52,43,.22) 0 14px,transparent 14px 28px)}'
SORA["dark_sections"] = ['work', 'seats']
SORA["dark_sections"] = ['work', 'seats']

SORA["dark_sections"] = []
SORA["css"] += ".work,.rv{background:#F5DE8E}"

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 kanban={"title": "まずは、この3つを。", "lead": "スープは醤油と塩の二種類。麺は中細麺です。",
         "items": [("特製中華そば", "1,200円", "チャーシュー増し・味玉・ワンタン入り。いちばん全部のせの一杯です。", U("photo-1612927601601-6638404737ce", 900, 900), "卵とねぎをのせたラーメンのイメージ写真"),
                   ("中華そば", "850円", "鶏と煮干しの醤油。チャーシュー・メンマ・ねぎ・のり。", U("photo-1526318896980-cf78c088247c", 900, 900), "醤油ラーメンのイメージ写真"),
                   ("塩そば", "850円", "白醤油と塩で、スープの香りをそのまま味わえます。", U("photo-1779453873118-0321c47aa1fd", 900, 900), "豚肉と卵をのせたラーメンのイメージ写真")],
         "more": ("#menu", "品書きをすべて見る")},
 story={"title": "特製は、<br>四つの順で食べます。", "lead": "はじめの一口は、スープから。",
        "src": U("photo-1612927601601-6638404737ce", 900, 1100), "alt": "卵とねぎをのせたラーメンのイメージ写真",
        "steps": [("起", "まずはスープを一口。鶏と煮干しの香りが、あっさりと広がります。"),
                  ("承", "麺をすすります。中細麺に絡んだ醤油が、スープの味を運びます。"),
                  ("転", "チャーシューと味玉へ。脂の甘みと、とろりとした黄身が重なります。"),
                  ("結", "最後はワンタンとスープを残らず。一杯の味を、最後まで楽しめます。")]},
 anshin={"title": "ご来店の前に", "lead": "お一人でも、ご家族連れでも。ご予約なしでどうぞ。",
         "tags": ["お一人でもOK", "カウンター席あり", "テーブル席あり", "お子様連れOK", "食券制", "現金・電子マネー可"],
         "rows": [("席数", "カウンター8席・テーブル4名様×2卓"), ("個室・貸切", "個室・貸切はございません。お子様連れのご家族はテーブル席へご案内します。"),
                  ("お支払い", "食券（現金・電子マネー・QR決済）"), ("キャンセル規定", "ご予約は承っていません。お席はご来店順です。"),
                  ("予約の締め切り", "予約不要です。混む時間は店の外でお待ちいただきます。")],
         "notes": ["混む時間は、店の外に一列でお並びいただきます。", "お子様連れの方は、テーブル席をご案内します。", "スープがなくなり次第、営業を終えることがあります。"]},
 people={"title": "スープを炊くのは、<br>この人です。", "lead": "毎朝の仕込みから、一杯ずつ。",
         "items": [{"ini": "M", "role": "店主", "name": "まつざき", "stats": [("20", "年", "ラーメンづくりの経験"), ("6", "時", "毎朝、火を入れる時刻"), ("2", "種類", "醤油と塩のスープ")],
                    "quals": ["ラーメン店での修業", "食品衛生責任者"], "msg": "スープがなくなったら、その日はおしまいです。"}]},
 updates={"title": "最近の、<br>お店のこと。", "lead": "季節の一杯と、お店の予定です。",
          "items": [("12.01", "お知らせ", "年末年始の営業日を、店頭に貼り出しました", U("photo-1779453873118-0321c47aa1fd", 600, 600), "豚肉と卵をのせたラーメンのイメージ写真"),
                    ("11.20", "季節の新メニュー", "寒い季節の限定に、ゆず塩そばを始めました", U("photo-1526318896980-cf78c088247c", 600, 600), "醤油ラーメンのイメージ写真"),
                    ("11.03", "今日の仕入れ", "朝、鶏ガラと煮干しを寸胴で炊き始めました", "img/work.webp", "丼から箸で麺を持ち上げたラーメンのイメージ写真")]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'kraft', 'pat': 'fret', 'alt': 'steam', 'dark': 'velvet', 'darkpat': 'fret', 'glow': '#fff3d0', 'op': '.09'}


# =====================================================================
# 店舗固有の差し替え（ここだけ書き換える。上のお手本の中身は削らない）
#   差し替えてよいもの：店名・地域・ジャンル語・マップ/座標・分かっている住所/電話/営業時間
#   差し替えないもの  ：品書き・価格・店主紹介・強み等のサンプル内容（build が「表示例」注記を付ける）
# =====================================================================
G.update(
    area_line="板橋区志村　味噌ラーメンとチャーハン",
    name_small="拉麺",
    catch="板橋区志村のラーメン店。<br>味噌ラーメンとチャーハンを、<br>毎日11時から。",
    name_big="アイオイ",
    title_genre="ラーメン",
    description="東京都板橋区志村の拉麺店「拉麺 アイオイ」のご案内（営業用サンプル）。毎日11:00〜21:00の営業時間・住所・地図を掲載しています。",
    share_title="拉麺 アイオイ（板橋区志村のラーメン）",
)
SUBS = []

import engine as _e
_orig_page = _e.page
def _page(G):
    h = _orig_page(G)
    h = h.replace('<a class="btn acc" href="tel:None">電話する　None</a>', '<a class="btn acc" href="https://maps.app.goo.gl/EGtamkWNMv1nQfGc9" target="_blank" rel="noopener">Googleマップで開く</a>')
    h = h.replace('<a class="tel" href="tel:None">電話する</a>', '<a class="tel" href="#access">営業時間</a>')
    h = h.replace('<p><a class="tel" href="tel:None">None</a></p>', '<p>電話番号：お店に確認して記入します</p>')
    h = h.replace('JR宇都宮駅から歩いて12分', '最寄り駅からの徒歩時間は、お店に確認して記入します').replace('%E5%AE%87%E9%83%BD%E5%AE%AE%E9%A7%85', '%E6%9D%B1%E4%BA%AC%E9%83%BD%E6%9D%BF%E6%A9%8B%E5%8C%BA%E5%BF%97%E6%9D%913%E4%B8%81%E7%9B%AE9-4%20%E6%8B%89%E9%BA%BA%20%E3%82%A2%E3%82%A4%E3%82%AA%E3%82%A4')
    h = h.replace('"telephone": null, ', '').replace('"telephone": null,', '')
    return h
_e.page = _page
