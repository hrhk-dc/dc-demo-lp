"""実店舗デモ：demo-lp/2026-12-05/udou-sakashita-w4n7（お手本 genres/soba.py の全コピーから作成）
お手本の構造・全セクション・機能は削らない。書き換えるのは末尾の「店舗固有の差し替え」ブロックだけ。
トップ画像・メニュー写真など：お手本の img/ と同じ枚数・配置が自動でコピーされる（ジャンルに合う画像）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "food-soba", "そば・うどん", "飲食店", 70
RESEARCH = ["手打そば 清庵", "手打そば うどん 富", "手打ちそば 福伝", "本格手打ちそば 野の花", "手打そば 満志粉", "手打ち蕎麦 藤かけ", "手打ちそば さくら", "有喜屋（ぐるなび）", "手打そば 登茂吉"]

import json, pathlib
OUT = "demo-lp/2026-12-05/udou-sakashita-w4n7"
TEMPLATE = "soba"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

noodles = "".join(f'<path d="M{20+i*7} 30q{(-1)**i*4} 14 0 28t0 28" fill="none" stroke="#9B8B6E" stroke-width="3.2" stroke-linecap="round"/>' for i in range(20))
defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="3"/><feDisplacementMap in="SourceGraphic" scale="1.6"/></filter>'
 '<linearGradient id="gSoba" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B9AA8A"/><stop offset="1" stop-color="#8A7A5E"/></linearGradient>'
 '<linearGradient id="gTen" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F3D27C"/><stop offset="1" stop-color="#D59A3A"/></linearGradient>'
 '<symbol id="seiro" viewBox="0 0 200 120"><rect x="10" y="70" width="180" height="40" fill="#5A3A22" stroke="#1E1B18" stroke-width="2"/><rect x="10" y="62" width="180" height="12" fill="#3A2416"/>'
 '<path d="M14 66h172" stroke="#C9A06A" stroke-width="1"/><path d="M22 66c4-70 152-70 156 0z" fill="url(#gSoba)"/>' + "".join(f'<path d="M{34+i*9} 64q{6 if i<7 else -6}-24 {14 if i<7 else -14}-40" stroke="#6E604A" stroke-width="2" fill="none" opacity=".7"/>' for i in range(15)) + '<path d="M70 22q24 10 56-4" stroke="#1d2a1d" stroke-width="6" stroke-linecap="round" opacity=".85"/></symbol>'
 '<symbol id="choko" viewBox="0 0 80 80"><path d="M10 20h60l-6 50H16z" fill="#F4EFE4" stroke="#1E1B18" stroke-width="2"/><ellipse cx="40" cy="20" rx="30" ry="7" fill="#3A2416"/><path d="M14 40h52" stroke="#2E4A6B" stroke-width="5"/></symbol>'
 '<symbol id="ten" viewBox="0 0 120 70"><path d="' + blob(60, 40, 52, 16, 12, .25, 4, -.2, .12) + '" fill="url(#gTen)"/><path d="M14 46l-10 8M108 30l8-10" stroke="#E2683F" stroke-width="5" stroke-linecap="round"/><path d="' + blob(40, 22, 22, 10, 10, .3, 7) + '" fill="url(#gTen)"/><path d="M30 20q10-6 20 0" stroke="#6E9A4E" stroke-width="4" fill="none"/></symbol>'
 '<symbol id="kamo" viewBox="0 0 120 90"><path d="M10 30h100l-10 56H20z" fill="#2E2A26" stroke="#1E1B18" stroke-width="2"/><ellipse cx="60" cy="30" rx="50" ry="12" fill="#6B4022"/>' + "".join(f'<ellipse cx="{x}" cy="30" rx="12" ry="6" fill="#B56A5A" stroke="#7a3a2a"/>' for x in (36, 60, 84)) + '<rect x="50" y="22" width="14" height="6" rx="2" fill="#7FA34B"/></symbol>'
 '<symbol id="ishiusu" viewBox="0 0 160 120"><ellipse cx="80" cy="96" rx="74" ry="18" fill="#7d7a74" stroke="#1E1B18" stroke-width="2"/><rect x="10" y="66" width="140" height="30" fill="#9a968e"/><ellipse cx="80" cy="66" rx="70" ry="16" fill="#b5b1a8" stroke="#1E1B18" stroke-width="2"/>'
 '<rect x="20" y="36" width="120" height="30" fill="#a8a49b" stroke="#1E1B18" stroke-width="2"/><ellipse cx="80" cy="36" rx="60" ry="13" fill="#c4c0b6" stroke="#1E1B18" stroke-width="2"/><circle cx="80" cy="36" r="6" fill="#5a564f"/><path d="M130 40l26-26" stroke="#5A3A22" stroke-width="7" stroke-linecap="round"/>'
 '<path d="M16 100q20 10 40 4" stroke="#E8E1CF" stroke-width="6" stroke-linecap="round"/></symbol>'
 '<symbol id="mendai" viewBox="0 0 300 120"><rect x="0" y="60" width="300" height="60" fill="#C9A06A"/><path d="M0 60h300" stroke="#1E1B18" stroke-width="2"/><path d="' + blob(140, 54, 110, 14, 12, .05, 2) + '" fill="#E7DCC4" stroke="#1E1B18" stroke-width="1.5"/>'
 '<rect x="40" y="20" width="200" height="12" rx="6" fill="#7a5a36" transform="rotate(-6 140 26)"/><path d="M250 30h40l-4 36h-40z" fill="#c4ccd1" stroke="#1E1B18" stroke-width="2"/><rect x="250" y="14" width="44" height="16" fill="#5A3A22"/></symbol>'
)

hero = ('<svg class="hero-ill" viewBox="0 0 360 270" role="img" aria-label="うどんとかき揚げのイメージイラスト"><rect x="10" y="10" width="340" height="210" rx="6" fill="#E9E1CF"/>'
        '<circle cx="270" cy="70" r="46" fill="#2E4A6B"/><g filter="url(#rough)"><rect x="0" y="200" width="360" height="70" fill="#5A3A22"/>'
        '<use href="#seiro" x="6" y="70" width="250" height="150"/><use href="#choko" x="240" y="150" width="76" height="76"/><use href="#ten" x="210" y="214" width="120" height="70"/></g>'
        '<text x="300" y="30" font-family="Yuji Syuku,serif" font-size="22" fill="#F4EFE4" style="writing-mode:vertical-rl" writing-mode="vertical-rl">手打</text></svg>')

def ill(label, sym, vb="0 0 200 120", extra=""):
    return f'<svg viewBox="{vb}" role="img" aria-label="{label}のイメージイラスト"><g filter="url(#rough)"><use href="#{sym}"/>{extra}</g></svg>'

WARI = [("hiya", "冷たい", 80, "水でしめた麺。コシがいちばん強く、噛むほどに小麦の甘みが出ます。", "だしをかけたぶっかけで。かき揚げと一緒に。"),
        ("kama", "釜揚げ", 55, "ゆでたてをそのまま。もちっとやわらかく、のどごしも楽しめます。", "温かいつけだしにくぐらせて。"),
        ("kake", "温かい", 65, "温かいだしに入れた麺。だしの香りと、麺のやさしい食感を一緒に。", "かけうどんに、ちくわ天をのせて。")]
wari = sec("wari", "wari", h2("冷たいか、温かいか。<br>食べ方で変わる味。", "食べ方を選ぶと、麺のコシとのどごしの目安が出ます。") +
  '<div class="wtabs" role="tablist">' + "".join(f'<button type="button" role="tab" aria-selected="{"true" if i==1 else "false"}" data-p="{p}" data-d="{d}" data-e="{e}">{n}</button>' for i, (k, n, p, d, e) in enumerate(WARI)) + '</div>'
  '<div class="wbox"><div class="bar" aria-hidden="true"><span id="wb"></span></div><p class="wl"><span>コシ <b id="wp">80</b>%</span><span>のどごし <b id="wq">20</b>%</span></p>'
  '<p id="wd" class="wd"></p><p class="we" id="we"></p></div><p class="note">食べ方ごとの目安は表示例です。お店のうどんに合わせて書き直します。</p>')

C = dict(main="#1E1B18", main2="#2E2A26", paper="#F4EFE4", wood="#E9E1CF", acc="#2E4A6B", ink="#1E1B18", gold="#B9AA8A", line="#d6ccb6", on="#F4EFE4", sub="#625a4f")
G = dict(
 place=place, title_genre="讃岐うどん", description="板橋区・坂下の讃岐うどん「う道」のご案内（営業用サンプル）。",
 fonts_href="https://fonts.googleapis.com/css2?family=Yuji+Syuku&family=Shippori+Mincho+B1:wght@500;700&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap",
 font_head='"Shippori Mincho B1",serif', font_body='"Zen Kaku Gothic New",sans-serif', font_name='"Yuji Syuku",serif', name_weight=400, colors=C,
 tex=dict(paper=fibers(.55,.48,.36), wood=fibers(.5,.42,.3,.6), main=noise(1,1,1,.05,".7",4), alt=fibers(.55,.48,.36)),
 defs=defs, topper='<div class="sudare" aria-hidden="true"></div>',
 area_line="板橋区・坂下　志村三丁目　讃岐うどん", name_small="讃岐うどん", name_big="う道",
 catch="讃岐で修行した店主の、<br>前日に仕込む麺と、<br>厚みのあるかき揚げ。", est="麺がなくなり次第、閉店です", hero=hero, btn2=("#menu", "お品書きを見る"), fixed2=("#menu", "品書き"),
 nav=[("#menu", "お品書き", "menu"), ("#wari", "麺の話", "first"), ("#reserve", "ご予約", "cal"), ("#access", "営業時間", "pin")],
 share_title="う道（板橋区坂下の讃岐うどん）", schema="Restaurant",
 sections=[
  scene("今日は、<br>どのうどんに。", "冷たいぶっかけ、温かいかけ、かき揚げと一緒に。", [("冷たいうどんで", "ぶっかけ<br>コシを", "#menu"), ("かき揚げと", "かき揚げ<br>ぶっかけ", "#menu"), ("温かいうどんで", "かけ・釜揚げ", "#menu"), ("ご来店前に", "お席・<br>営業時間", "#seats")]),
  menu_cards("お品書き", "うどんは冷たい・温かいから選べます。大盛りもご相談ください。", [
    ("ぶっかけうどん（冷）", "800円", None, "冷たい麺に、だしをかけて。麺のコシがいちばん分かります", ill("ぶっかけうどん", "seiro")),
    ("かき揚げぶっかけ", "1,100円", "看板", "厚みのあるかき揚げをのせた、一番人気の一杯", ill("かき揚げぶっかけ", "seiro", extra='<use href="#ten" x="120" y="0" width="80" height="47"/>')),
    ("釜揚げうどん", "900円", "人気", "ゆでたてを、温かいつけだしで。寒い日に", ill("釜揚げうどん", "kamo", "0 0 120 90"))],
    [("かけうどん（温）", "800円"), ("ちくわ天", "150円"), ("かき揚げ（単品）", "400円"), ("大盛り", "＋100円")]),
  wari,
  work("打つ、寝かせる、<br>切る。", ill("麺台", "mendai", "0 0 300 120", '<use href="#ishiusu" x="0" y="0" width="120" height="90"/>'),
       [("打つ", "讃岐で修行した店主が、麺を打ちます。"), ("寝かせる", "麺は前日に仕込み、じっくり寝かせます。"), ("ゆでる", "注文を受けてから、ゆでたてを。かき揚げも揚げたてです。")], "内容は、お店の実際のやり方に合わせて書き直します。"),
  greeting("ごあいさつ", ["讃岐で修行したうどんを、", "ご夫婦で切り盛りしています。", "麺は前日に仕込み、", "ゆでたてをお出しします。", "麺がなくなったら、", "その日はおしまいです。"], "店主", "う道", "う<br>道"),
  space("席のご案内", '<svg viewBox="0 0 340 220" role="img" aria-label="店内の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#1E1B18" stroke-width="2"><rect x="8" y="8" width="324" height="190"/><rect x="24" y="24" width="120" height="56" fill="#E9E1CF"/><rect x="160" y="24" width="156" height="150" fill="#efe9d8"/><path d="M160 98h156" stroke-dasharray="4 4"/><path d="M200 198v-14h50v14" stroke="#2E4A6B"/></g>'
        + "".join(f'<rect x="{x}" y="110" width="40" height="40" fill="#fff" stroke="#1E1B18"/>' for x in (24, 84)) +
        '<g font-family="Zen Kaku Gothic New,sans-serif" font-size="12" fill="#1E1B18"><text x="84" y="50" text-anchor="middle">厨房</text><text x="84" y="68" text-anchor="middle" font-size="10">（カウンター越し）</text><text x="70" y="166" text-anchor="middle">カウンター席</text><text x="238" y="64" text-anchor="middle">テーブル席</text><text x="238" y="140" text-anchor="middle">全16席（目安）</text><text x="225" y="195" text-anchor="middle" fill="#2E4A6B" font-size="11">入口</text></g></svg>',
        [("席数", "カウンターとテーブル席、あわせて16席（目安）。"), ("禁煙", "店内は全席禁煙です。"), ("お子様連れ", "お子様連れのご来店は、お気軽にご相談ください。"), ("厨房", "ご夫婦で営む、アットホームな店内です。")]),
  review(place, ["麺にこだわりがある", "かき揚げの厚みがすごい", "全席禁煙で入りやすい"]),
  reserve("ご予約・お問い合わせ", "日にち・人数・時間を選ぶだけ。お昼のお席は予約なしでどうぞ。", line_text="麺の売り切れによる早じまいなどをお知らせ。"),
  news([], "店休日（日曜・火曜）"),
  faq([("定休日はいつですか？", "掲載情報では日曜・火曜が定休日です（祝日は営業）。麺がなくなりしだい閉店します。"), ("かき揚げはいつでもありますか？", "数に限りがあります。"), ("子ども連れでも大丈夫ですか？", "お気軽にご相談ください。"),
       ("持ち帰りはできますか？", None), ("アレルギーのある方向けのメニューはありますか？", None), ("駐車場はありますか？", None), ("カードや電子マネーは使えますか？", None)]),
  access(place, "都営三田線 志村三丁目駅から歩いて8分", "%E6%9D%B1%E4%BA%AC%E9%83%BD%E6%9D%BF%E6%A9%8B%E5%8C%BA%E5%9D%82%E4%B8%8B1-22-15+%E3%81%86%E9%81%93"),
 ],
 css="""
