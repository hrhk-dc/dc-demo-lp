"""実店舗デモ：demo-lp/2026-11-19/chou-chou-un-autre-h9d5（お手本 genres/beauty.py から作成）
文章はすべてお店に合わせて書き換えること。お手本の架空店舗の内容を残さない。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "beauty-hair", "美容室（ヘア）", "美容院", 10
RESEARCH = ["VeLO & vetica", "SHIMA", "DaB", "SHACHU", "NERO HAIR", "MILLOR", "IRO", "mirror mirror", "OOO YY", "EIZO", "ARTIS SALON BRIDGE", "LIPPS", "GIFT", "STRAMA", "JUNES",
            "美容室HPに必要な7項目（比較ビズ）", "美容室サロンの制作実績222件（Web幹事）"]

import json, pathlib
OUT = "demo-lp/2026-11-19/chou-chou-un-autre-h9d5"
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

STY = [("short", "ショート", "カット", "60分", "えり足をすっきり。乾かすだけでまとまる長さ。"),
       ("bob", "ボブ", "カット＋カラー", "120分", "あごのラインでそろえて。毛先に動きをつけても。"),
       ("medium", "ミディアム", "カット＋パーマ", "150分", "肩につく長さ。ゆるいパーマで結んでもかわいく。"),
       ("long", "ロング", "カット＋トリートメント", "90分", "長さはそのまま、傷んだ毛先を整えて。")]
mihon = sec("mihon", "style", h2("なりたい長さから、<br>えらぶ。", "長さを選ぶと、後ろ姿の見本と、おすすめのメニュー・時間が出ます。") +
  '<div class="mh"><div class="mtabs" role="tablist">' + "".join(f'<button type="button" role="tab" aria-selected="{"true" if i==1 else "false"}" data-k="{k}" data-m="{m}" data-t="{t}" data-d="{d}">{n}</button>' for i, (k, n, m, t, d) in enumerate(STY)) + '</div>'
  '<div class="mview"><svg viewBox="0 0 200 200" role="img" aria-label="選んだ長さの後ろ姿のイメージイラスト"><g filter="url(#rough)"><circle cx="100" cy="100" r="96" fill="#E4EEEC"/><use id="mh-use" href="#h-bob"/></g></svg>' + CAP +
  '<div class="mout" aria-live="polite"><b id="mh-n">ボブ</b><p id="mh-d"></p><p class="mm"><span id="mh-m"></span><span id="mh-t"></span></p></div></div></div>'
  '<p class="note">見本はイメージです。実際のスタイル写真は、ご契約後にお店の作品に差し替えます。</p>')

def staffcard(ini, role, name, good):
    return f'<div class="stf"><span class="ini" aria-hidden="true">{ini}</span><div><small>{role}</small><b>{name}</b><p>得意：{good}</p></div></div>'
staff = sec("staffs", "staff", h2("スタッフ", "指名はネット予約か、お電話でどうぞ。") + '<div class="stfs">' +
  staffcard("K", "店長・スタイリスト", "かとう", "ショートカット・白髪を活かすカラー") + staffcard("M", "スタイリスト", "みやもと", "ゆるいパーマ・ブリーチなしの透明感カラー") + staffcard("A", "アシスタント", "あおき", "ヘッドスパ・子どものカット") +
  '</div><p class="kari">名前と得意分野は仮です。ご契約時にスタッフの方の写真と紹介に差し替えます。</p>')

work_svg = ('<svg viewBox="0 0 340 200" role="img" aria-label="カウンセリングに使う道具とハサミ・コームのイメージイラスト"><rect width="340" height="200" rx="16" fill="#E4EEEC"/><g filter="url(#rough)">'
            '<rect x="30" y="40" width="150" height="120" rx="8" fill="#fff" stroke="#1F2A2E" stroke-width="2"/><path d="M50 70h110M50 92h110M50 114h80" stroke="#9aa5aa" stroke-width="4"/>'
            '<use href="#scissors" x="190" y="40" width="130" height="64"/><use href="#comb" x="200" y="120" width="120" height="34"/><use href="#bottle" x="140" y="110" width="36" height="80"/></g></svg>')

concept = sec("concept", "concept", h2("店名にこめた、<br>ふたつの言葉。", "公式サイトで紹介されている、店名の由来です。") +
  '<div class="cwords"><div class="cw"><b>chou chou</b><span>シュシュ</span><p>フランス語で「お気に入り」。</p></div><div class="cw"><b>un autre</b><span>アノート</span><p>「もうひとつの」という意味。</p></div></div>'
  '<p class="note">「もうひとつのお気に入りの場所」として、スタッフがあたたかくお迎えします。</p>')

C = dict(main="#1F2A2E", main2="#2B3A3F", paper="#FAF9F7", wood="#EEF2F0", acc="#3F7D74", ink="#1F2A2E", gold="#D9B66A", line="#dfe3e1", on="#FAF9F7", sub="#5e6a6d")
G = dict(
 place=place, title_genre="美容室", description="埼玉県戸田市上戸田の美容室「シュシュアノート戸田公園（chou chou un autre）」。戸田公園駅から徒歩5分。丁寧なカウンセリング、ヘッドスパ、ヘアセット・着付けも。",
 fonts_href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;1,600&family=Zen+Old+Mincho:wght@600;700&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap",
 font_head='"Zen Old Mincho",serif', font_body='"Zen Kaku Gothic New",sans-serif', font_name='"Cormorant Garamond",serif', name_weight=600, colors=C, radius="999px", rv_menu=True,
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs=defs, area_line="戸田公園駅から徒歩5分　大人の隠れ家サロン",
 name_html='<small>美容室シュシュアノート　戸田公園</small><span class="nm">chou chou</span><span class="nm2">– un autre –</span>',
 catch="なりたい髪型を、<br>ゆっくり話すところから。", hero=hero, btn2=("#reserve", "ネットで予約する"), fixed2=("#reserve", "予約"),
 nav=[("#menu", "メニュー", "menu"), ("#concept", "お店のこと", "talk"), ("#reserve", "ご予約", "cal"), ("#access", "アクセス", "pin")],
 share_title="シュシュアノート戸田公園 chou chou un autre（戸田公園の美容室）", schema="HairSalon",
 sections=[
  scene("どんなことで<br>お悩みですか。", "はじめての方も、気になることから選んでください。", [("はじめて", "カウンセリング<br>からゆっくり", "#first", ICONS["first"]), ("髪の乾燥・傷み", "トリートメント<br>とヘッドスパ", "#menu", ICONS["bag"]), ("お出かけの日に", "ヘアセットと<br>着付け", "#menu", ICONS["menu"]), ("お店のこと", "店名にこめた<br>ふたつの言葉", "#concept", ICONS["talk"])], style="tile"),
  price_table("メニュー", "公式サイトで紹介されているメニューです。料金・所要時間は、お店に確認して入れます。", [
    ("カット・カラー・パーマ", [("カット", "", "要確認"), ("カラー", "", "要確認"), ("パーマ", "", "要確認")]),
    ("ケア", [("トリートメント", "", "要確認"), ("ヘッドスパ", "", "要確認")]),
    ("お出かけの日に", [("ヘアセット", "", "要確認"), ("着付け", "", "要確認")])], tag=None, note="料金・所要時間は載せていません。実際の内容は、お店に確認して入れます。"),
  concept,
  work("聞いてから、<br>施術へ。", work_svg, [("聞く", "しっかりカウンセリングを行い、ていねいにお話を伺ってから施術します。"), ("ケア", "普段のセットやヘアケア、ヘッドスパやトリートメントにも力を入れています。"), ("装う", "式などのヘアセットや、着付けも承ります。")], "内容は、お店の実際のやり方に合わせて書き直します。"),
  flow("first", "はじめての方へ", "ご予約からお帰りまでの流れです。", '<svg viewBox="0 0 340 130" role="img" aria-label="ハサミとコームとヘアケア用ボトルのイメージイラスト"><rect width="340" height="130" fill="#EEF2F0"/><g filter="url(#rough)"><use href="#scissors" x="40" y="30" width="110" height="55" transform="rotate(-15 95 57)"/><use href="#comb" x="170" y="50" width="100" height="30" transform="rotate(10 220 65)"/><use href="#bottle" x="280" y="20" width="40" height="90"/></g></svg>', "",
       [("ご予約", "ネット予約か、お電話で。"), ("カウンセリング", "なりたい髪型や、お悩みをていねいに伺います。"), ("施術", "気になることがあれば、いつでもお伝えください。")]),
  greeting("ごあいさつ", ["戸田公園駅の近く、", "五差路のそばにある、アットホームな美容室です。", "もうひとつのお気に入りの場所として、", "あたたかくお迎えします。"], "スタッフ一同", "chou chou -un autre-", None, vertical=False),
  reserve("ネット予約", "日にち・メニュー・時間を選ぶだけのイメージです。実際のご予約は、お店のネット予約・お電話に合わせます。", mode="menu", menus=["カット", "カラー", "パーマ", "トリートメント", "ヘアセット"], line_text="空いている時間や、季節のおすすめをお知らせ。"),
  news([("12月01日", "年末は混み合います。早めのご予約がおすすめです。"), ("11月20日", "冬の乾燥ケアのご案内です。"), ("11月01日", "年末年始の営業日をお知らせします。")], "店休日（毎週火曜）"),
  faq([("定休日はいつですか？", "毎週火曜日と年末年始です（公式サイトより）。"), ("営業時間を教えてください", "平日は9:00〜18:00（最終受付17:00）、土日祝は9:00〜17:00（最終受付16:00）です（公式サイトより）。"),
       ("ネット予約はできますか？", "公式サイトからネット予約ができます。お電話でも承ります。"), ("ヘアセットや着付けはできますか？", "式などのヘアセット、着付けも承っています。ご希望はお電話でご相談ください。"),
       ("駐車場はありますか？", None), ("子ども連れでも大丈夫ですか？", None), ("カードや電子マネーは使えますか？", None)]),
  access(place, "JR埼京線 戸田公園駅から歩いて5分（公式サイトより）", "%E5%9F%BC%E7%8E%89%E7%9C%8C%E6%88%B8%E7%94%B0%E5%B8%82%E4%B8%8A%E6%88%B8%E7%94%B0%EF%BC%93%E4%B8%81%E7%9B%AE%EF%BC%99%E2%88%92%EF%BC%96", title="営業時間・アクセス"),
 ],
 css="""
