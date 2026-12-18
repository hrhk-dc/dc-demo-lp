"""実店舗デモ：demo-lp/2026-12-18/alpha-shintokorozawa-h7k2（お手本 genres/beauty.py の全コピーから作成）
お手本の構造・全セクション・機能は削らない。書き換えるのは末尾の「店舗固有の差し替え」ブロックだけ。
トップ画像・メニュー写真など：お手本の img/ と同じ枚数・配置が自動でコピーされる（ジャンルに合う画像）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "beauty-hair", "美容室（ヘア）", "美容院", 10
RESEARCH = ["VeLO & vetica", "SHIMA", "DaB", "SHACHU", "NERO HAIR", "MILLOR", "IRO", "mirror mirror", "OOO YY", "EIZO", "ARTIS SALON BRIDGE", "LIPPS", "GIFT", "STRAMA", "JUNES",
            "美容室HPに必要な7項目（比較ビズ）", "美容室サロンの制作実績222件（Web幹事）"]

import json, pathlib
OUT = "demo-lp/2026-12-18/alpha-shintokorozawa-h7k2"
TEMPLATE = "beauty"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

HAIR = {
 "short": "M56 70c0-40 20-56 44-56s44 16 44 56c0 26-4 44-10 56-8-6-20-8-34-8s-26 2-34 8c-6-12-10-30-10-56z",
 "bob": "M50 70c0-40 22-56 50-56s50 16 50 56c0 30 4 52 10 70-18 4-38 6-60 6s-42-2-60-6c6-18 10-40 10-70z",
 "medium": "M48 70c0-40 24-56 52-56s52 16 52 56c0 40 8 70 16 92-22 6-44 8-68 8s-46-2-68-8c8-22 16-52 16-92z",
 "long": "M46 70c0-40 26-56 54-56s54 16 54 56c0 50 10 90 18 124-24 6-48 8-72 8s-48-2-72-8c8-34 18-74 18-124z",
}
def head(id_, d, col="#2B2420"):
    return (f'<symbol id="{id_}" viewBox="0 0 200 200"><path d="M70 150c-20 8-40 22-46 50h152c-6-28-26-42-46-50z" fill="#E9E4DC" stroke="#1F2A2E" stroke-width="2"/>'
            f'<rect x="88" y="104" width="24" height="52" fill="#E8C9AE"/><path d="{d}" fill="{col}" stroke="#1F2A2E" stroke-width="2"/>'
            f'<path d="M100 20v40M82 26q8 36 0 74M118 26q-8 36 0 74" stroke="#fff" stroke-opacity=".22" stroke-width="3" fill="none"/></symbol>')
defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="5"/><feDisplacementMap in="SourceGraphic" scale="1.4"/></filter>'
 '<linearGradient id="gMirror" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#E4EEEC"/><stop offset="1" stop-color="#B9CDC9"/></linearGradient>'
 + "".join(head(f"h-{k}", d) for k, d in HAIR.items()) + head("h-bob-c", HAIR["bob"], "#8A5A3A")
 + '<symbol id="scissors" viewBox="0 0 120 60"><circle cx="16" cy="16" r="11" fill="none" stroke="#1F2A2E" stroke-width="4"/><circle cx="16" cy="44" r="11" fill="none" stroke="#1F2A2E" stroke-width="4"/>'
   '<path d="M26 22l90 12-90-4zM26 38l90-12-90 4z" fill="#C9D1D6" stroke="#1F2A2E" stroke-width="2"/><circle cx="40" cy="30" r="3" fill="#1F2A2E"/></symbol>'
 + '<symbol id="comb" viewBox="0 0 140 40"><rect x="0" y="0" width="140" height="12" rx="4" fill="#1F2A2E"/>' + "".join(f'<rect x="{6+i*7}" y="10" width="3" height="{24 if i < 12 else 16}" fill="#1F2A2E"/>' for i in range(19)) + '</symbol>'
 + '<symbol id="bottle" viewBox="0 0 50 110"><rect x="16" y="0" width="18" height="16" fill="#1F2A2E"/><rect x="6" y="16" width="38" height="92" rx="8" fill="#3F7D74"/><rect x="12" y="44" width="26" height="30" fill="#F4F2EE"/></symbol>'
 + '<symbol id="chair" viewBox="0 0 200 120"><rect x="40" y="0" width="120" height="70" rx="20" fill="#1F2A2E"/><rect x="30" y="60" width="140" height="22" rx="10" fill="#2E3E44"/><rect x="92" y="82" width="16" height="26" fill="#9aa5aa"/><ellipse cx="100" cy="112" rx="50" ry="7" fill="#9aa5aa"/></symbol>'
)

hero = ('<svg class="hero-ill" viewBox="0 0 360 290" role="img" aria-label="アーチ型の鏡の前でセット椅子に座る人の後ろ姿と、ハサミやコームのイメージイラスト"><g filter="url(#rough)">'
        '<path d="M70 280V110a110 110 0 0 1 220 0v170z" fill="url(#gMirror)" stroke="#1F2A2E" stroke-width="3"/><path d="M100 120l40-60M120 140l60-90" stroke="#fff" stroke-width="10" opacity=".5"/>'
        '<use href="#chair" x="80" y="180" width="200" height="120"/><use href="#h-medium" x="90" y="62" width="180" height="180"/>'
        '<use href="#scissors" x="250" y="40" width="96" height="48" transform="rotate(20 298 64)"/><use href="#comb" x="10" y="60" width="90" height="26" transform="rotate(-25 55 73)"/><use href="#bottle" x="300" y="180" width="44" height="98"/></g></svg>')

STY = [("short", "ショート", "カット", "お時間は当日ご相談", "えり足をすっきり。乾かすだけでまとまる長さ。"),
       ("bob", "ボブ", "カット＋カラー", "お時間は当日ご相談", "あごのラインでそろえて。毛先に動きをつけても。"),
       ("medium", "ミディアム", "カット＋パーマ", "お時間は当日ご相談", "肩につく長さ。ゆるいパーマで結んでもかわいく。"),
       ("long", "ロング", "カット＋トリートメント", "お時間は当日ご相談", "長さはそのまま、傷んだ毛先を整えて。")]
mihon = sec("mihon", "style", h2("なりたい長さから、<br>えらぶ。", "長さを選ぶと、後ろ姿の見本と、おすすめのメニューの例が出ます。") +
  '<div class="mh"><div class="mtabs" role="tablist">' + "".join(f'<button type="button" role="tab" aria-selected="{"true" if i==1 else "false"}" data-k="{k}" data-m="{m}" data-t="{t}" data-d="{d}">{n}</button>' for i, (k, n, m, t, d) in enumerate(STY)) + '</div>'
  '<div class="mview"><svg viewBox="0 0 200 200" role="img" aria-label="選んだ長さの後ろ姿のイメージイラスト"><g filter="url(#rough)"><circle cx="100" cy="100" r="96" fill="#E4EEEC"/><use id="mh-use" href="#h-bob"/></g></svg>' + CAP +
  '<div class="mout" aria-live="polite"><b id="mh-n">ボブ</b><p id="mh-d"></p><p class="mm"><span id="mh-m"></span><span id="mh-t"></span></p></div></div></div>'
  '<p class="note">見本はイメージです。実際のスタイル写真は、ご契約後にお店の作品に差し替えます。</p>')

def staffcard(ini, role, name, kana):
    return f'<div class="stf"><span class="ini" aria-hidden="true">{ini}</span><div><small>{role}</small><b>{name}</b><p>{kana}</p></div></div>'
staff = sec("staffs", "staff", h2("スタッフ", "ヘアスタイリスト4名と、アイデザイナー1名がご担当します。ご予約は予約制です。") + '<div class="stfs">' +
  staffcard("沢", "スタイリスト", "沢渡 慎司", "サワド シンジ") + staffcard("越", "スタイリスト", "越前 美佳", "エチゼン ミカ") + staffcard("名", "スタイリスト", "名取 泰樹", "ナトリ タイキ") + staffcard("田", "スタイリスト", "田代 一史", "タシロ ヒトシ") + staffcard("渡", "アイデザイナー（まつ毛）", "渡邊 美幸", "ワタナベ ミユキ") +
  '</div><p class="kari">スタッフの写真は、ご契約後にお店のものへ差し替えます。</p>')

work_svg = ('<svg viewBox="0 0 340 200" role="img" aria-label="カウンセリングに使う道具とハサミ・コームのイメージイラスト"><rect width="340" height="200" rx="16" fill="#E4EEEC"/><g filter="url(#rough)">'
            '<rect x="30" y="40" width="150" height="120" rx="8" fill="#fff" stroke="#1F2A2E" stroke-width="2"/><path d="M50 70h110M50 92h110M50 114h80" stroke="#9aa5aa" stroke-width="4"/>'
            '<use href="#scissors" x="190" y="40" width="130" height="64"/><use href="#comb" x="200" y="120" width="120" height="34"/><use href="#bottle" x="140" y="110" width="36" height="80"/></g></svg>')

plan_svg = ('<svg viewBox="0 0 340 220" role="img" aria-label="店内の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#1F2A2E" stroke-width="2"><rect x="8" y="8" width="324" height="190" rx="4"/>'
            '<path d="M30 30h170" stroke-width="6" stroke="#B9CDC9"/><rect x="220" y="24" width="96" height="70" fill="#E4EEEC"/><rect x="220" y="110" width="96" height="70" fill="#f1ede6"/><path d="M40 198v-14h50v14" stroke="#3F7D74"/></g>'
            + "".join(f'<rect x="{x}" y="44" width="30" height="30" rx="8" fill="#1F2A2E"/>' for x in (36, 82, 128, 174)) +
            '<circle cx="250" cy="60" r="12" fill="#fff" stroke="#1F2A2E"/><circle cx="286" cy="60" r="12" fill="#fff" stroke="#1F2A2E"/>'
            '<g font-family="Zen Kaku Gothic New,sans-serif" font-size="12" fill="#1F2A2E"><text x="115" y="96" text-anchor="middle">セット面 4席</text><text x="268" y="86" text-anchor="middle">シャンプー台</text><text x="268" y="150" text-anchor="middle">個室（1席）</text><text x="70" y="140">キッズスペース</text><text x="65" y="176" fill="#3F7D74" text-anchor="middle">入口</text></g></svg>')

C = dict(main="#1F2A2E", main2="#2B3A3F", paper="#FAF9F7", wood="#EEF2F0", acc="#3F7D74", ink="#1F2A2E", gold="#B9CDC9", line="#dfe3e1", on="#FAF9F7", sub="#5e6a6d")
G = dict(
 place=place, title_genre="美容室", description="所沢・新所沢の美容室「alpha（アルファ）」。お客様にゆっくり過ごしていただきたいという思いから、予約制です。ヘアスタイリスト4名とアイデザイナーが在籍（営業用サンプル）。",
 fonts_href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Zen+Old+Mincho:wght@600;700&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap",
 font_head='"Zen Old Mincho",serif', font_body='"Zen Kaku Gothic New",sans-serif', font_name='"Cormorant Garamond",serif', name_weight=600, colors=C, radius="999px", rv_menu=True,
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs=defs, area_line="所沢・新所沢の美容室　完全予約制", name_small="hair & eye", name_big="alpha",
 catch="ゆっくり過ごす時間を、<br>予約制でご用意しています。", hero=hero, btn2=("#reserve", "ご予約のイメージを見る"), fixed2=("#reserve", "予約"),
 nav=[("#menu", "メニュー", "menu"), ("#staff", "スタッフ", "seat"), ("#reserve", "ご予約", "cal"), ("#access", "アクセス", "pin")],
 share_title="alpha（アルファ）新所沢の美容室", schema="HairSalon",
 sections=[
  scene("今日は、どんな<br>ご用ですか。", "気になることから選んでください。", [("ヘア", "カット・カラー・<br>パーマなど", "#menu", ICONS["menu"]), ("まつ毛", "マツエク・<br>まつ毛パーマ", "#menu", ICONS["first"]), ("ご予約", "予約制で、<br>ゆっくりと", "#reserve", ICONS["cal"])], style="tile"),
  price_table("メニュー", "ヘアとまつ毛のメニューです。料金・所要時間は、ご予約時にお店へご確認ください。", [
    ("ヘア", [("カット", "", ""), ("前髪カット", "", ""), ("小学生・中高生カット", "", ""), ("カラー", "", ""), ("ダブルカラー・ハイライト", "", ""), ("パーマ・ポイントパーマ", "", ""), ("縮毛矯正・ストレート", "", ""), ("ボリュームダウンストレート", "", ""), ("トリートメント", "", ""), ("セットアップ", "", "")]),
    ("まつ毛（アイデザイナー）", [("マツエク", "", ""), ("まつ毛パーマ（ラッシュリフト）", "", ""), ("美眉コーディネート", "", ""), ("アイシャンプー＋美容液ケア", "", "")])], note="初回お得なクーポンもあります。内容・料金はお店のご案内に従います。", tag=None),
  mihon,
  staff,
  work("ゆっくり過ごす、<br>予約制のお店。", work_svg, [("予約制", "お客様にゆっくりとした時間を過ごしていただきたいという思いから、予約制にしています。"), ("ヘア", "ヘアスタイリスト4名が、カット・カラー・パーマ・縮毛矯正などを承ります。"), ("まつ毛", "アイデザイナーが、お客様のまつ毛の状態やご希望に合わせてデザインします。")]),
  flow("first", "ご予約からの流れ", "予約制のため、ご来店前にご予約をお願いします。", None, "",
       [("ご予約", "ネット予約かお電話（お客様専用）で。初回のお客様にはお得なクーポンもあります。"), ("ご来店", "ご予約の時間にお越しください。"), ("施術", "ご希望を伺いながら、ゆっくりと進めます。")]),
  greeting("お店の想い", ["お客様にゆっくりとした時間を", "過ごしていただきたい。", "その思いから、当店は予約制です。"], "スタッフ一同", "alpha", vertical=False, kari="仮の文章です。ご契約時に、お店のお言葉で書き直します。"),
  review(place, ["", "", ""]),
  reserve("ネット予約", "日にち・メニュー・時間を選ぶだけ。ヘアは9時〜、まつエクは9時〜のご案内です（受付の最終時刻はお店にご確認ください）。", mode="menu", menus=["カット", "カラー", "パーマ", "縮毛矯正", "マツエク"], line_text="ご予約のご案内やお知らせを、LINEでお届けするイメージです。"),
  faq([("予約は必要ですか？", "はい。お客様にゆっくり過ごしていただきたいという思いから、予約制です。"), ("営業時間を教えてください", "ヘアメニューは9時〜19時（カットの最終受付18時、カラー・パーマの受付17時）、まつエクメニューは9時〜17時（最終受付15時）です。"), ("初回のお得なクーポンはありますか？", "ヘアメニュー・マツエク・まつ毛パーマに、初回のお得なクーポンがあります。"),
       ("店休日はいつですか？", "お休みの日はお店のご案内でご確認ください。"), ("駐車場はありますか？", None), ("カードや電子マネーは使えますか？", None)]),
  access(place, "新所沢エリア（所沢市緑町）", "%E5%9F%BC%E7%8E%89%E7%9C%8C%E6%89%80%E6%B2%A2%E5%B8%82%E7%B7%91%E7%94%BA2-7-17%20%E6%96%B0%E4%BA%95%E3%83%93%E3%83%AB", title="営業時間・アクセス"),
 ],
 css="""
