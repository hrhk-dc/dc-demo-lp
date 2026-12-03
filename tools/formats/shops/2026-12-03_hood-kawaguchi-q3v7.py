"""実店舗デモ：demo-lp/2026-12-03/hood-kawaguchi-q3v7（お手本 genres/cafe.py から作成）
文章はすべてお店に合わせて書き換えること。お手本の架空店舗の内容を残さない。
トップ画像：その店の業態に似たフリー素材の画像を OUT/img/hero-wide.webp（16:9）・hero-tall.webp（縦長）に置くと自動で使う。実店舗の写真・生成画像は使わない。
ほかの写真：photo("https://images.unsplash.com/…", "説明") を svg の代わりに渡す（出典は place.json の images）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "food-cafe", "カフェ・喫茶", "飲食店", 50
RESEARCH = ["44APARTMENT", "cafeRob", "CAFE CINNAMON", "カフェ・バッハ", "サラベス", "WASUGAZEN", "伊豆の華", "umie", "森の図書室", "ERIC ROSE",
            "ハスキージェラート", "ヤマとカワ珈琲店", "cafe neuf（時間帯別メニュー）", "カフェHPの必須6ページ（解説記事）"]

import json, pathlib
OUT = "demo-lp/2026-12-03/hood-kawaguchi-q3v7"
TEMPLATE = "cafe"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="6"/><feDisplacementMap in="SourceGraphic" scale="1.6"/></filter>'
 '<linearGradient id="gCup" x1="0" x2="1"><stop offset="0" stop-color="#e6ded0"/><stop offset=".45" stop-color="#fffdf7"/><stop offset="1" stop-color="#d8cfbf"/></linearGradient>'
 '<radialGradient id="gCof" cx=".45" cy=".4"><stop offset="0" stop-color="#8a5a34"/><stop offset="1" stop-color="#3e2412"/></radialGradient>'
 '<linearGradient id="gTart" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E9B96A"/><stop offset="1" stop-color="#B9782E"/></linearGradient>'
 '<linearGradient id="gToast" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F2D08E"/><stop offset="1" stop-color="#C98A3E"/></linearGradient>'
 '<linearGradient id="gSkyM" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#CFE3E6"/><stop offset="1" stop-color="#F7EBCB"/></linearGradient>'
 '<symbol id="cup" viewBox="0 0 160 120"><ellipse cx="80" cy="108" rx="70" ry="10" fill="#d8cfbf"/><ellipse cx="80" cy="104" rx="62" ry="8" fill="#fffdf7" stroke="#2F4A3A" stroke-width="2"/>'
 '<path d="M118 50c22 0 22 30 0 30" fill="none" stroke="#2F4A3A" stroke-width="7"/><path d="M118 50c22 0 22 30 0 30" fill="none" stroke="#fffdf7" stroke-width="3"/>'
 '<path d="M30 34h96l-8 58q-40 14-80 0z" fill="url(#gCup)" stroke="#2F4A3A" stroke-width="2"/><ellipse cx="78" cy="34" rx="48" ry="9" fill="url(#gCof)" stroke="#2F4A3A" stroke-width="2"/>'
 '<path d="M56 32q22 6 44-2" stroke="#d9b48a" stroke-width="2" fill="none" opacity=".7"/><path d="M40 60h76" stroke="#D8A23A" stroke-width="5"/></symbol>'
 '<symbol id="tart" viewBox="0 0 160 110"><ellipse cx="80" cy="96" rx="72" ry="12" fill="#fffdf7" stroke="#2F4A3A" stroke-width="2"/><path d="M20 70l100-40 22 30-8 22-106 0z" fill="url(#gTart)" stroke="#2F4A3A" stroke-width="2"/>'
 '<path d="M20 70l100-40 22 30z" fill="#F6E6C2" stroke="#2F4A3A" stroke-width="2"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="#2F4A3A" stroke-width="1"/>' for x, y, r, c in [(64,58,7,"#C73B4A"),(82,52,6,"#C73B4A"),(100,46,7,"#5C3A7A"),(112,54,6,"#C73B4A"),(92,60,5,"#5C3A7A")]) + '<path d="M80 40l8-8 4 6" fill="#6E9A4E"/></symbol>'
 '<symbol id="toast" viewBox="0 0 160 110"><ellipse cx="80" cy="96" rx="72" ry="12" fill="#fffdf7" stroke="#2F4A3A" stroke-width="2"/><path d="M34 88V44q0-22 46-22t46 22v44z" fill="url(#gToast)" stroke="#2F4A3A" stroke-width="2"/>'
 '<path d="M44 84V48q0-16 36-16t36 16v36z" fill="#FBEBC6"/><rect x="64" y="50" width="30" height="18" rx="3" fill="#F7D96A" stroke="#d6b23a"/><path d="M50 60h20M90 76h18" stroke="#e6c992" stroke-width="2"/></symbol>'
 '<symbol id="plant" viewBox="0 0 80 120"><path d="M20 80h40l-6 36H26z" fill="#C9A06A" stroke="#2F4A3A" stroke-width="2"/>' + "".join(f'<path d="M40 82C{a} {b} {c} {d} {e} {f}" fill="none" stroke="#5E8A4A" stroke-width="3"/><ellipse cx="{e}" cy="{f}" rx="9" ry="5" fill="#7FAF62" transform="rotate({g} {e} {f})"/>' for a, b, c, d, e, f, g in [(36,60,20,50,14,36,-30),(42,56,56,40,64,26,30),(40,50,40,30,40,12,90),(38,70,24,70,16,62,-10),(44,70,58,66,66,56,20)]) + '</symbol>'
 '<symbol id="roaster" viewBox="0 0 200 160"><rect x="40" y="30" width="110" height="80" rx="40" fill="#2F4A3A" stroke="#1d2e24" stroke-width="3"/><circle cx="95" cy="70" r="22" fill="#D8A23A" stroke="#1d2e24" stroke-width="3"/><circle cx="95" cy="70" r="10" fill="#3e2412"/>'
 '<rect x="80" y="4" width="30" height="28" fill="#8f979c" stroke="#1d2e24" stroke-width="2"/><path d="M60 110v40M130 110v40" stroke="#1d2e24" stroke-width="6"/><ellipse cx="160" cy="130" rx="34" ry="10" fill="#8f979c" stroke="#1d2e24" stroke-width="2"/>'
 + "".join(f'<ellipse cx="{x}" cy="{y}" rx="5" ry="3.5" fill="#5a3418" transform="rotate({a} {x} {y})"/>' for x, y, a in [(146,126,20),(158,124,-10),(170,128,30),(152,132,-20),(166,133,10),(176,124,0)]) + '</symbol>'
)

hero = ('<svg class="hero-ill" viewBox="0 0 360 280" role="img" aria-label="朝の光が入る窓辺のテーブルに置かれたコーヒーとタルトのイメージイラスト"><g filter="url(#rough)">'
        '<rect x="40" y="10" width="280" height="190" rx="140" ry="140" fill="url(#gSkyM)" stroke="#2F4A3A" stroke-width="4"/><path d="M180 10v190M40 110h280" stroke="#2F4A3A" stroke-width="4"/>'
        '<path d="M60 40l40 160M110 30l30 170" stroke="#fff" stroke-width="10" opacity=".35"/>'
        '<rect x="0" y="196" width="360" height="84" fill="#C9A06A"/><path d="M0 196h360" stroke="#2F4A3A" stroke-width="4"/><path d="M0 230h360M0 258h360" stroke="#b08a55" stroke-opacity=".5"/>'
        '<use href="#plant" x="250" y="96" width="80" height="120"/><use href="#cup" x="30" y="150" width="160" height="120"/><use href="#tart" x="170" y="176" width="140" height="96"/></g>'
        '<g class="steam" fill="none" stroke="#fff" stroke-width="3" stroke-opacity=".9"><path d="M96 168q-8-12 0-24t0-24"/><path d="M120 164q-8-12 0-24t0-24"/></g></svg>')

def ill(label, sym, w=160, h=110):
    return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}のイメージイラスト"><g filter="url(#rough)"><use href="#{sym}"/></g></svg>'

TIMES = [("asa", "朝", "9:00〜11:00", "モーニング", [("厚焼きトーストセット", "650円", "ドリンク代＋100円でも"), ("ゆで卵とサラダ", "＋150円", "")], "#CFE3E6"),
         ("hiru", "昼", "11:30〜14:00", "ランチ", [("本日のキッシュプレート", "1,200円", "スープ・サラダ付き"), ("ナポリタン", "1,000円", "")], "#F7E3A6"),
         ("gogo", "午後", "14:00〜18:00", "カフェ", [("季節のタルト", "600円", "ドリンクとセットで1,000円"), ("焼き菓子の盛り合わせ", "700円", "")], "#F2C7A0")]
toki = sec("toki", "toki", h2("時間によって、<br>品書きが変わります。", "朝はトースト、昼はキッシュ、午後はタルト。いまの時間に合わせて開きます。") +
  '<div class="tabs" role="tablist">' + "".join(f'<button type="button" role="tab" id="t-{k}" aria-controls="p-{k}" aria-selected="false" data-c="{c}"><b>{n}</b><small>{t}</small></button>' for k, n, t, _, _, c in TIMES) + '</div>' +
  "".join(f'<div class="tpanel" role="tabpanel" id="p-{k}" aria-labelledby="t-{k}" hidden><h3>{lab}</h3><ul>' + "".join(f'<li><span>{a}</span><span class="dl"></span><span>{b}</span>' + (f'<small>{c2}</small>' if c2 else "") + '</li>' for a, b, c2 in items) + '</ul></div>' for k, n, t, lab, items, c in TIMES) +
  '<p class="note">時間帯と内容は表示例です。お店の実際の時間に合わせて書き直します。</p>')

work_svg = ('<svg viewBox="0 0 340 200" role="img" aria-label="店内の焙煎機とコーヒー豆のイメージイラスト"><rect width="340" height="200" fill="#F7F3EA"/><g filter="url(#rough)"><use href="#roaster" x="20" y="20" width="220" height="176"/><use href="#plant" x="250" y="70" width="80" height="120"/></g>'
            '<g class="steam" fill="none" stroke="#9a8f7c" stroke-width="3" stroke-opacity=".6"><path d="M110 24q-8-12 0-24"/></g></svg>')

plan_svg = ('<svg viewBox="0 0 340 220" role="img" aria-label="店内の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#2F4A3A" stroke-width="2"><rect x="8" y="8" width="324" height="190" rx="12"/>'
            '<path d="M20 20h300" stroke="#9fc6cc" stroke-width="8"/><rect x="230" y="120" width="90" height="66" fill="#efe6d4"/><path d="M40 198v-14h50v14" stroke="#D8A23A"/></g>'
            '<path d="M40 44h170" stroke="#2F4A3A" stroke-width="16" stroke-linecap="round" stroke-dasharray="0 34"/><path d="M40 44h170" stroke="#fff" stroke-width="12" stroke-linecap="round" stroke-dasharray="0 34"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="16" fill="#efe6d4" stroke="#2F4A3A" stroke-width="2"/>' for x, y in [(60,110),(130,110),(200,110),(60,160),(130,160)]) +
            '<g font-family="Zen Maru Gothic,sans-serif" font-size="12" fill="#2F4A3A"><text x="125" y="72" text-anchor="middle">窓ぎわカウンター 6席</text><text x="275" y="158" text-anchor="middle">焼き菓子の棚</text><text x="65" y="176" text-anchor="middle" fill="#B07A1E">入口</text><text x="275" y="40" text-anchor="middle">大きな窓</text></g></svg>')

C = dict(main="#2F4A3A", main2="#3C5C49", paper="#EEF0E0", wood="#DDE3C6", acc="#B5761C", ink="#22302A", gold="#D8A23A", line="#d6cfb4", on="#F7F3EA", sub="#5f6b62")
# 写真（2026-11-22 方針：トップは写真、ほかもフリー写真。Gemini画像ができたら img/hero-*.webp を差し替える）
IMAGES = [{'use': 'トップ', 'url': 'img/hero-wide.webp, img/hero-tall.webp', 'source': 'Unsplash', 'page': 'https://unsplash.com/photos/person-pouring-black-coffee-in-white-ceramic-mug-placed-on-brown-wooden-table-during-daytime-N3btvQ51dL0', 'license': 'Unsplash License（商用利用可・クレジット不要）'},
          {'use': 'こだわり（ハンドドリップ）', 'url': 'img/work.webp', 'source': 'Unsplash', 'page': 'https://unsplash.com/photos/coffee-on-white-ceramic-mug-rwwMB7kTNes', 'license': 'Unsplash License（商用利用可・クレジット不要）'}]
def U(i, w=900, h=600):
    return f"https://images.unsplash.com/{i}?auto=format&fit=crop&w={w}&h={h}&q=70"
_L = "Unsplash License（商用利用可・クレジット不要）"
IMAGES += [{"use": u, "url": f"https://images.unsplash.com/{i}", "source": "Unsplash", "page": f"https://unsplash.com/s/photos/{q}（検索結果から選定）", "license": _L}
           for u, i, q in [("品書き（コーヒー）", "photo-1484157239365-80e635261db7", "cafe-coffee-cup"), ("品書き（タルト）", "photo-1771556621626-353ce8ecb5e9", "fruit-tart"),
                           ("品書き（トースト）", "photo-1608100743854-decfbbea206e", "thick-toast-butter"), ("焼き菓子のお持ち帰り", "photo-1670819916757-e8d5935a6c65", "fruit-tart")]]
work_ph = photo("img/work.webp", "ドリッパーの中でふくらむコーヒーの粉のイメージ写真")

G = dict(
 place=place, hero_alt="窓から光が入る木のテーブルで、マグにコーヒーを注ぐイメージ写真", title_genre="カフェ・焼き菓子", description="埼玉県川口市弥平の「hood」。カフェ・喫茶。住所とアクセスをまとめました。",
 fonts_href="https://fonts.googleapis.com/css2?family=Klee+One:wght@600&family=Kaisei+Decol:wght@700&family=Zen+Maru+Gothic:wght@400;500;700&display=swap",
 font_head='"Klee One",serif', font_body='"Zen Maru Gothic",sans-serif', font_name='"Kaisei Decol",serif', name_weight=700, colors=C, radius="14px",
 tex=dict(paper=noise(.5,.45,.35,.06,".8",4), wood=noise(.5,.4,.25,.08,".7",6), main=dots("#fff", .06, 22, 1.6), alt=dots("#2F4A3A", .06, 20, 1.4)),
 defs=defs, area_line="川口市・弥平　カフェ・喫茶", name_small="カフェ", name_big="hood",
 catch="ほっとひと息つける、<br>川口・弥平のカフェです。", hero=hero, btn2=("#menu", "メニューの例を見る"), fixed2=("#menu", "メニュー"),
 nav=[("#menu", "メニュー", "menu"), ("#faq", "ご質問", "talk"), ("#access", "営業時間", "pin")],
 share_title="hood（川口市のカフェ）", schema="CafeOrCoffeeShop",
 sections=[
  scene("どんなふうに<br>過ごしますか。", "ひと休みから、お持ち帰りまで。", [("ひと休み", "コーヒーを<br>一杯", "#menu", ICONS["seat"]), ("友だちと", "おしゃべり<br>しながら", "#menu", ICONS["talk"]), ("おうちで", "注文して<br>受け取る", "#access", ICONS["bag"]), ("行く前に", "場所を<br>確かめる", "#access", ICONS["pin"])], style="tile"),
  menu_cards("メニューの例", "カフェでよく選ばれる品のイメージをご紹介します。", [
    ("コーヒー・ドリンク", "", None, "コーヒーや紅茶など、ひと息つくための一杯", photo(U("photo-1484157239365-80e635261db7"), "白いカップとソーサーに入ったコーヒーのイメージ写真", 900, 600)),
    ("スイーツ・軽食", "", None, "ドリンクと合わせて楽しめる、甘いものと軽いもの", photo(U("photo-1771556621626-353ce8ecb5e9"), "赤いグレーズとミントを添えたタルトのイメージ写真", 900, 600))],
    [("コーヒー", ""), ("紅茶・ソフトドリンク", ""), ("スイーツ", ""), ("軽食", "")], note="料理のイメージです。実際のメニュー・価格は、お店でご確認ください。"),
  review(place, ["評価 5.0（Googleマップ）"]),
  reserve("席のご予約", "日にち・人数・時間を選ぶだけのイメージです。実際のご予約方法は、お店のご方針に合わせます。", line_text="営業時間の変更などをお知らせ。"),
  faq([("営業時間を教えてください", "営業時間・定休日は、お店に確認して記入します。"), ("電話で問い合わせできますか？", None), ("ひとりでも入れますか？", None), ("テイクアウトはできますか？", "Googleマップには、Uber Eatsで注文できる案内があります。"),
       ("駐車場はありますか？", None), ("カードや電子マネーは使えますか？", None)]),
  access(place, "最寄り駅・駐車場の案内は、お店に確認して記入します", "%E5%9F%BC%E7%8E%89%E7%9C%8C%E5%B7%9D%E5%8F%A3%E5%B8%82%E5%BC%A5%E5%B9%B3%EF%BC%92%E4%B8%81%E7%9B%AE%EF%BC%91%EF%BC%92%E2%88%92%EF%BC%92", title="営業時間・アクセス"),
 ],
 css="""