.fv{background:#FAF9F7;color:#1F2A2E}
.fv .catch,.fv .area{color:#1F2A2E}
.fv h1 .nm{font-size:clamp(46px,15vw,110px);font-style:italic;letter-spacing:0;line-height:.95;display:block}
.fv h1 .nm2{display:block;font-family:"Cormorant Garamond",serif;font-style:italic;font-size:clamp(22px,7vw,40px);color:#3F7D74;margin-top:2px}
.cwords{display:grid;gap:12px;margin-top:20px}.cw{background:#fff;border:1px solid #dfe3e1;border-radius:18px;padding:16px}.cw b{display:block;font-family:"Cormorant Garamond",serif;font-style:italic;font-size:34px;line-height:1.1}.cw span{color:#3F7D74;font-size:13px;font-weight:700}.cw p{margin-top:4px}
.concept{background:#FAF9F7}
.fv h1 small{letter-spacing:.12em;font-size:14px;display:block;margin-bottom:6px}
.fv .status{background:#fff;border-color:#dfe3e1}
.fv .btn.line{color:#1F2A2E;border-color:#1F2A2E}
.fv .cap{color:#5e6a6d}
.est{display:none}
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
@media(min-width:760px){.cwords{grid-template-columns:1fr 1fr}.mh{grid-template-columns:1fr 1fr;align-items:center}.mh .mtabs{grid-column:1/3}.stfs{grid-template-columns:repeat(3,1fr)}}
""",
 js="",
)
