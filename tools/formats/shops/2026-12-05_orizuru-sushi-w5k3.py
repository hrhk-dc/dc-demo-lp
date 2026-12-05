"""実店舗デモ：demo-lp/2026-12-05/orizuru-sushi-w5k3（お手本 genres/sushi.py の全コピーから作成）
お手本の構造・全セクション・機能は削らない。書き換えるのは末尾の「店舗固有の差し替え」ブロックだけ。
トップ画像・メニュー写真など：お手本の img/ と同じ枚数・配置が自動でコピーされる（ジャンルに合う画像）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "food-sushi", "寿司・割烹", "飲食店", 10
RESEARCH = ["銀座 久兵衛", "おたる政寿司", "梅丘寿司の美登利", "いづう", "すし善", "すきやばし次郎", "玉寿司", "すし萬",
            "鮨 颯（制作会社LP）", "鮨 侑じ（一休）", "鮨 たいら（ぐるなび）", "町寿司（ホットペッパー）", "美喜寿司（栃ナビ）", "松乃寿司", "徐福寿司（Chrome）", "南房総 やまと寿司（ギャラリー）"]

import json, pathlib
OUT = "demo-lp/2026-12-05/orizuru-sushi-w5k3"
TEMPLATE = "sushi"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

def P_(d, f, x=""): return f'<path d="{d}" fill="{f}"{x}/>'
shari = P_(blob(40, 40, 29, 11, 10, .08, 3), "url(#gShari)") + "".join(f'<ellipse cx="{x}" cy="{y}" rx="2.2" ry="1.1" fill="#d9d1c2" opacity=".7"/>' for x, y in [(22,42),(31,46),(44,47),(55,43),(37,41),(50,38),(27,37)])
def neta(id, grad, seed, lines="", hl=.3):
    return f'<symbol id="{id}" viewBox="0 0 80 56"><use href="#shari"/>{P_(blob(40,30,34,11,11,.09,seed,-.05), f"url(#{grad})")}{lines}<ellipse cx="30" cy="25" rx="13" ry="2.4" fill="#fff" opacity="{hl}" transform="rotate(-6 30 25)"/></symbol>'
defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="3"/><feDisplacementMap in="SourceGraphic" scale="1.8"/></filter>'
 '<linearGradient id="gShari" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fffdf8"/><stop offset="1" stop-color="#e5ddcd"/></linearGradient>'
 '<linearGradient id="gMaguro" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e2534a"/><stop offset="1" stop-color="#a3222a"/></linearGradient>'
 '<linearGradient id="gTai" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fdf3ee"/><stop offset="1" stop-color="#efcfc6"/></linearGradient>'
 '<linearGradient id="gEbi" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#f6a37a"/><stop offset="1" stop-color="#e2683f"/></linearGradient>'
 '<linearGradient id="gKohada" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#dfe7ea"/><stop offset=".5" stop-color="#9fb1b9"/><stop offset="1" stop-color="#e8e4dc"/></linearGradient>'
 '<linearGradient id="gTama" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f8da74"/><stop offset="1" stop-color="#e1a431"/></linearGradient>'
 '<linearGradient id="gNori" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1b241b"/><stop offset=".5" stop-color="#34452f"/><stop offset="1" stop-color="#141a14"/></linearGradient>'
 '<radialGradient id="gIkura" cx=".35" cy=".35"><stop offset="0" stop-color="#ffc07a"/><stop offset="1" stop-color="#d9481a"/></radialGradient>'
 '<linearGradient id="gHinoki" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f0dfbd"/><stop offset="1" stop-color="#cfb084"/></linearGradient>'
 '<linearGradient id="gYuno" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#cfc6b6"/><stop offset=".4" stop-color="#f6f1e7"/><stop offset="1" stop-color="#bfb5a3"/></linearGradient>'
 '<linearGradient id="gSteel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1f3f4"/><stop offset="1" stop-color="#8f9aa1"/></linearGradient>'
 '<linearGradient id="gUru" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c2412f"/><stop offset="1" stop-color="#7d1f17"/></linearGradient>'
 '<radialGradient id="gSky" cx=".5" cy=".3" r=".8"><stop offset="0" stop-color="#f7f1e4"/><stop offset="1" stop-color="#e2d6bd"/></radialGradient>'
 f'<symbol id="shari" viewBox="0 0 80 56">{shari}</symbol>'
 + neta("n-maguro", "gMaguro", 11, '<path d="M18 26q10 6 20 0M34 30q10 6 20 0M48 25q8 5 16 0" stroke="#f3a19b" stroke-width="1.6" fill="none" opacity=".55"/>')
 + neta("n-tai", "gTai", 12, '<path d="M8 27q32-10 64 0" stroke="#d65a55" stroke-width="2.4" fill="none" opacity=".7"/>', .45)
 + neta("n-ebi", "gEbi", 13, "".join(f'<path d="M{x} 21q3 9 0 18" stroke="#fff3e6" stroke-width="2.6" fill="none" opacity=".75"/>' for x in (20,30,40,50,60)))
 + neta("n-kohada", "gKohada", 14, "".join(f'<circle cx="{x}" cy="{y}" r="1.4" fill="#2b3a44" opacity=".6"/>' for x, y in [(20,28),(28,25),(36,29),(46,26),(54,29),(62,27)]), .5)
 + '<symbol id="n-tamago" viewBox="0 0 80 56"><use href="#shari"/><rect x="8" y="17" width="64" height="20" rx="4" fill="url(#gTama)"/><path d="M10 24h60" stroke="#c98a1c" stroke-width="1" opacity=".5"/><rect x="34" y="14" width="12" height="38" rx="2" fill="url(#gNori)"/></symbol>'
 + '<symbol id="n-ikura" viewBox="0 0 80 56"><path d="M12 22h56v24q-28 8-56 0z" fill="url(#gNori)"/><ellipse cx="40" cy="22" rx="28" ry="6" fill="#2a3a2a"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="url(#gIkura)"/>' for x, y in [(20,20),(30,17),(40,20),(50,17),(60,20),(25,24),(45,24),(35,13),(55,24)]) + '<circle cx="28" cy="15" r="1.4" fill="#fff" opacity=".8"/><circle cx="48" cy="15" r="1.4" fill="#fff" opacity=".8"/></symbol>'
 + '<symbol id="geta" viewBox="0 0 330 70"><rect x="0" y="8" width="330" height="26" rx="4" fill="url(#gHinoki)"/><path d="M6 15h318" stroke="#fff" stroke-opacity=".35"/><path d="M10 26q60-4 120 0t190 0" stroke="#b08a55" stroke-opacity=".5" fill="none"/><rect x="40" y="34" width="18" height="26" fill="#b99363"/><rect x="272" y="34" width="18" height="26" fill="#b99363"/></symbol>'
 + '<symbol id="yunomi" viewBox="0 0 90 110"><path d="M8 10h74l-6 92q-31 8-62 0z" fill="url(#gYuno)"/><ellipse cx="45" cy="10" rx="37" ry="7" fill="#d8cfc0"/><ellipse cx="45" cy="11" rx="31" ry="4.5" fill="#6d7f4e"/><text x="45" y="40" font-family="Shippori Mincho B1,serif" font-size="15" fill="#1C2833" text-anchor="middle">鮪 鯛</text><text x="45" y="62" font-family="Shippori Mincho B1,serif" font-size="15" fill="#1C2833" text-anchor="middle">鯵 鰤</text></symbol>'
 + f'<symbol id="gari" viewBox="0 0 60 30">{P_(blob(30,16,24,9,9,.2,5), "#f1b9b0")}{P_(blob(26,13,14,5,8,.2,6), "#f7d2cb")}</symbol>'
 + '<symbol id="knife" viewBox="0 0 300 40"><path d="M0 22 L210 10 Q222 10 222 18 L222 26 Q222 30 210 30 Z" fill="url(#gSteel)"/><path d="M4 22 L210 14" stroke="#fff" stroke-opacity=".6"/><rect x="222" y="14" width="10" height="16" fill="#3a2a20"/><rect x="232" y="13" width="66" height="18" rx="6" fill="url(#gHinoki)"/></symbol>'
 + '<symbol id="saku" viewBox="0 0 160 70"><path d="M8 20 L140 8 L152 40 L20 58 Z" fill="url(#gMaguro)"/><path d="M20 58 L152 40 L152 48 L22 64 Z" fill="#8a1c1f"/>' + "".join(f'<path d="M{x} {y}q20 8 40 0" stroke="#f3a19b" stroke-width="2" fill="none" opacity=".5"/>' for x, y in [(30,28),(60,24),(90,22),(45,42),(85,36)]) + '</symbol>'
 + '<symbol id="oke" viewBox="0 0 300 130"><ellipse cx="150" cy="70" rx="146" ry="56" fill="#1a0b09"/><ellipse cx="150" cy="62" rx="146" ry="56" fill="url(#gUru)"/><ellipse cx="150" cy="64" rx="128" ry="45" fill="#160a08"/><path d="M40 50q110-26 220 0" stroke="#d9b36b" stroke-width="2" fill="none" opacity=".6"/></symbol>'
 + '<symbol id="kumo" viewBox="0 0 360 230"><path d="M14 126C6 80 40 58 74 66 82 30 124 14 156 34 178 6 230 8 246 40 280 24 330 40 330 80 356 92 358 140 340 164 346 200 312 222 270 214H74C34 220 4 190 14 160Z"/></symbol>'
)

hero = ('<svg class="hero-ill" viewBox="0 0 360 250" role="img" aria-label="雲形の窓に描いた、檜のつけ台に並ぶにぎり寿司のイメージイラスト">'
        '<use href="#kumo" x="9" y="9" fill="#B03A2E"/><use href="#kumo" fill="url(#gSky)" stroke="#1C2833" stroke-width="1.5"/><g filter="url(#rough)">'
        '<rect x="20" y="168" width="316" height="54" fill="url(#gHinoki)"/><use href="#geta" x="28" y="140" width="300" height="64"/>'
        '<use href="#n-maguro" x="30" y="94" width="78" height="55"/><use href="#n-tai" x="104" y="94" width="78" height="55"/><use href="#n-ikura" x="178" y="92" width="78" height="55"/><use href="#n-ebi" x="252" y="94" width="78" height="55"/>'
        '<use href="#gari" x="44" y="186" width="52" height="26"/><use href="#yunomi" x="268" y="150" width="50" height="62"/></g>'
        '<g class="steam" fill="none" stroke="#9a8f7c" stroke-opacity=".6" stroke-width="2"><path d="M284 144q-6-10 0-20t0-20"/><path d="M300 146q-6-10 0-20t0-20"/></g></svg>')

def tier_svg(label, items):
    xs = [10 + i * 260 / max(1, len(items) - 1) for i in range(len(items))]
    u = "".join(f'<use href="#{it}" x="{x:.0f}" y="10" width="60" height="42"/>' for x, it in zip(xs, items))
    return f'<svg viewBox="0 0 340 92" role="img" aria-label="{label}のイメージイラスト"><g filter="url(#rough)"><use href="#geta" x="0" y="40" width="340" height="52"/>{u}</g></svg>'

work_svg = ('<svg viewBox="0 0 340 200" role="img" aria-label="まな板の上のまぐろの柵と柳刃包丁のイメージイラスト"><g filter="url(#rough)">'
 '<rect x="10" y="40" width="320" height="140" rx="6" fill="url(#gHinoki)"/><path d="M20 60q150-8 300 0M20 130q150 6 300 0" stroke="#b08a55" stroke-opacity=".45" fill="none"/><rect x="10" y="176" width="320" height="10" fill="#b99363"/>'
 '<use href="#saku" x="40" y="70" width="170" height="74"/><path d="M222 96l18-4 6 30-18 4z" fill="url(#gMaguro)"/><path d="M248 92l18-4 6 30-18 4z" fill="url(#gMaguro)"/><use href="#knife" x="30" y="140" width="290" height="38"/></g></svg>')

oke_svg = ('<svg viewBox="0 0 320 170" role="img" aria-label="出前の寿司桶のイメージイラスト"><g filter="url(#rough)"><use href="#oke" x="10" y="20" width="300" height="140"/>'
 + "".join(f'<use href="#{n}" x="{x}" y="{y}" width="52" height="36"/>' for n, x, y in [("n-maguro",52,58),("n-maguro",96,54),("n-tai",140,52),("n-ikura",184,54),("n-ebi",226,60),("n-kohada",66,92),("n-tamago",112,96),("n-ebi",158,96),("n-tai",204,92)])
 + '<use href="#gari" x="138" y="30" width="44" height="22"/></g></svg>')

plan_svg = ('<svg viewBox="0 0 340 230" role="img" aria-label="店内の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#1C2833" stroke-width="2"><rect x="8" y="8" width="324" height="200" rx="2"/>'
 '<path d="M40 40h150v70" stroke-width="10" stroke="#d9c39a"/><path d="M40 40h150v70"/><rect x="220" y="30" width="96" height="60" fill="#efe6d4"/><rect x="220" y="110" width="96" height="60" fill="#efe6d4"/><path d="M250 208v-16h40v16" stroke="#B03A2E"/></g>'
 + "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#fff" stroke="#1C2833" stroke-width="1.5"/>' for x, y in [(55,60),(80,60),(105,60),(130,60),(155,60),(172,72),(172,92),(172,112)])
 + '<g font-family="Zen Kaku Gothic New,sans-serif" font-size="12" fill="#1C2833"><text x="62" y="92">カウンター 8席</text><text x="268" y="64" text-anchor="middle">小上がり</text><text x="268" y="144" text-anchor="middle">小上がり</text><text x="270" y="186" text-anchor="middle" fill="#B03A2E">入口</text><text x="24" y="190">2階：座敷（最大20名）</text></g></svg>')

FISH = [("鮪","まぐろ","冬"),("鯛","たい","春"),("鯵","あじ","夏"),("鰹","かつお","初夏と秋"),("鰆","さわら","春（関東では冬）"),("鰯","いわし","夏〜秋"),("鮃","ひらめ","冬"),("鰤","ぶり","冬"),("鯖","さば","秋〜冬"),("鱚","きす","夏"),("鰈","かれい","冬〜春"),("鱸","すずき","夏"),("鮑","あわび","夏"),("鰻","うなぎ","夏"),("鮭","さけ","秋")]
signature = sec("yuno", "neta", '<span class="big" aria-hidden="true">魚</span>' + h2("湯呑みの漢字、<br>読めますか。", "寿司屋の湯呑みでおなじみの魚へんの漢字。押すと読み方と旬が出ます。") +
  '<div class="cup"><div class="kanji" id="kanji">' + "".join(f'<button type="button" data-y="{y}" data-s="{s}" aria-label="{k}（{y}）">{k}</button>' for k, y, s in FISH) +
  '</div><p class="yomi" id="yomi" aria-live="polite">気になる字を押してください</p></div><p class="note">旬は一般的な目安です。その日のネタは大将にお尋ねください。</p>')

C = dict(main="#14181D", main2="#1F2A35", paper="#E8EDEF", wood="#D9E2E6", acc="#B3302A", ink="#1E1C1A", gold="#C9A65A", line="#cfc7b2", on="#F3EEE4", sub="#5f625f")
# 写真（2026-11-22 方針：トップは写真、ほかもフリー写真。Gemini画像ができたら img/hero-*.webp を差し替える）
def U(i, w=900, h=600):
    return f"https://images.unsplash.com/{i}?auto=format&fit=crop&w={w}&h={h}&q=70"
_L = "Unsplash License（商用利用可・クレジット不要）"

IMAGES = [{'use': 'トップ', 'url': 'img/hero-wide.webp, img/hero-tall.webp', 'source': 'Unsplash', 'page': 'https://unsplash.com/photos/rice-wrapped-with-fresh-fish-with-garnish-on-top-F7lk3ju2ifQ', 'license': 'Unsplash License（商用利用可・クレジット不要）'},
          {'use': 'こだわり（仕込み）', 'url': 'img/work.webp', 'source': 'Unsplash', 'page': 'https://unsplash.com/photos/a-person-cutting-up-a-piece-of-meat-on-a-cutting-board-qLBlMw35508', 'license': 'Unsplash License（商用利用可・クレジット不要）'},
          {'use': '出前・お持ち帰り', 'url': 'img/demae.webp', 'source': 'Unsplash', 'page': 'https://unsplash.com/photos/assorted-nigiri-sushi-on-black-plate-d6IhYcbo84Q', 'license': 'Unsplash License（商用利用可・クレジット不要）'}]
IMAGES += [{"use": "品書き（並）", "url": "https://images.unsplash.com/photo-1617196034796-73dfa7b1fd56", "source": "Unsplash", "page": "https://unsplash.com/s/photos/nigiri-sushi（検索結果から選定）", "license": _L}, {"use": "品書き（上）", "url": "https://images.unsplash.com/photo-1724115890005-a610449d9ab7", "source": "Unsplash", "page": "https://unsplash.com/s/photos/nigiri-sushi（検索結果から選定）", "license": _L}, {"use": "品書き（特上）", "url": "https://images.unsplash.com/photo-1563612116625-3012372fccce", "source": "Unsplash", "page": "https://unsplash.com/s/photos/nigiri-sushi（検索結果から選定）", "license": _L}]
work_ph = photo("img/work.webp", "まな板の上でまぐろの柵を包丁で切り分けるイメージ写真")
demae_ph = photo("img/demae.webp", "黒い器に盛り合わせたにぎり寿司のイメージ写真")

G = dict(
 place=place, hero_alt="木の器に並ぶ、まぐろのにぎり寿司のイメージ写真", title_genre="寿司・出前", description="船橋・本町の町寿司「寿し処 潮見」。カウンターで握りを、ご家族やご法事には2階座敷を。出前・桶のお持ち帰りも承ります。",
 fonts_href="https://fonts.googleapis.com/css2?family=Shippori+Mincho+B1:wght@500;700;800&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap",
 font_head='"Shippori Mincho B1",serif', font_body='"Zen Kaku Gothic New",sans-serif', colors=C,
 tex=dict(paper=fibers(.55,.45,.33), wood=grain_wood(), main=seigaiha(), alt=noise(.45,.32,.18,.14,".7",5)),
 defs=defs, ticker=["12.01　年末のお寿司・桶のご予約を承ります（表示例）", "11.15　寒ぶりなど冬のネタが入り始めました（表示例）"],
 topper='<div class="noren" aria-hidden="true"><span></span><span></span><span></span><span></span><b>潮見</b></div>',
 area_line="船橋・本町　江戸前の町寿司", name_small="寿し処", name_big="潮見",
 catch="カウンターで、一貫ずつ。<br>ご家族の集まりには<br>桶でお届けします。", est="昭和四十八年創業", hero=hero, btn2=("#reserve", "席を予約する"),
 nav=[("#menu", "お品書き", "menu"), ("#demae", "出前", "oke"), ("#reserve", "ご予約", "cal"), ("#access", "営業時間", "pin")],
 share_title="寿し処 潮見（船橋・本町の寿司）", schema="Restaurant",
 sections=[
  scene("どんな時に、<br>いらっしゃいますか。", "お一人の晩酌から、ご法事のお料理まで。使い方に合わせてご案内します。",
        [("カウンターで", "一人でも、<br>一貫から", "#menu"), ("ご家族で", "小上がりで<br>ゆっくりと", "#seats"), ("法事・宴会に", "二階座敷<br>最大二十名", "#seats"), ("出前・桶で", "ご自宅や<br>集まりの席に", "#demae")]),
  menu_tiers("にぎりの<br>お品書き", "並・上・特上の三つから。ネタは<wbr>その日の<wbr>仕入れで<wbr>変わります。", [
   ("並", "並にぎり", "1,650", "円（8貫）", None, "まぐろ赤身・白身・光り物・海老・玉子など", photo(U("photo-1617196034796-73dfa7b1fd56"), "黒いお皿に盛った寿司のイメージ写真", 900, 600), False),
   ("上", "上にぎり", "2,420", "円（10貫）", "人気", "並の内容に、いくら・季節の貝などが加わります", photo(U("photo-1724115890005-a610449d9ab7"), "黒いお皿に盛り合わせた寿司のイメージ写真", 900, 600), False),
   ("特上", "特上にぎり", "3,630", "円（10貫＋巻物）", "看板", "中とろ・うになど、その日いちばんのネタで", photo(U("photo-1563612116625-3012372fccce"), "木の大皿に盛った寿司のイメージ写真", 900, 600), True)],
   [("昼のにぎり（平日）", "1,100円"), ("海鮮ちらし", "2,200円")]),
  signature,
  work("ひと手間の、<br>江戸前の仕事。", work_ph, [("締める", "光り物は塩と酢で締め、身をほどよく落ち着かせます。"), ("漬ける", "赤身は醤油に漬けて、味をなじませてから握ります。"), ("煮る", "穴子や蛤は、煮てからツメを塗って仕上げます。")], "仕込みの内容は、お店の実際のやり方に合わせて書き直します。"),
  greeting("ごあいさつ", ["昭和四十八年に先代が", "のれんを掲げてから、", "この町で寿司を握っております。", "近所の方が昼に一貫、", "ご家族の集まりに桶を一つ。", "そんな毎日の寿司屋で", "ありたいと思っています。", "どうぞ気軽に、", "のれんをくぐってください。"], "店主", "折鶴", "折<br>鶴", kari="仮の文章です。ご契約時に、大将のお言葉で書き直します。"),
  space("席のご案内", plan_svg, [("カウンター", "8席。<br>大将の前で、<br>お好みで一貫から。"), ("小上がり", "4名様×2卓。<br>お子様連れのご家族に。"), ("2階座敷", "最大20名様。<br>ご法事・ご宴会は<br>ご予算に合わせてご相談ください。")]),
  review(place, ["昼のにぎりが手ごろ", "一人でも入りやすい", "出前や法事にも"]),
  flow("demae", "出前・お持ち帰り", "ご自宅での集まりやご法事に、桶でお届けします。", demae_ph,
       '<div class="sizes"><div><b>2〜3人前</b>小桶</div><div><b>4〜5人前</b>中桶</div><div><b>6人前〜</b>大桶</div></div>',
       [("お電話でご注文", "人数・にぎりの種類・お届けかお受け取りかをお伝えください。"), ("時間を決めます", "ご希望の時間に合わせて握ります。前日までにご注文いただくと安心です。"), ("お届け・お受け取り", "桶は後日、<br>引き取りにうかがいます。")]),
  reserve("席のご予約", line_text="季節のネタや臨時休業をお知らせ。<br>出前のご注文もLINEで。"),
  news([("12月01日", "年末のお寿司・桶のご予約を承ります。"), ("11月15日", "寒ぶりなど、冬のネタが入り始めました。"), ("11月01日", "年末年始の営業日のご案内。")], "店休日（毎週火曜）"),
  faq([("定休日はいつですか？", "毎週火曜日です。祝日の営業はお店にご確認ください。"), ("一人でも入れますか？", "はい、カウンター席がございます。"), ("子ども連れでも大丈夫ですか？", "小上がりのお席が使いやすいです。"),
       ("苦手な食材やアレルギーは伝えられますか？", None), ("出前はどのあたりまで届けてもらえますか？", None), ("法事の料理は何日前までに頼めばいいですか？", None), ("駐車場はありますか？", None), ("カードや電子マネーは使えますか？", None)]),
  access(place, "JR船橋駅から歩いて5分", "%E8%88%B9%E6%A9%8B%E9%A7%85"),
 ],
 kanji_num=True,
 css="""
