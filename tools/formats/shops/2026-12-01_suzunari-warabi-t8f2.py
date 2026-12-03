"""実店舗デモ：demo-lp/2026-12-01/suzunari-warabi-t8f2（お手本 genres/izakaya.py から作成）
文章はすべてお店に合わせて書き換えること。お手本の架空店舗の内容を残さない。
トップ画像：Geminiで作った画像を OUT/img/hero-wide.webp（16:9）・hero-tall.webp（縦長）に置くと自動で使う。
ほかの写真：photo("https://images.unsplash.com/…", "説明") を svg の代わりに渡す（出典は place.json の images）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

def U(i, w=900, h=600):
    return f"https://images.unsplash.com/{i}?auto=format&fit=crop&w={w}&h={h}&q=70"
import illust_kit as K

SLUG, LABEL, GROUP, ORDER = "food-izakaya", "居酒屋・大衆酒場", "飲食店", 40
RESEARCH = ["元祖くし丸", "日本酒と肴 ふるさと", "いざ、居酒屋。", "焼鳥どん", "暖だん", "個室居酒屋 番屋", "大衆酒場 匠（ぐるなび）", "大衆酒場 天神大ホール（ぐるなび）",
            "大衆酒場はとば（ホットペッパー）", "大衆酒場アニトラ（ぐるなび）", "大衆酒場むに（ぐるなび）", "海浜幕張の大衆酒場（ホットペッパー）", "松本・浅草などの日本酒の居酒屋（Retty）"]

import json, pathlib
OUT = "demo-lp/2026-12-01/suzunari-warabi-t8f2"
TEMPLATE = "izakaya"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

kd = "".join(K.defs)
def grab(sym):
    i = kd.index(f'<symbol id="{sym}"'); return kd[i:kd.index("</symbol>", i) + 9]
def grad(tag):
    i = kd.index(f'id="{tag}"'); st = kd.rfind("<", 0, i); en = kd.index("Gradient>", i) + 9; return kd[st:en]

defs = ("".join(grad(t) for t in ["gS", "gBowl", "gBroth", "gLan", "gBeer", "gPlate", "gK"]) +
 '<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="2"/></filter>'
 + grab("motsuni") + grab("beer") + grab("chochin").replace("やきとん", "大衆酒場")
 + '<radialGradient id="gKara" cx=".4" cy=".35" r=".75"><stop offset="0" stop-color="#E9A24C"/><stop offset=".7" stop-color="#B8652A"/><stop offset="1" stop-color="#7A3A14"/></radialGradient>'
 + '<symbol id="karaage" viewBox="0 0 200 140"><ellipse cx="100" cy="112" rx="90" ry="22" fill="url(#gPlate)" stroke="#2a2a2a" stroke-opacity=".2"/>' + "".join(f'<path d="{blob(x,y,24,18,11,.2,s)}" fill="url(#gKara)"/>' for x, y, s in [(70,92,1),(110,96,2),(90,74,3),(132,80,4)]) + '<path d="M150 98l26-10-6 18z" fill="#F4E04D"/><path d="M40 104q14-10 28-2" stroke="#7FB24A" stroke-width="6" fill="none" stroke-linecap="round"/></symbol>'
 + '<symbol id="sashimi" viewBox="0 0 200 140"><path d="M14 100q86 40 172 0l-8 16q-78 30-156 0z" fill="#2a2a2a"/><ellipse cx="100" cy="98" rx="86" ry="28" fill="#3a3a3a"/>' + "".join(f'<path d="M{x} {y}l26-14 8 22-26 10z" fill="{c}" stroke="#fff" stroke-opacity=".3"/>' for x, y, c in [(40,92,"#D9443A"),(62,88,"#D9443A"),(96,84,"#F4C6B8"),(118,82,"#F4C6B8"),(140,90,"#E9A57A")]) + '<path d="M70 106q30 6 60 0" stroke="#fff" stroke-width="6" stroke-linecap="round"/><circle cx="160" cy="104" r="7" fill="#8DBF4A"/></symbol>'
 + '<symbol id="edamame" viewBox="0 0 200 140"><ellipse cx="100" cy="110" rx="70" ry="20" fill="#E9E1D0" stroke="#2a2a2a" stroke-opacity=".2"/>' + "".join(f'<path d="M{x} {y}q14-12 30-4q-4 14-30 4z" fill="#7FB24A" stroke="#4E7E2A" transform="rotate({a} {x} {y})"/>' for x, y, a in [(60,96,-20),(80,88,10),(100,98,-5),(118,86,15),(90,104,25),(124,100,-15),(70,106,5)]) + '</symbol>'
 + '<symbol id="noren2" viewBox="0 0 300 90"><rect x="0" y="0" width="300" height="10" fill="#5a3a20"/>' + "".join(f'<path d="M{6+i*74} 10h70v70q-35 8-70 0z" fill="#23332B"/>' for i in range(4)) + '<text x="150" y="62" text-anchor="middle" font-family="Yusei Magic,sans-serif" font-size="34" fill="#F3EEE4" letter-spacing="40">酒肴処</text></symbol>'
)

hero = ('<svg class="hero-ill" viewBox="0 0 360 280" role="img" aria-label="赤提灯とのれんのかかった酒場の店先と、カウンターの煮込みとビールのイメージイラスト"><rect x="0" y="0" width="360" height="280" fill="#16201B"/>'
        '<radialGradient id="glow" cx=".5" cy=".4" r=".6"><stop offset="0" stop-color="#E0A526" stop-opacity=".45"/><stop offset="1" stop-color="#E0A526" stop-opacity="0"/></radialGradient><rect width="360" height="280" fill="url(#glow)"/>'
        '<g filter="url(#rough)"><use href="#noren2" x="30" y="10" width="300" height="90"/><use href="#chochin" x="0" y="0" width="60" height="114" class="sway"/><use href="#chochin" x="300" y="0" width="60" height="114" class="sway"/>'
        '<rect x="0" y="204" width="360" height="76" fill="#8B5A2B"/><path d="M0 204h360" stroke="#C9A06A" stroke-width="4"/>'
        '<use href="#motsuni" x="40" y="132" width="150" height="105"/><use href="#beer" x="214" y="112" width="80" height="116"/><use href="#edamame" x="250" y="190" width="110" height="77"/></g>'
        '<g class="steam" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="3"><path d="M96 136q-8-12 0-24t0-24"/><path d="M130 132q-8-12 0-24t0-24"/></g></svg>')

def dish(label, sym):
    return f'<svg viewBox="0 0 200 140" role="img" aria-label="{label}のイメージイラスト"><g filter="url(#rough)"><use href="#{sym}"/></g></svg>'
ask = "お店に確認して記入します"
menu = menu_cards("品書き（表示例）", "メニュー名・価格は、お店に確認して記入します。下の内容は、並び方のイメージを見ていただくための表示例です。", [
    ("一品料理（表示例）", "価格はお店に確認して記入します", "表示例", "料理名と説明は、お店に確認して記入します", dish("一品料理", "motsuni")),
    ("揚げ物（表示例）", "価格はお店に確認して記入します", "表示例", "料理名と説明は、お店に確認して記入します", dish("揚げ物", "karaage")),
    ("お刺身（表示例）", "価格はお店に確認して記入します", "表示例", "料理名と説明は、お店に確認して記入します", dish("お刺身", "sashimi")),
    ("お飲み物（表示例）", "価格はお店に確認して記入します", "表示例", "ドリンクの種類は、お店に確認して記入します", dish("ビール", "beer"))],
    None, note="これは表示例です。実際のメニュー・価格は、お店に確認して書き換えます。")

C = dict(main="#1F2F45", main2="#2A3F5C", paper="#E7E0CE", wood="#D6CBB0", acc="#D2462B", ink="#1A1A18", gold="#E0A526", line="#d0c3a3", on="#F3EEE4", sub="#575a63")
# 写真（2026-11-22 方針：トップは写真、ほかもフリー写真。Gemini画像ができたら img/hero-*.webp を差し替える）
def U(i, w=900, h=600):
    return f"https://images.unsplash.com/{i}?auto=format&fit=crop&w={w}&h={h}&q=70"
_L = "Unsplash License（商用利用可・クレジット不要）"

IMAGES = [{'use': 'トップ', 'url': 'img/hero-wide.webp, img/hero-tall.webp', 'source': 'Unsplash', 'page': 'https://unsplash.com/photos/skewers-and-drinks-on-a-wooden-table-L57f63Hlldw', 'license': 'Unsplash License（商用利用可・クレジット不要）'},
          {'use': '幹事さんへ（宴会料理）', 'url': 'img/kanji.webp', 'source': 'Unsplash', 'page': 'https://unsplash.com/photos/a-white-plate-topped-with-meat-and-vegetables-EoB2StfEMvw', 'license': 'Unsplash License（商用利用可・クレジット不要）'}]
IMAGES += [{"use": "名物（もつ煮込みのイメージ）", "url": "https://images.unsplash.com/photo-1496113811466-78d040e80004", "source": "Unsplash", "page": "https://unsplash.com/s/photos/izakaya-food（検索結果から選定）", "license": _L}, {"use": "名物（唐揚げ）", "url": "https://images.unsplash.com/photo-1788931285595-d54b16c88cf4", "source": "Unsplash", "page": "https://unsplash.com/s/photos/karaage（検索結果から選定）", "license": _L}, {"use": "名物（刺身）", "url": "https://images.unsplash.com/photo-1758384075930-6e3835d22b1d", "source": "Unsplash", "page": "https://unsplash.com/s/photos/sashimi-platter（検索結果から選定）", "license": _L}]
kanji_ph = photo("img/kanji.webp", "白い器に盛った宴会料理（焼き魚と玉子焼き）のイメージ写真")

G = dict(
 place=place, title_genre="居酒屋", description="蕨市錦町の居酒屋「鈴なり」のデモページ（サンプル）。日曜は11:30〜22:00の営業です。",
 fonts_href="https://fonts.googleapis.com/css2?family=Yusei+Magic&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap",
 font_head='"Yusei Magic",sans-serif', font_body='"Zen Kaku Gothic New",sans-serif', name_weight=400, colors=C,
 tex=dict(paper=fibers(.55,.45,.33), wood=grain_wood(.5,.34,.16,.5), main=noise(1,1,1,.06,".6",11), alt=stripes("#D2462B", .05, 12)),
 defs=defs, ticker=["日曜は11:30〜22:00の営業です", "営業時間は、お店に確認してから載せます"],
 area_line="蕨市・錦町　居酒屋", name_small="居酒屋", name_big="鈴なり",
 catch="蕨・錦町の、<br>居酒屋です。<br>赤提灯の気分で、どうぞ。", hero=hero, btn2=("#menu", "品書きを見る"),
 nav=[("#menu", "品書き", "menu"), ("#reserve", "ご予約", "cal"), ("#faq", "ご質問", "talk"), ("#access", "営業時間", "pin")],
 share_title="居酒屋 鈴なり（蕨市錦町）", schema="Restaurant",
 sections=[
  scene("今夜は、<br>どうしますか。", "お店に行く前に、見ておきたいことを。", [("お店で", "品書きを<br>見る", "#menu"), ("行く前に", "営業時間を<br>見る", "#access"), ("ご予約", "席を<br>予約する", "#reserve"), ("電話で", "お店に<br>問い合わせ", "#access")]),
  menu,
  reserve("席のご予約", "日にち・人数・時間を選ぶだけのイメージです。実際のご予約方法は、お店のご方針に合わせます。", line_text="臨時休業や営業時間の変更をお知らせ。"),
  faq([("営業時間を教えてください", "日曜は11:30〜22:00です。火曜は11:30開店の表示があります。ほかの曜日・閉店時刻は、お店に確認して記入します。"), ("定休日はいつですか？", None), ("一人でも入れますか？", None), ("宴会はできますか？", None),
       ("飲み放題はありますか？", None), ("たばこは吸えますか？", None), ("駐車場はありますか？", None), ("カードや電子マネーは使えますか？", None)]),
  access(place, "最寄り駅からのご案内は、お店に確認して記入します", "%E5%9F%BC%E7%8E%89%E7%9C%8C%E8%95%A8%E5%B8%82%E9%8C%A6%E7%94%BA1%E4%B8%81%E7%9B%AE15-24"),
 ],
 css="""