#status{display:none!important}
.fv h1 .nm{font-size:clamp(64px,18vw,128px);letter-spacing:.04em;color:#F7F3EA}
.fv h1 small{font-family:"Klee One",serif;letter-spacing:.2em}
h2{font-weight:600;letter-spacing:.06em}
.fv{border-radius:0 0 40px 40px}
.tile a{border-radius:18px;border:none;box-shadow:0 8px 20px -12px rgba(47,74,58,.5)}
.tile svg{color:#B5761C}
.menu{background:var(--wood)}
.mcard{border:none;box-shadow:0 10px 24px -16px rgba(47,74,58,.6)}
.mill{background:#F7F3EA;border-radius:12px;padding:6px}
.toki{background:var(--paper)}
.tabs{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:22px}
.tabs button{min-height:64px;border:2px solid #2F4A3A;border-radius:14px;background:#fff;font:inherit;cursor:pointer;color:#22302A}
.tabs button b{display:block;font-family:"Klee One",serif;font-size:20px}
.tabs button small{font-size:12px}
.tabs button[aria-selected="true"]{background:#2F4A3A;color:#F7F3EA}
.tpanel{margin-top:14px;border-radius:18px;padding:18px;background:#fff;border:2px solid #2F4A3A;transition:background .4s}
.tpanel h3{font-size:22px}
.tpanel ul{list-style:none;margin-top:8px}
.tpanel li{display:flex;flex-wrap:wrap;gap:8px;align-items:baseline;padding:10px 0;border-bottom:1px dashed #d9cfba}
.tpanel li .dl{flex:1;border-bottom:1px dotted #9aa59c}
.tpanel li small{flex-basis:100%;color:#5f6b62;font-size:13px}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.job{border-top-color:#D8A23A;border-radius:12px}
.aisatsu{background:#2F4A3A!important}
.rep{background:#3C5C49!important}
""",
 js="",
)

SORA = dict(eyebrow="HOOD — CAFE", tate="ひと息つく場所。", marquee=["川口市・弥平のカフェ", "評価5.0（Googleマップ）", "Uber Eatsで注文できます"], wm={"scene": "Relax", "menu": "Menu", "access": "Welcome"}, dark="#22382C", card="#FEFCF4")


# --- 参考デモ（Cafe Sora）と同じ並びにする ---
from sora_struct import strengths as _st, restructure as _rs
G["sections"] = _rs(G["sections"])

SORA["css"] = 'body{background:#EEF0E0}.scene,.str,.demae{background:#F4F5E8}.seats{background:#E6EAD2}.s-band{background-image:repeating-linear-gradient(90deg,rgba(47,74,58,.14) 0 14px,transparent 14px 28px),repeating-linear-gradient(0deg,rgba(47,74,58,.14) 0 14px,transparent 14px 28px)}'
SORA["dark_sections"] = []
SORA["dark_sections"] = []

SORA["dark_sections"] = []
SORA["css"] += ".work,.rv{background:#E1E8CC}"

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'linen', 'pat': 'dots', 'alt': 'leaves', 'dark': 'velvet', 'glow': '#fff6df', 'op': '.12'}