.fv{background:#FAF9F7;color:#1F2A2E}
.fv .catch,.fv .area{color:#1F2A2E}
.fv h1 .nm{font-size:clamp(96px,30vw,190px);font-style:italic;letter-spacing:0;line-height:.9}
.fv h1 small{font-family:"Cormorant Garamond",serif;letter-spacing:.3em;font-size:22px}
.fv .status{background:#fff;border-color:#dfe3e1}
.fv .btn.line{color:#1F2A2E;border-color:#1F2A2E}
.fv .cap{color:#5e6a6d}
.est{display:none}
.k-fee-t th{white-space:nowrap;width:6.5em;writing-mode:horizontal-tb}.k-fee-t td{text-align:left}
.pnav{background:#fff}
.btn,.chips button,#rv-go,.alinks a,.alinks button,.cnt button{border-radius:999px}
.rv-box,.line-box,.cal,.faq details,.flow li,.tile a,.sizes div{border-radius:18px}
h2{letter-spacing:.1em}
.menu{background:#EEF2F0}
.pgroup h3{border-left-color:#3F7D74}
.mihon{background:#FAF9F7}
.mh{display:grid;gap:18px;margin-top:24px}
.mtabs{display:grid;grid-template-columns:repeat(4,1fr);gap:6px}
.mtabs button{min-height:48px;border:1px solid #1F2A2E;border-radius:999px;background:#fff;font:inherit;font-weight:700;cursor:pointer}
.mtabs button[aria-selected="true"]{background:#1F2A2E;color:#fff}
.mview svg{width:100%;max-width:300px;display:block;margin:0 auto}
@media(min-width:600px) and (max-width:1100px) and (orientation:portrait){.mh{grid-template-columns:minmax(0,560px)!important;justify-content:center}.mview{margin:0 auto}}
.mout{background:#fff;border:1px solid #dfe3e1;border-radius:18px;padding:16px;margin-top:10px}
.mout b{font-family:"Zen Old Mincho",serif;font-size:22px}
.mm{display:flex;gap:10px;margin-top:6px}
.mm span{background:#EEF2F0;border-radius:999px;padding:2px 12px;font-size:14px;font-weight:700}
.note{font-size:13px;color:var(--sub);margin-top:12px}
.staffs{background:#fff}
.stfs{display:grid;gap:12px;margin-top:20px}
.stf{display:grid;grid-template-columns:72px 1fr;gap:14px;align-items:center;border-bottom:1px solid #dfe3e1;padding-bottom:12px}
.ini{width:72px;height:72px;border-radius:50%;background:#E4EEEC;display:grid;place-items:center;font-family:"Cormorant Garamond",serif;font-size:36px;font-style:italic}
.stf small{color:#3F7D74;font-weight:700}.stf b{display:block;font-family:"Zen Old Mincho",serif;font-size:20px}.stf p{font-size:14px}
.work{background:#EEF2F0}
.job{border-top-color:#3F7D74;border-radius:12px}.job b{color:#1F2A2E}
.aisatsu{background:#1F2A2E!important}
@media(min-width:760px){.mh{grid-template-columns:1fr 1fr;align-items:center}.mh .mtabs{grid-column:1/3}.stfs{grid-template-columns:repeat(3,1fr)}}
""",
 js="""(function(){const tabs=[...document.querySelectorAll(".mtabs button")],u=document.getElementById("mh-use");
function sel(b){tabs.forEach(t=>t.setAttribute("aria-selected",t===b));u.setAttribute("href","#h-"+b.dataset.k);
document.getElementById("mh-n").textContent=b.textContent;document.getElementById("mh-d").textContent=b.dataset.d;document.getElementById("mh-m").textContent="おすすめ："+b.dataset.m;document.getElementById("mh-t").textContent=b.dataset.t;}
tabs.forEach(t=>t.onclick=()=>sel(t));sel(tabs[1]);})();""",
)


from sora_conf import apply_sora
import sora_conf as _sc
_sc.CONF["alpha"] = {**_sc.CONF["beauty"], "eyebrow": "ALPHA — HAIR & EYE DESIGN", "tate": "ゆっくりと、過ごす時間を。",
    "str": [("予約制", "ゆっくり過ごせる、<br>予約制のお店。", "お客様にゆっくりとした時間を<br>過ごしていただきたいという思いから。", 2, "美容室の店内のイメージ写真"),
            ("ヘア", "スタイリスト4名が、<br>ご担当します。", "カット・カラー・パーマ・縮毛矯正など、<br>ご希望に合わせてご相談ください。", 3, "美容室のイメージ写真"),
            ("まつ毛", "アイデザイナーが、<br>デザインします。", "まつ毛の状態やご希望に合わせて、<br>ナチュラルから華やかまで。", 4, "まつ毛ケアのイメージ写真")]}
apply_sora(globals(), "alpha")

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 kanban={"title": "ヘアとまつ毛を、<br>ひとつのお店で。", "lead": "ヘアスタイリスト4名とアイデザイナーが在籍しています。", "tag": "メニュー",
         "items": [("カット・カラー・パーマ", "", "ヘアスタイリスト4名がご担当します。", PX(3993133, 900, 900), "美容室のイメージ写真"),
                   ("縮毛矯正・ストレート", "", "ご希望に合わせてご相談ください。", PX(8218487, 900, 900), "ヘアカラーの施術のイメージ写真"),
                   ("マツエク・まつ毛パーマ", "", "アイデザイナーが、まつ毛の状態やご希望に合わせてデザインします。", PX(13138476, 900, 900), "美容室の店内のイメージ写真")],
         "more": ("#menu", "メニューをすべて見る")},
 slider={"title": "イメージ", "lead": "施術のイメージです。横にスワイプできます。",
         "items": [(PX(8218487, 800, 1000), "ヘアカラーのイメージ写真", "カラー"), (PX(3993133, 800, 1000), "美容室のイメージ写真", "ヘア"),
                   (PX(30911662, 800, 1000), "カットのイメージ写真", "カット"), (PX(13138476, 800, 1000), "美容室の店内のイメージ写真", "店内"),
                   (PX(3654937, 800, 1000), "ヘアセットのイメージ写真", "セットアップ")]},
 staff_btn=True,
 fee={"title": "ご予約とお支払いについて", "lead": "予約制のお店です。",
      "rows": [("ご予約", "ネット予約またはお電話（お客様専用）"), ("初回の方", "お得なクーポンがあります"), ("料金", "メニューによって異なります。ご予約時にご確認ください")],
      "notes": ["ご予約の時間にお越しください。", "ご予約の変更・キャンセルは、お早めにお電話でお願いします。"]},
 anshin={"title": "ご来店の前に", "lead": "予約制です。ご予約のうえ、お越しください。",
         "tags": ["完全予約制", "初回クーポンあり", "ネット予約・お電話"],
         "rows": [("営業時間（ヘア）", "9:00〜19:00（カット最終受付18:00、カラー・パーマ17:00）"), ("営業時間（まつエク）", "9:00〜17:00（最終受付15:00）"), ("ご予約", "ネット予約またはお電話（お客様専用）")]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'soft', 'pat': 'terrazzo', 'alt': 'none', 'dark': 'velvet', 'glow': '#ffffff', 'op': '.10'}


# =====================================================================
# 店舗固有の差し替え（ここだけ書き換える。上のお手本の中身は削らない）
#   差し替えてよいもの：店名・地域・ジャンル語・マップ/座標・分かっている住所/電話/営業時間
#   差し替えないもの  ：品書き・価格・店主紹介・強み等のサンプル内容（build が「表示例」注記を付ける）
# =====================================================================
G.update(
    area_line="所沢・新所沢の美容室　完全予約制",
    name_small="hair & eye",
    name_big="alpha",
    title_genre="美容室",
    description="所沢・新所沢の美容室「alpha（アルファ）」のご案内（営業用サンプル）。予約制でゆっくり過ごせます。",
    share_title="alpha（アルファ）新所沢（美容室）",
)
# お手本の架空店舗の言葉 → この店の言葉
SUBS = []
