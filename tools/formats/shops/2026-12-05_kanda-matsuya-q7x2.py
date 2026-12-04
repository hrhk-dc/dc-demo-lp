"""実店舗デモ：demo-lp/2026-12-05/kanda-matsuya-q7x2（お手本 genres/soba.py の全コピーから作成）
お手本の構造・全セクション・機能は削らない。書き換えるのは末尾の「店舗固有の差し替え」ブロックだけ。
トップ画像・メニュー写真など：お手本の img/ と同じ枚数・配置が自動でコピーされる（ジャンルに合う画像）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "food-soba", "そば・うどん", "飲食店", 70
RESEARCH = ["手打そば 清庵", "手打そば うどん 富", "手打ちそば 福伝", "本格手打ちそば 野の花", "手打そば 満志粉", "手打ち蕎麦 藤かけ", "手打ちそば さくら", "有喜屋（ぐるなび）", "手打そば 登茂吉"]

import json, pathlib
OUT = "demo-lp/2026-12-05/kanda-matsuya-q7x2"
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

hero = ('<svg class="hero-ill" viewBox="0 0 360 270" role="img" aria-label="せいろに盛ったそばと、そばちょこ、天ぷらのイメージイラスト"><rect x="10" y="10" width="340" height="210" rx="6" fill="#E9E1CF"/>'
        '<circle cx="270" cy="70" r="46" fill="#2E4A6B"/><g filter="url(#rough)"><rect x="0" y="200" width="360" height="70" fill="#5A3A22"/>'
        '<use href="#seiro" x="6" y="70" width="250" height="150"/><use href="#choko" x="240" y="150" width="76" height="76"/><use href="#ten" x="210" y="214" width="120" height="70"/></g>'
        '<text x="300" y="30" font-family="Yuji Syuku,serif" font-size="22" fill="#F4EFE4" style="writing-mode:vertical-rl" writing-mode="vertical-rl">手打</text></svg>')

def ill(label, sym, vb="0 0 200 120", extra=""):
    return f'<svg viewBox="{vb}" role="img" aria-label="{label}のイメージイラスト"><g filter="url(#rough)"><use href="#{sym}"/>{extra}</g></svg>'

WARI = [("juwari", "十割", 100, "そば粉だけで打ちます。香りが強く、少しぼそっとした歯ざわり。", "まずは何もつけずに一口、それから塩で。"),
        ("niwachi", "二八", 80, "そば粉八割に小麦粉二割。のどごしがよく、つるっと食べられます。", "つゆを少しだけつけて、すすって。"),
        ("inaka", "田舎", 90, "甘皮ごと挽いた黒っぽいそば。太めで、噛むほど味が出ます。", "温かいつゆや、鴨せいろで。")]
wari = sec("wari", "wari", h2("十割と二八、<br>なにが違うの。", "そば粉の割合を選ぶと、食感とおすすめの食べ方が出ます。") +
  '<div class="wtabs" role="tablist">' + "".join(f'<button type="button" role="tab" aria-selected="{"true" if i==1 else "false"}" data-p="{p}" data-d="{d}" data-e="{e}">{n}</button>' for i, (k, n, p, d, e) in enumerate(WARI)) + '</div>'
  '<div class="wbox"><div class="bar" aria-hidden="true"><span id="wb"></span></div><p class="wl"><span>そば粉 <b id="wp">80</b>%</span><span>小麦粉 <b id="wq">20</b>%</span></p>'
  '<p id="wd" class="wd"></p><p class="we" id="we"></p></div><p class="note">打ち方と割合は表示例です。お店のそばに合わせて書き直します。</p>')

C = dict(main="#1E1B18", main2="#2E2A26", paper="#F4EFE4", wood="#E9E1CF", acc="#2E4A6B", ink="#1E1B18", gold="#B9AA8A", line="#d6ccb6", on="#F4EFE4", sub="#625a4f")
G = dict(
 place=place, title_genre="手打そば", description="上田・中央の「手打そば 石臼庵」。石臼で挽いた信州のそば粉を毎朝手打ち。十割と二八、揚げたての天ぷらと。",
 fonts_href="https://fonts.googleapis.com/css2?family=Yuji+Syuku&family=Shippori+Mincho+B1:wght@500;700&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap",
 font_head='"Shippori Mincho B1",serif', font_body='"Zen Kaku Gothic New",sans-serif', font_name='"Yuji Syuku",serif', name_weight=400, colors=C,
 tex=dict(paper=fibers(.55,.48,.36), wood=fibers(.5,.42,.3,.6), main=noise(1,1,1,.05,".7",4), alt=fibers(.55,.48,.36)),
 defs=defs, topper='<div class="sudare" aria-hidden="true"></div>',
 area_line="上田・中央　石臼挽き　手打そば", name_small="手打そば", name_big="石臼庵",
 catch="石臼で挽いて、<br>毎朝、打って、切る。<br>そばが無くなりしだい閉店です。", est="創業 昭和五十二年", hero=hero, btn2=("#menu", "お品書きを見る"), fixed2=("#menu", "品書き"),
 nav=[("#menu", "お品書き", "menu"), ("#wari", "そばの話", "first"), ("#reserve", "ご予約", "cal"), ("#access", "営業時間", "pin")],
 share_title="手打そば 石臼庵（上田のそば）", schema="Restaurant",
 sections=[
  scene("今日は、<br>どのそばに。", "冷たいそば、温かいそば、天ぷらと一緒に。", [("冷たいそばで", "もり・ざる<br>香りを", "#menu"), ("天ぷらと", "揚げたて<br>天ざる", "#menu"), ("温かいそばで", "鴨せいろ<br>かけそば", "#menu"), ("集まりに", "座敷で<br>そば会席", "#seats")]),
  menu_cards("お品書き", "そばは十割と二八から選べます。大盛りは＋200円。", [
    ("もりそば", "900円", None, "まずはそのまま。そばの香りがいちばん分かります", ill("もりそば", "seiro")),
    ("天ざる", "1,650円", "人気", "海老と季節の野菜の天ぷら。注文を受けてから揚げます", ill("天ざる", "seiro", extra='<use href="#ten" x="120" y="0" width="80" height="47"/>')),
    ("鴨せいろ", "1,700円", "看板", "温かい鴨のつけ汁で。冬の定番です", ill("鴨せいろ", "kamo", "0 0 120 90"))],
    [("かけそば", "900円"), ("天ぷら盛り合わせ", "800円"), ("そばがき", "700円"), ("日本酒（一合）", "700円〜")]),
  wari,
  work("挽く、打つ、<br>切る。", ill("石臼と麺台", "mendai", "0 0 300 120", '<use href="#ishiusu" x="0" y="0" width="120" height="90"/>'),
       [("挽く", "玄そばを石臼でゆっくり挽きます。熱を持たせないのがこつです。"), ("打つ", "その日の湿気を見て水の量を変え、毎朝打ちます。"), ("切る", "細さをそろえて切ります。そば湯もお楽しみに。")], "内容は、お店の実際のやり方に合わせて書き直します。"),
  greeting("ごあいさつ", ["父が始めたそば屋を継いで", "二十年になります。", "そばは、挽きたて・打ちたて・", "ゆでたてがいちばん。", "打った分がなくなったら、", "その日はおしまいです。"], "二代目", "石臼庵", "石<br>臼"),
  space("席のご案内", '<svg viewBox="0 0 340 220" role="img" aria-label="店内の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#1E1B18" stroke-width="2"><rect x="8" y="8" width="324" height="190"/><rect x="24" y="24" width="120" height="56" fill="#E9E1CF"/><rect x="160" y="24" width="156" height="150" fill="#efe9d8"/><path d="M160 98h156" stroke-dasharray="4 4"/><path d="M200 198v-14h50v14" stroke="#2E4A6B"/></g>'
        + "".join(f'<rect x="{x}" y="110" width="40" height="40" fill="#fff" stroke="#1E1B18"/>' for x in (24, 84)) +
        '<g font-family="Zen Kaku Gothic New,sans-serif" font-size="12" fill="#1E1B18"><text x="84" y="50" text-anchor="middle">打ち場</text><text x="84" y="68" text-anchor="middle" font-size="10">（ガラス越し）</text><text x="70" y="166" text-anchor="middle">テーブル 4名×2</text><text x="238" y="64" text-anchor="middle">小上がり</text><text x="238" y="140" text-anchor="middle">座敷（〜16名）</text><text x="225" y="195" text-anchor="middle" fill="#2E4A6B" font-size="11">入口</text></g></svg>',
        [("テーブル", "4名様×2卓。"), ("小上がり", "6名様まで。お子様連れに。"), ("座敷", "最大16名様。法事やそば会席のご相談も。"), ("打ち場", "入口横のガラス越しに、そばを打つところが見られます。")]),
  review(place, ["香りがいい", "天ぷらが揚げたて", "そば湯もおいしい"]),
  reserve("座敷・そば会席のご予約", "日にち・人数・時間を選ぶだけ。お昼のテーブル席は予約なしでどうぞ。", line_text="新そばの入荷や、売り切れによる早じまいをお知らせ。"),
  news([("11月10日", "新そばになりました。"), ("11月01日", "冬季限定の鴨せいろを始めました。"), ("10月20日", "年越しそばのご予約を承ります。")], "店休日（毎週月曜）"),
  faq([("定休日はいつですか？", "毎週月曜日です。そばがなくなりしだい閉店します。"), ("十割そばはいつでもありますか？", "数に限りがあります。"), ("子ども連れでも大丈夫ですか？", "小上がりのお席が使いやすいです。"),
       ("年越しそばの持ち帰りはできますか？", None), ("そばアレルギーの方向けのメニューはありますか？", None), ("駐車場はありますか？", None), ("カードや電子マネーは使えますか？", None)]),
  access(place, "しなの鉄道・JR 上田駅から歩いて8分", "%E4%B8%8A%E7%94%B0%E9%A7%85"),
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


from sora_conf import apply_sora
apply_sora(globals(), "soba")

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 kanban={"title": "まずは、この3つを。", "lead": "石臼で挽いたそばを、温かいつけ汁と天ぷらで。",
         "items": [("鴨せいろ", "1,700円", "温かい鴨のつけ汁で。冬はこれを目当てに来る方も多い一杯です。", PX(31318769, 900, 900), "そばのイメージ写真"),
                   ("天ざる", "1,650円", "海老と季節の野菜の天ぷら。注文を受けてから揚げます。", PX(34239739, 900, 900), "天ぷらと一緒に盛ったそばのイメージ写真"),
                   ("もりそば", "900円", "まずはそのまま。そばの香りがいちばん分かります。", PX(36617968, 900, 900), "せいろに盛ったそばのイメージ写真")],
         "more": ("#menu", "お品書きをすべて見る")},
 story={"title": "鴨せいろは、<br>四つの味で楽しみます。", "lead": "そばを、つけ汁に少しだけくぐらせて。",
        "src": PX(31318769, 900, 1100), "alt": "そばのイメージ写真",
        "steps": [("起", "まずは、つけ汁の香りから。鴨のだしが、ふわりと立ちます。"),
                  ("承", "そばをそのまま一口。挽きたての香りが、先に広がります。"),
                  ("転", "鴨肉とねぎを、つけ汁に少しだけ。脂の甘さとねぎの香りが重なります。"),
                  ("結", "最後はそば湯で割って。つけ汁の残りを、やさしく締めてくれます。")]},
 anshin={"title": "ご来店の前に", "lead": "お一人でも、座敷のお集まりでも。",
         "tags": ["予約なしでOK", "座敷あり（16名まで）", "小上がりあり", "お子様連れOK", "そば湯あり", "カード可"],
         "rows": [("席数", "テーブル4名×2卓・小上がり・座敷（〜16名）"), ("個室・貸切", "座敷は貸切でご利用いただけます（そば会席のご相談も承ります）"),
                  ("お支払い", "現金・クレジットカード・電子マネー"), ("キャンセル規定", "座敷は前日までにお電話でご連絡ください。"),
                  ("予約の締め切り", "18時まで（座敷・そば会席は前日までがおすすめです）")],
         "notes": ["そばは、ゆでてから出すまで少しお時間をいただく場合があります。", "座敷のご予約は、人数とそば会席の有無をお知らせください。", "お子様用のいすを、ご用意しています。"]},
 people={"title": "そばを打つのは、<br>この人です。", "lead": "父から継いだ、石臼とそば打ち台で。",
         "items": [{"ini": "S", "role": "二代目", "name": "さとう", "stats": [("20", "年", "そば打ちの経験"), ("2", "種", "十割と二八のそば"), ("6", "時", "毎朝、そば粉を挽き始める時刻")],
                    "quals": ["そば打ちの修業", "そば店での修業"], "msg": "その日の湿気を見て、水の量を決めています。"}]},
 updates={"title": "最近の、<br>お店のこと。", "lead": "年末のご予約と、冬のつけ汁のお知らせです。",
          "items": [("12.01", "お知らせ", "年末のそばのご予約を承ります（座敷は要相談）", PX(2098135, 600, 600), "そばのイメージ写真"),
                    ("11.20", "季節の新メニュー", "冬のつけ汁を仕込み直しました。鴨せいろの味が少し深くなっています", PX(31318769, 600, 600), "そばのイメージ写真"),
                    ("11.03", "今日の仕入れ", "玄そばを、石臼で挽く分だけ仕入れました", PX(34239739, 600, 600), "天ぷらと一緒に盛ったそばのイメージ写真")]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'fiber', 'pat': 'waves', 'alt': 'steam', 'dark': 'wood', 'darkpat': 'waves', 'glow': '#ffffff', 'op': '.10'}


# =====================================================================
# 店舗固有の差し替え（ここだけ書き換える。上のお手本の中身は削らない）
#   差し替えてよいもの：店名・地域・ジャンル語・マップ/座標・分かっている住所/電話/営業時間
#   差し替えないもの  ：品書き・価格・店主紹介・強み等のサンプル内容（build が「表示例」注記を付ける）
# =====================================================================
G.update(
    area_line="千代田区神田須田町　手打そば",
    name_small="",
    name_big="神田まつや",
    title_genre="手打そば",
    description="千代田区神田須田町の老舗そば店「神田まつや」のご案内（営業用サンプル）。明治17年創業。",
    share_title="神田まつや（神田須田町のそば店）",
    est="創業 明治十七年",
    catch="明治十七年から、<br>神田で打つ、<br>手打ちそば。",
)
SUBS = [("淡路町駅から歩いて8分", "淡路町駅から歩いて1分"), ("しなの<wbr>鉄道・JR 上田駅", "東京メトロ 淡路町駅"), ("<small>二代目</small><b>さとう</b>", "<small>店主</small><b>（表示例）</b>"), ("上田駅から歩いて8分", "淡路町駅から歩いて1分"), ("しなの鉄道・JR 上田駅", "東京メトロ 淡路町駅"), ("石臼庵", "神田まつや"), ("上田・中央", "千代田区神田須田町"), ("上田", "神田")]