/* バランス調整 */
section .wrap>h2{font-size:clamp(26px,2.7vw,38px)!important;line-height:1.55}
.str-c::after{background:linear-gradient(180deg,rgba(20,12,6,.5) 0%,rgba(20,12,6,.62) 50%,rgba(20,12,6,.78) 100%)!important}
.str-t{padding:24px 12px!important;gap:14px}
.str-n em{font-style:normal;color:#e8c987}
.fuda a{min-height:270px;justify-content:flex-start;gap:20px}
.fuda b{font-size:24px!important}
.fuda small{font-size:15px!important}
.job{display:flex!important;flex-direction:row-reverse;justify-content:center;gap:14px}
.seatlist li{align-items:flex-start;min-height:250px}
@media(max-width:600px){section .wrap>h2{font-size:28px!important}.fuda a{min-height:230px}}
/* 文節の途中で改行しない */
.tag{white-space:nowrap}
footer{text-wrap:balance}
p,li,span,div,h1,h2,h3,summary,.lead,.cap{word-break:auto-phrase;line-break:strict;overflow-wrap:break-word}
footer,footer p,.sns-n,.note,.lead,.cap,.str-t p,.seatlist span,.job p,.tier>div>p,.flow li div,.line-box p{text-wrap:balance}
/* トップ：営業中の時間・電話・席の予約ボタン以外は縦書き */
.fv-photo{min-height:min(96vh,900px)!important}
.fv-photo .wrap{padding-bottom:34px!important;min-width:0;box-sizing:border-box;width:100%;display:grid!important;direction:rtl;grid-template-columns:repeat(5,auto)!important;column-gap:26px;row-gap:14px;align-items:start;justify-content:center}
.fv-photo .wrap>*{direction:ltr}
.fv-photo .area{grid-column:1;grid-row:1;writing-mode:vertical-rl;letter-spacing:.3em}
.fv-photo h1{grid-column:3;grid-row:1;writing-mode:vertical-rl;container-type:normal!important;display:flex;flex-direction:row-reverse;gap:8px;line-height:1.1}
.fv-photo h1 small{margin:0!important;writing-mode:vertical-rl;letter-spacing:.3em}
.fv-photo h1 .nm{font-size:clamp(80px,min(22vw,calc((min(96vh,900px) - 285px) / 2.16)),300px)!important;white-space:normal!important;writing-mode:vertical-rl;letter-spacing:.08em;line-height:1.05}
.fv-photo .kana{grid-column:2;grid-row:1;writing-mode:vertical-rl;letter-spacing:.3em}
.fv-photo .catch{grid-column:4;grid-row:1;align-self:end;writing-mode:vertical-rl;line-height:1.8;margin:0}
.fv-photo .hero-box{grid-column:5;grid-row:1;align-self:end;display:flex;flex-direction:row-reverse;gap:6px;margin:0;justify-content:flex-start;direction:ltr}
.fv-photo .est{writing-mode:vertical-rl;padding:10px 5px;margin:0;letter-spacing:.3em}
.fv-photo .hero-box .cap{writing-mode:vertical-rl;text-align:start;padding:0;max-height:18em;line-height:1.6;font-size:10px;margin:0}
.fv-photo .status,.fv-photo .btns{grid-column:1/-1;grid-row:2;direction:ltr;justify-self:center;width:fit-content}
.fv-photo .btns{grid-row:3;margin-top:0;justify-content:center}
.s-eyebrow{writing-mode:vertical-rl;left:16px!important;right:auto!important;top:96px!important;flex-direction:row;max-height:40%;overflow:hidden}
.s-eyebrow i{width:1px!important;height:auto!important;max-width:none!important;max-height:80px;background:linear-gradient(180deg,rgba(235,215,176,.9),transparent)!important}
/* 縦書き：見出しは右、リード文はその左、中身は左側 */
#scene .wrap,#neta .wrap,#menu .wrap,#work .wrap,#strengths .wrap,#seats .wrap,#demae .wrap,#reserve .wrap,#faq .wrap,#access .wrap,.k-sec .wrap{display:grid;direction:rtl;grid-template-columns:auto auto minmax(0,1fr);column-gap:18px;align-items:start}
section .wrap>*{direction:ltr}
section .wrap>.s-sc{grid-column:1/-1;grid-row:1}
section .wrap>h2{grid-column:1;grid-row:2/span 9;writing-mode:vertical-rl;margin:0;line-height:1.5;letter-spacing:.14em}
section .wrap>.lead{grid-column:2;grid-row:2/span 9;writing-mode:vertical-rl;margin:0;max-height:19em;line-height:2;letter-spacing:.08em;font-size:14px}
section .wrap>:not(.s-sc):not(h2):not(.lead):not(.big){grid-column:3;grid-row:auto}
#work .wrap>.grid{grid-column:2/-1}
#menu .tiers{margin-top:0!important;direction:rtl}
#menu .wrap>.ala{width:100%;max-width:none!important;margin:14px 0 0!important;box-sizing:border-box}
/* 強み：写真の上に縦書き */
.str-t{top:0;display:flex;flex-direction:row-reverse;justify-content:center;align-items:flex-start;gap:10px;padding:22px 10px!important;box-sizing:border-box;overflow:hidden}
.str-t>*{writing-mode:vertical-rl;margin:0!important;max-height:290px}
.str-t h3{font-size:20px!important;line-height:1.6!important}
.str-t p:last-child{line-height:1.9!important}
.str-n{display:flex;gap:6px;align-items:center}
.str-n i{display:none}
/* 席のご案内：一席ずつ縦書き */
.rv .wrap>.tag{justify-self:center;width:fit-content}.rv-box,.line-box{width:100%;max-width:560px;justify-self:center;margin-left:auto;margin-right:auto}
.seatlist{display:flex;direction:rtl;gap:10px}
.seatlist li{flex:1;display:flex!important;flex-direction:row-reverse;justify-content:center;gap:8px;border:1px solid var(--line);background:var(--card);padding:16px 8px!important}
.seatlist b,.seatlist span{direction:ltr;writing-mode:vertical-rl;max-height:16em;line-height:1.8;font-size:14px}
/* 出前・お持ち帰り */
.sizes div{writing-mode:vertical-rl;padding:12px 8px!important;line-height:1.7}
.sizes{direction:rtl}.sizes>*{direction:ltr}
.flow{display:flex!important;direction:rtl;gap:10px}
.flow li{flex:1;min-width:0;display:flex!important;flex-direction:column;align-items:center;gap:10px!important;direction:ltr}
.flow li::before{content:counter(f,cjk-decimal)!important;width:34px!important;height:34px!important;font-style:normal!important}
.flow li div{writing-mode:vertical-rl;max-height:14em;line-height:1.8;font-size:13px}
.flow li div b{font-size:15px}

.tier{display:grid!important;direction:rtl;grid-template-columns:auto 1fr;column-gap:14px;align-items:start}
.tier>div:not(.head){display:contents}
.tier .ph{grid-column:1/-1;grid-row:1;direction:ltr}
.tier .head{grid-column:1;grid-row:2;display:flex;flex-direction:column;align-items:center;gap:10px;direction:ltr}
.tier .head .row{display:flex!important;flex-direction:row-reverse;gap:6px;align-items:flex-start}
.tier .head .nm,.tier .head .pr{writing-mode:vertical-rl;display:block!important;flex:none!important}
.tier .head .nm::before,.tier .head .nm::after{display:none!important}
.tier .head .badge{display:inline-block;margin:6px 0 0;writing-mode:horizontal-tb}
.tier .head .pr small{display:block;font-size:11px}
.tier>div>p{grid-column:2;grid-row:2;writing-mode:vertical-rl;line-height:1.9;font-size:13px;margin:0;max-height:11em}
.jobs{grid-template-columns:repeat(3,1fr)!important;direction:rtl}
.job{direction:rtl;align-items:start;grid-template-columns:auto 1fr;min-height:15em}
section.menu .wrap>.ala{width:100%;max-width:none!important;margin:14px 0 0!important;box-sizing:border-box}
.job p{writing-mode:vertical-rl;max-height:11em;line-height:1.8;font-size:13px;direction:ltr}
@media(max-width:600px){
.s-eyebrow{display:none!important}
.sizes{grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:8px!important}.sizes>*,.grid{min-width:0}.sizes div{padding:12px 4px!important;font-size:13px!important}.sizes b{font-size:15px!important}.grid{grid-template-columns:minmax(0,1fr)!important}
.fv-photo .wrap{column-gap:9px!important;padding-left:22px!important;padding-right:22px!important}
.fv-photo h1 .nm{font-size:clamp(62px,22.5vw,88px)!important}
.fv-photo .catch{font-size:clamp(14px,4.4vw,17px)!important}
section .wrap>h2,section .wrap>.lead{grid-row:2}
@media(max-height:780px){.s-tate{display:none}}
section .wrap>:not(.s-sc):not(h2):not(.lead):not(.big){grid-column:1/-1;margin-top:22px}
#work .wrap>.grid{grid-column:1/-1}
.jobs{grid-template-columns:1fr!important}.job{min-height:0}.job p{max-height:13em}
.seatlist{flex-wrap:wrap}
.flow li div{max-height:15em}.flow{gap:6px}.flow li div{font-size:12px}.flow li div b{font-size:14px}}
@media(max-width:900px){.str-t{gap:5px!important;padding:22px 4px!important}.str-t h3{font-size:18px!important}.str-t p:last-child{font-size:12px!important}}
.fuda a{flex-direction:row-reverse;align-items:flex-start;justify-content:center;gap:14px;padding:34px 8px 22px;min-height:230px}.fuda b{min-height:0}.fuda small{writing-mode:vertical-rl;text-orientation:upright;letter-spacing:.1em;line-height:1.9;margin:6px 0 0;font-size:14px;opacity:1;color:var(--ink);text-align:start}
@media(max-width:600px){.fuda a{min-height:0;padding:32px 6px 30px;gap:12px}.fuda small{font-size:14px}}
.fv-photo .noren{display:none}
.noren{display:flex;gap:4px;height:64px;padding:0 6%;position:relative;z-index:2}
.noren span{flex:1;background:var(--main2);border-radius:0 0 3px 3px;transform-origin:top;animation:sway 3.2s ease-in-out 1}
.noren span:nth-child(2){animation-delay:.12s}.noren span:nth-child(3){animation-delay:.24s}.noren span:nth-child(4){animation-delay:.36s}
@keyframes sway{30%{transform:skewX(4deg)}60%{transform:skewX(-2deg)}}
.noren b{position:absolute;left:50%;top:14px;transform:translateX(-50%);color:#f3eee4;font-family:"Shippori Mincho B1",serif;font-size:24px;font-weight:800;letter-spacing:.6em;padding-left:.6em}
.yuno{background:var(--paper);overflow:hidden}
.yuno .big{position:absolute;right:-30px;top:10px;font-family:"Shippori Mincho B1",serif;font-size:260px;line-height:1;opacity:.05;pointer-events:none}
.cup{position:relative;margin:30px auto 0;max-width:420px;background:linear-gradient(90deg,#d3cab9,#f8f4ec 40%,#c4baa7);border-radius:6px 6px 46% 46% / 6px 6px 14% 14%;padding:34px 22px 44px;box-shadow:0 18px 26px -18px rgba(40,30,10,.5)}
.cup::before{content:"";position:absolute;left:0;right:0;top:-10px;height:22px;border-radius:50%;background:#ded5c5;box-shadow:inset 0 -6px 0 #6d7f4e}
.kanji{display:grid;grid-template-columns:repeat(5,1fr);gap:6px}
.kanji button{font-family:"Shippori Mincho B1",serif;font-size:30px;line-height:1;padding:10px 0;background:none;border:none;color:var(--main);cursor:pointer;border-radius:4px}
.kanji button[aria-pressed="true"]{background:var(--main);color:#fff}
.yomi{min-height:3.6em;margin-top:16px;text-align:center;background:#fff;border:1px solid var(--line);padding:10px;font-size:15px}
.yomi b{font-family:"Shippori Mincho B1",serif;font-size:22px;margin-right:6px}
.note{font-size:13px;color:var(--sub);margin-top:10px;text-align:center}
@media(min-width:901px) and (max-width:1100px){.str-t{padding-left:2px!important;padding-right:2px!important;gap:8px!important}}
@media(max-width:1000px){section .wrap{grid-template-columns:minmax(0,1fr) auto auto minmax(0,1fr)!important}section .wrap>h2{grid-column:2!important;max-height:9.5em}section .wrap>.lead{grid-column:3!important;max-height:13em}.yuno .big{opacity:.06!important;right:auto!important;left:-40px!important;top:40px!important;z-index:0}section .wrap>h2,section .wrap>.lead{grid-row:2!important}section .wrap>:not(.s-sc):not(h2):not(.lead):not(.big){grid-column:1/-1!important;grid-row:auto!important;margin-top:22px}}
""",
 js="""(function(){const box=document.getElementById("kanji"),out=document.getElementById("yomi");box.addEventListener("click",e=>{const b=e.target.closest("button");if(!b)return;box.querySelectorAll("button").forEach(x=>x.setAttribute("aria-pressed","false"));b.setAttribute("aria-pressed","true");out.innerHTML=`<b>${b.textContent}</b>${b.dataset.y}　旬の目安：${b.dataset.s}`})})();""",
)

SORA = dict(eyebrow="SUSHIDOKORO SHIOMI — EDOMAE SUSHI", tate="一貫ずつ、江戸前。", wm={"scene": "Edomae", "menu": "Nigiri", "demae": "Delivery", "access": "Welcome"}, dark="#12161B", card="#FBFAF5")


# --- 参考デモ（Cafe Sora）と同じ並びにする ---
from sora_struct import strengths as _st, restructure as _rs
G["sections"] = _rs(G["sections"] + [_st("当店の強みは、<br>この3つです。", "派手なことはしません。代わりに、この3つを毎日続けています。", [('仕入れ', '朝、市場で見て<br>その日の魚を決める。', 'いい魚がない日は、無理に握りません。<br>品書きは毎日変わります。', 'https://images.unsplash.com/photo-1617196034796-73dfa7b1fd56?auto=format&fit=crop&w=700&h=760&q=70', '握り寿司のイメージ写真'), ('シャリ', '赤酢の、<br>少しかための酢飯。', 'ネタの味を引き立てる、きりっとした酢飯。<br>一貫ずつ、手で握ります。', 'https://images.unsplash.com/photo-1724115890005-a610449d9ab7?auto=format&fit=crop&w=700&h=760&q=70', '寿司のイメージ写真'), ('カウンター', '目の前で握る、<br>一貫ずつ。', 'おまかせも、お好みも。<br>食べるペースに合わせてお出しします。', 'https://images.unsplash.com/photo-1563612116625-3012372fccce?auto=format&fit=crop&w=700&h=760&q=70', '寿司のイメージ写真')])])
SORA["wm"] = {**SORA.get("wm", {}), "strengths": "Strengths", "seats": "Seats"}

SORA["css"] = 'body{background:#E8EDEF}.scene,.str{background:#EEF2F3}.seats,.demae{background:#DCE4E8}.s-band{background-image:repeating-linear-gradient(90deg,rgba(20,24,29,.10) 0 14px,transparent 14px 28px)}.s-sc .n{border-color:#B3302A;color:#B3302A}'
SORA["dark_sections"] = ['work', 'faq']
SORA["dark_sections"] = ['work', 'faq']

SORA["dark_sections"] = []
SORA["css"] += ".work,.rv{background:#D3DDE3}"

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 kanban={"title": "まずは、この3つを。", "lead": "常連さんがまず頼む、当店の名物です。",
         "items": [("漬けまぐろ", "2貫 880円", "赤身を醤油に漬けて、味をなじませてから握ります。", U("photo-1563612116625-3012372fccce", 900, 900), "にぎり寿司の盛り合わせのイメージ写真"),
                   ("昆布締めの白身", "2貫 770円", "その日の白身を昆布で締めて、やわらかな甘みに。", U("photo-1724115890005-a610449d9ab7", 900, 900), "白身のにぎり寿司のイメージ写真"),
                   ("煮穴子", "2貫 990円", "ふっくら煮た穴子に、煮詰めたツメを塗って仕上げます。", U("photo-1617196034796-73dfa7b1fd56", 900, 900), "にぎり寿司のイメージ写真")],
         "more": ("#menu", "お品書きをすべて見る")},
 story={"title": "特上にぎりは、<br>食べる順で味が変わります。", "lead": "白身から始めて、最後は甘い一貫で締めます。",
        "src": "img/work.webp", "alt": "まな板の上でまぐろの柵を包丁で切り分けるイメージ写真",
        "steps": [("起", "まずは白身から。昆布で締めた身の、やわらかな甘みを楽しみます。"),
                  ("承", "次はひかり物。酢で締めた身のきりっとした酸味で、口の中を整えます。"),
                  ("転", "赤身と中トロへ。醤油に漬けた赤身は、脂の厚みをしっかり感じられる一貫です。"),
                  ("結", "最後は穴子か巻物で締めます。煮詰めたツメの甘さが、ご飯をまとめてくれます。")]},
 anshin={"title": "ご来店の前に", "lead": "はじめてのお客様に、先にご案内しています。",
         "tags": ["当日予約OK", "カウンター席あり", "個室あり", "お子様連れOK", "出前・お持ち帰りOK", "カード可"],
         "rows": [("席数", "カウンター8席・小上がり8席・2階座敷20名"), ("個室・貸切", "2階座敷（ご法事・ご宴会は貸切でご利用いただけます）"),
                  ("お支払い", "現金・クレジットカード・交通系IC・QR決済"), ("キャンセル規定", "前日までは無料。当日のキャンセルはお電話でご相談ください。"),
                  ("予約の締め切り", "ご来店の前日17時まで（当日は空きがあればお電話で承ります）")],
         "notes": ["ご予約は、来店の時刻と人数をお電話でお知らせください。", "2階座敷をご法事でご利用の場合は、お料理の内容を事前にご相談ください。", "出前は前日までにご注文ください。"]},
 people={"title": "握るのは、<br>この人です。", "lead": "毎朝の仕入れから、一貫ずつ。",
         "items": [{"ini": "T", "role": "二代目店主", "name": "たかはし", "stats": [("28", "年", "握り歴"), ("5", "時", "毎朝、市場で魚を選び始める時刻"), ("2", "代目", "先代から続く、この町の寿司")],
                    "quals": ["調理師", "寿司店での修業"], "msg": "その日の魚を見てから、品書きを決めています。"}]},
 updates={"title": "最近の、<br>お店のこと。", "lead": "仕入れの話と、年末のお知らせです。",
          "items": [("12.01", "お知らせ", "年末のお寿司・桶のご予約を承ります", "img/demae.webp", "黒い器に盛り合わせたにぎり寿司のイメージ写真"),
                    ("11.15", "季節のネタ", "寒ぶりなど、冬のネタが入り始めました", U("photo-1724115890005-a610449d9ab7", 600, 600), "上にぎりのイメージ写真"),
                    ("11.01", "今日の仕入れ", "朝は市場で、まぐろの柵を一本ずつ選んでいます", "img/work.webp", "まな板の上でまぐろの柵を包丁で切り分けるイメージ写真")]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'fiber', 'pat': 'seigaiha', 'alt': 'asanoha', 'dark': 'velvet', 'darkpat': 'seigaiha', 'glow': '#ffffff', 'op': '.09'}


# =====================================================================
# 店舗固有の差し替え（ここだけ書き換える。上のお手本の中身は削らない）
#   差し替えてよいもの：店名・地域・ジャンル語・マップ/座標・分かっている住所/電話/営業時間
#   差し替えないもの  ：品書き・価格・店主紹介・強み等のサンプル内容（build が「表示例」注記を付ける）
# =====================================================================
G.update(
    area_line="板橋区坂下　町の寿司店",
    name_small="",
    name_big="折鶴寿司",
    title_genre="寿司",
    description="板橋区坂下の寿司店「折鶴寿司」のご案内（営業用サンプル）。カウンター7席・テーブル席の全15席。志村三丁目駅から徒歩約7分。",
    share_title="折鶴寿司（板橋区坂下の寿司）",
    topper='<div class="noren" aria-hidden="true"><span></span><span></span><span></span><span></span><b>折鶴</b></div>',
    schema="Restaurant",
)
SUBS = [("2<small>代目</small>", "7<small>席</small>"), ("先代から続く、<wbr>この<wbr>町の<wbr>寿司", "カウンターで<wbr>握りを<wbr>味わえます"), ("JR船橋駅から歩いて5分", "都営三田線 志村三丁目駅から歩いて約7分"), ("船橋・本町", "板橋区坂下"), ("船橋", "板橋"),
        ("昭和四十八年創業", ""), ("昭和四十八年に先代が", "先代の頃から"), ("毎週火曜日です", "毎週火曜日・水曜日です"), ("店休日（毎週火曜）", "店休日（毎週火曜・水曜）"),
        ("二代目店主", "店主"), ("二階座敷", "座敷"), ("2階座敷", "座敷"), ("カウンター8席・小上がり8席", "カウンター7席・4名テーブル2卓"), ("カウンター 8席", "カウンター 7席")]