.fv h1 .nm{font-size:clamp(70px,20vw,140px);color:#F3EEE4;text-shadow:0 0 18px rgba(224,165,38,.5)}
h2{font-weight:400}
.sway{transform-box:fill-box;transform-origin:top center;animation:swing 4s ease-in-out infinite}
@keyframes swing{50%{transform:rotate(3deg)}}
.menu.dark{background:#2a1d14!important}
""",
 js="",
)

SORA = dict(eyebrow="IZAKAYA SUZUNARI", tate="赤提灯の、その先へ。", wm={"scene": "Izakaya", "menu": "Menu", "access": "Welcome"}, dark="#17243A", card="#FAF4E4")
from sora_struct import restructure as _rs
G["sections"] = _rs(G["sections"])
SORA["css"] = 'body{background:#E7E0CE}.scene{background:#EDE6D4}.rv{background:#D9CDB0}'
SORA["dark_sections"] = []
G["mq"] = ["蕨市錦町の居酒屋", "日曜は11:30〜22:00の営業", "電話 048-445-0300", "お酒と一品料理（表示例）", "席のご予約は、お店に確認して記入します"]
G["mq_style"] = {"bg": "#1B2A4A", "fg": "#F4C46A", "sep": "●", "sepc": "#D4442C", "font": "bold"}
G["gallery"] = {"title": "お料理とお酒のイメージ", "items": [{"src": "img/g1.webp", "cap": "唐揚げの小鉢（イメージ）", "w": 800, "h": 600}, {"src": "img/g2.webp", "cap": "お刺身（イメージ）", "w": 800, "h": 600}, {"src": "img/g3.webp", "cap": "お肉料理とお酒（イメージ）", "w": 800, "h": 600}, {"src": "img/g4.webp", "cap": "盛り合わせの一皿（イメージ）", "w": 800, "h": 600}]}

# 現行ルールへの後処理（2026-12-03）：注記を全文「※写真はイメージです。ご契約後、お店の写真に差し替えます。」に統一、「5万円/3万円プランの機能イメージ」タグは出さない
import re as _re
import engine as _e
_orig_page = _e.page
def _page(G):
    h = _orig_page(G)
    h = h.replace("※イラストは", "※写真は")
    h = h.replace("横にスワイプして見られます。※写真はイメージです。</p>", "横にスワイプして見られます。<br>※写真はイメージです。ご契約後、お店の写真に差し替えます。</p>")
    h = _re.sub(r'<span class="tag">[0-9]+万円プランの<wbr>機能イメージ</span>', '', h)
    return h
_e.page = _page