.sudare{height:22px;background:repeating-linear-gradient(90deg,#8a6a3e 0 3px,#c9a46a 3px 9px);border-bottom:3px solid #3A2416}
.fv h1 .nm{font-size:clamp(78px,24vw,160px);letter-spacing:.06em}
h2{letter-spacing:.1em}
.mcard{background:#2E2A26}
.wari{background:var(--paper)}
.wtabs{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:22px}
.wtabs button{min-height:56px;border:2px solid #1E1B18;background:#fff;font-family:"Yuji Syuku",serif;font-size:22px;cursor:pointer}
.wtabs button[aria-selected="true"]{background:#1E1B18;color:#F4EFE4}
.wbox{background:#fff;border:2px solid #1E1B18;padding:16px;margin-top:12px}
.bar{height:22px;background:#E9E1CF;border:1px solid #1E1B18}
.bar span{display:block;height:100%;background:#8A7A5E;transition:width .4s}
.wl{display:flex;justify-content:space-between;font-size:14px;margin-top:4px}
.wl b{font-size:20px}
.wd{margin-top:10px}
.we{margin-top:6px;background:#E9E1CF;padding:6px 10px;font-weight:700}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.aisatsu{background:#2E2A26!important}
""",
 js="""(function(){const bs=[...document.querySelectorAll(".wtabs button")];function sel(b){bs.forEach(x=>x.setAttribute("aria-selected",x===b));const p=+b.dataset.p;document.getElementById("wb").style.width=p+"%";document.getElementById("wp").textContent=p;document.getElementById("wq").textContent=100-p;document.getElementById("wd").textContent=b.dataset.d;document.getElementById("we").textContent="おすすめ："+b.dataset.e}
bs.forEach(b=>b.onclick=()=>sel(b));sel(bs[1]);})();""",
)


# --- う道（うどん店）用：写真は生成した同じ1枚から切り出したローカル画像に差し替え ---
import sora_conf as _sc
_LOCAL = {31318769: "img/p1.webp", 34239739: "img/p2.webp", 36617968: "img/p3.webp", 2098135: "img/p1.webp", 2098131: "img/p3.webp"}
_sc.PX = lambda i, w=900, h=600: _LOCAL.get(i, "img/p2.webp")
_sc.CONF["soba"].update(
    alt="かき揚げをのせた讃岐うどんのイメージ写真", eyebrow="UDOU — SANUKI UDON", tate="前日に仕込んで、ゆでたてを。",
    wm={"scene": "Udon", "menu": "Menu", "wari": "Noodle", "access": "Welcome"},
    str=[("麺", "讃岐で修行した、<br>店主の麺。", "麺は前日に仕込みます。<br>讃岐で修行した店主が、ご夫婦で営んでいます。", 2, "うどんのイメージ写真"),
         ("かき揚げ", "厚みのある、<br>かき揚げ。", "かき揚げぶっかけが名物です。<br>揚げたてを、麺の上にのせて。", 3, "かき揚げをのせたうどんのイメージ写真"),
         ("お店", "全席禁煙の、<br>小さなお店。", "カウンターとテーブル席のお店です。<br>麺がなくなり次第の閉店です。", 4, "うどんとかき揚げのイメージ写真")])

from sora_conf import apply_sora
apply_sora(globals(), "soba")

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 kanban={"title": "まずは、この3つを。", "lead": "讃岐うどんを、厚みのあるかき揚げと一緒に。",
         "items": [("かき揚げぶっかけ", "1,100円", "厚みのあるかき揚げをのせた、一番人気の一杯です。", PX(31318769, 900, 900), "かき揚げをのせたうどんのイメージ写真"),
                   ("ぶっかけうどん（冷）", "800円", "冷たい麺に、だしをかけて。コシがよく分かります。", PX(34239739, 900, 900), "うどんとかき揚げのイメージ写真"),
                   ("釜揚げうどん", "900円", "ゆでたてを、温かいつけだしで。もちっとした食感です。", PX(36617968, 900, 900), "うどんのイメージ写真")],
         "more": ("#menu", "お品書きをすべて見る")},
 story={"title": "かき揚げぶっかけは、<br>四つの味で楽しみます。", "lead": "麺と、かき揚げと、だしを順番に。",
        "src": PX(31318769, 900, 1100), "alt": "かき揚げをのせたうどんのイメージ写真",
        "steps": [("起", "まずは、だしの香りから。ふわりと湯気が立ちます。"),
                  ("承", "麺をそのまま一口。小麦の甘みと、コシが先に広がります。"),
                  ("転", "かき揚げをだしに少しだけひたして。衣の香ばしさとねぎの香りが重なります。"),
                  ("結", "最後は、だしまで。かき揚げの衣がだしを含んで、味が変わります。")]},
 anshin={"title": "ご来店の前に", "lead": "お一人でも、ご家族でも。",
         "tags": ["予約なしでOK", "全16席（目安）", "全席禁煙", "お子様連れOK", "麺がなくなり次第終了", "ご夫婦で営むお店"],
         "rows": [("席数", "カウンター・テーブル席（全16席の目安）"), ("個室・貸切", "個室はございません。貸切のご相談はお問い合わせください。"),
                  ("お支払い", "現金・クレジットカード・電子マネー"), ("キャンセル規定", "貸切のご相談は、前日までにご連絡ください。"),
                  ("予約の締め切り", "前日まで（当日のお席は、空きがあればご案内します）")],
         "notes": ["うどんは、ゆでてから出すまで少しお時間をいただく場合があります。", "麺がなくなり次第終了のため、お早めのご来店がおすすめです。", "お子様連れのご来店はお気軽にご相談ください。"]},
 people={"title": "うどんをつくるのは、<br>この二人です。", "lead": "讃岐で修行した店主が、ご夫婦で切り盛りしています。",
         "items": [{"ini": "U", "role": "店主", "name": "ご店主", "stats": [("1", "日前", "麺を仕込む日"), ("16", "席", "店内の席数（目安）"), ("2", "人", "ご夫婦で営むお店")],
                    "quals": ["讃岐での修業"], "msg": "麺は前日に仕込み、ゆでたてをお出しします。"}]},
 updates={"title": "最近の、<br>お店のこと。", "lead": "お店からのお知らせです。",
          "items": [("12.01", "お知らせ", "年末のご来店のご案内（表示例）", PX(2098135, 600, 600), "うどんのイメージ写真"),
                    ("11.20", "季節の新メニュー", "冬のだしを仕込み直しました（表示例）", PX(31318769, 600, 600), "うどんのイメージ写真"),
                    ("11.03", "お店のこと", "麺は前日に仕込んでいます（表示例）", PX(34239739, 600, 600), "うどんとかき揚げのイメージ写真")]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'fiber', 'pat': 'waves', 'alt': 'steam', 'dark': 'wood', 'darkpat': 'waves', 'glow': '#ffffff', 'op': '.10'}


# =====================================================================
# 店舗固有の差し替え（ここだけ書き換える。上のお手本の中身は削らない）
#   差し替えてよいもの：店名・地域・ジャンル語・マップ/座標・分かっている住所/電話/営業時間
#   差し替えないもの  ：品書き・価格・店主紹介・強み等のサンプル内容（build が「表示例」注記を付ける）
# =====================================================================
G.update(
    area_line="板橋区・坂下　讃岐うどん",      # FVの小さな地域行
    name_small="",                          # 店名を2行にする時の上の行（不要なら "" ）
    name_big="う道",                      # 店名（一番目立たせる）
    title_genre="讃岐うどん",
    description="板橋区・坂下の讃岐うどん「う道」のご案内（営業用サンプル）。",
    share_title="う道（讃岐うどん）",
)
# お手本の架空店舗の言葉 → この店の言葉（HTML全体を置換。長い語を先に）。名前・地域は build が自動でも置換する
SUBS = []
