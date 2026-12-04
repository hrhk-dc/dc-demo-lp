"""実店舗デモ：demo-lp/2026-12-05/jo-nishidai-k4v7（お手本 genres/beauty.py の全コピーから作成）
お手本の構造・全セクション・機能は削らない。書き換えるのは末尾の「店舗固有の差し替え」ブロックだけ。
トップ画像・メニュー写真など：お手本の img/ と同じ枚数・配置が自動でコピーされる（ジャンルに合う画像）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "beauty-hair", "美容室（ヘア）", "美容院", 10
RESEARCH = ["VeLO & vetica", "SHIMA", "DaB", "SHACHU", "NERO HAIR", "MILLOR", "IRO", "mirror mirror", "OOO YY", "EIZO", "ARTIS SALON BRIDGE", "LIPPS", "GIFT", "STRAMA", "JUNES",
            "美容室HPに必要な7項目（比較ビズ）", "美容室サロンの制作実績222件（Web幹事）"]

import json, pathlib
OUT = "demo-lp/2026-12-05/jo-nishidai-k4v7"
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

plan_svg = ('<svg viewBox="0 0 340 220" role="img" aria-label="店内の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#1F2A2E" stroke-width="2"><rect x="8" y="8" width="324" height="190" rx="4"/>'
            '<path d="M30 30h170" stroke-width="6" stroke="#B9CDC9"/><rect x="220" y="24" width="96" height="70" fill="#E4EEEC"/><rect x="220" y="110" width="96" height="70" fill="#f1ede6"/><path d="M40 198v-14h50v14" stroke="#3F7D74"/></g>'
            + "".join(f'<rect x="{x}" y="44" width="30" height="30" rx="8" fill="#1F2A2E"/>' for x in (36, 82, 128, 174)) +
            '<circle cx="250" cy="60" r="12" fill="#fff" stroke="#1F2A2E"/><circle cx="286" cy="60" r="12" fill="#fff" stroke="#1F2A2E"/>'
            '<g font-family="Zen Kaku Gothic New,sans-serif" font-size="12" fill="#1F2A2E"><text x="115" y="96" text-anchor="middle">セット面 4席</text><text x="268" y="86" text-anchor="middle">シャンプー台</text><text x="268" y="150" text-anchor="middle">個室（1席）</text><text x="70" y="140">キッズスペース</text><text x="65" y="176" fill="#3F7D74" text-anchor="middle">入口</text></g></svg>')

C = dict(main="#1F2A2E", main2="#2B3A3F", paper="#FAF9F7", wood="#EEF2F0", acc="#3F7D74", ink="#1F2A2E", gold="#B9CDC9", line="#dfe3e1", on="#FAF9F7", sub="#5e6a6d")
G = dict(
 place=place, title_genre="美容室", description="所沢・日吉町の美容室「hair salon Lien」。丁寧なカウンセリングと、白髪を活かすカラー。キッズスペースと個室もあります。",
 fonts_href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Zen+Old+Mincho:wght@600;700&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap",
 font_head='"Zen Old Mincho",serif', font_body='"Zen Kaku Gothic New",sans-serif', font_name='"Cormorant Garamond",serif', name_weight=600, colors=C, radius="999px", rv_menu=True,
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs=defs, area_line="所沢・日吉町の美容室", name_small="hair salon", name_big="Lien",
 catch="なりたい髪型を、<br>ゆっくり話すところから。", hero=hero, btn2=("#reserve", "ネットで予約する"), fixed2=("#reserve", "予約"),
 nav=[("#menu", "メニュー", "menu"), ("#style", "スタイル", "seat"), ("#reserve", "ご予約", "cal"), ("#access", "アクセス", "pin")],
 share_title="hair salon Lien（所沢の美容室）", schema="HairSalon",
 sections=[
  scene("どんなことで<br>お悩みですか。", "はじめての方も、気になることから選んでください。", [("はじめて", "カウンセリング<br>からゆっくり", "#first", ICONS["first"]), ("白髪が気になる", "明るく<br>ぼかすカラー", "#menu", ICONS["menu"]), ("髪の傷み", "トリートメント<br>とスパ", "#menu", ICONS["bag"]), ("子どもと一緒に", "キッズ<br>スペースあり", "#seats", ICONS["house"])], style="tile"),
  price_table("メニューと料金", "時間はおおよその目安です。", [
    ("カット", [("カット（シャンプー・ブロー込み）", "60分", "4,950円"), ("前髪カット", "15分", "1,100円"), ("キッズカット（小学生まで）", "30分", "2,750円")]),
    ("カラー", [("カット＋カラー", "120分", "9,900円"), ("白髪ぼかしハイライト", "150分", "12,100円"), ("リタッチ（根元）", "75分", "5,500円")]),
    ("パーマ・ストレート", [("カット＋パーマ", "150分", "11,000円"), ("縮毛矯正", "180分", "16,500円")]),
    ("ケア", [("トリートメント", "30分", "3,300円"), ("ヘッドスパ", "30分", "3,850円")])], tag=None),
  mihon,
  staff,
  work("話す、切る、<br>家でも同じに。", work_svg, [("聞く", "なりたい形と、毎朝のお手入れの時間をまず伺います。"), ("切る", "髪の生え方とくせを見て、乾かすだけでまとまるように。"), ("伝える", "家での乾かし方とスタイリングをお伝えします。")]),
  flow("first", "はじめての方へ", "予約からお帰りまでの流れです。", None, "",
       [("ご予約", "ネットかお電話で。指名なしでも大丈夫です。"), ("カウンセリング", "写真を見せていただいてもかまいません。10分ほどお話しします。"), ("施術", "途中で気になることがあれば、いつでもどうぞ。"), ("お帰りの前に", "家でのお手入れと、次回の目安をお伝えします。")]),
  greeting("ごあいさつ", ["美容室が少しにがて、という方にこそ来てほしくて、", "席の間を広く取り、個室もひとつ用意しました。", "髪のことは、どんな小さなことでも聞いてください。"], "オーナー", "Lien", None, vertical=False),
  space("店内のご案内", plan_svg, [("セット面", "4席。となりとの間を広く取っています。"), ("個室", "1席。人目が気になる方に。"), ("キッズスペース", "お子様連れでもどうぞ。")]),
  review(place, ["カウンセリングが丁寧", "白髪染めが自然", "子ども連れでも安心"]),
  reserve("ネット予約", "日にち・メニュー・時間を選ぶだけ。定休日は選べないようになっています。", mode="menu", menus=["カット", "カット＋カラー", "カット＋パーマ", "縮毛矯正", "ヘッドスパ"], line_text="空いている時間や、季節のおすすめメニューをお知らせ。"),
  news([("12月01日", "年末は混み合います。早めのご予約がおすすめです。"), ("11月15日", "冬のあいだ、ヘッドスパを10分延長します。"), ("11月01日", "年末年始の営業日のご案内。")], "店休日（毎週火曜）"),
  faq([("営業時間を教えてください", "ご来店前に、お店へお問い合わせください。"), ("定休日はいつですか？", "ご来店前に、お店へお問い合わせください。"), ("当日の予約はできますか？", "ご来店前に、お店へお問い合わせください。"), ("子ども連れでも大丈夫ですか？", "ご来店前に、お店へお問い合わせください。"),
       ("指名料はかかりますか？", "ご来店前に、お店へお問い合わせください。"), ("キャンセルはいつまでにすればいいですか？", "ご来店前に、お店へお問い合わせください。"), ("駐車場はありますか？", "ご来店前に、お店へお問い合わせください。"), ("カードや電子マネーは使えますか？", "ご来店前に、お店へお問い合わせください。")]),
  access(place, "西台駅から歩いてすぐ（詳しい道順は、お店に確認して記入します）", "%E6%9D%B1%E4%BA%AC%E9%83%BD%E6%9D%BF%E6%A9%8B%E5%8C%BA%E9%AB%98%E5%B3%B6%E5%B9%B3%EF%BC%99%E4%B8%81%E7%9B%AE%EF%BC%91%E2%88%92%EF%BC%99%20%E3%83%A1%E3%83%88%E3%83%AD%E3%83%BC%E3%83%89%E8%A5%BF%E5%8F%B0%20%E3%83%98%E3%82%A2%E3%83%BC%E3%82%B5%E3%83%AD%E3%83%B3%20Jo-", title="営業時間・アクセス"),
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
document.getElementById("mh-n").textContent=b.textContent;document.getElementById("mh-d").textContent=b.dataset.d;document.getElementById("mh-m").textContent="おすすめ："+b.dataset.m;document.getElementById("mh-t").textContent="目安 "+b.dataset.t;}
tabs.forEach(t=>t.onclick=()=>sel(t));sel(tabs[1]);})();""",
)


from sora_conf import apply_sora
apply_sora(globals(), "beauty")

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 kanban={"title": "いちばん得意なのは、<br>白髪を活かすカラーです。", "lead": "染めて隠すのではなく、ぼかして明るく。仕上がりを横にスワイプしてご覧ください。", "tag": "得意な施術",
         "items": [("白髪ぼかしハイライト", "12,100円", "白髪の多い部分に細かく明るい筋を入れて、伸びても目立ちにくくします。", PX(8218487, 900, 900), "ヘアカラーの施術のイメージ写真"),
                   ("透明感カラー", "9,900円", "ブリーチなしで、やわらかく透ける色に。", PX(3993133, 900, 900), "明るい美容室のイメージ写真"),
                   ("ショートカット", "4,950円", "乾かすだけでまとまる形に整えます。", PX(30911662, 900, 900), "カットのイメージ写真")],
         "more": ("#menu", "メニューと料金をすべて見る")},
 slider={"title": "仕上がり", "lead": "当店の施術例のイメージです。横にスワイプできます。",
         "items": [(PX(8218487, 800, 1000), "ヘアカラーのイメージ写真", "白髪ぼかしハイライト"), (PX(3993133, 800, 1000), "美容室のイメージ写真", "透明感カラー"),
                   (PX(30911662, 800, 1000), "カットのイメージ写真", "えり足すっきりショート"), (PX(13138476, 800, 1000), "美容室の店内のイメージ写真", "ゆるパーマ"),
                   (PX(3654937, 800, 1000), "ヘアセットのイメージ写真", "ツヤ髪トリートメント")]},
 staff_btn=True,
 fee={"title": "髪の長さによる<br>追加料金", "lead": "肩より長い方は、カラー・パーマ・縮毛矯正に追加料金がかかります。",
      "rows": [("ミディアム（肩につく長さ）", "＋1,100円"), ("ロング（胸まで）", "＋2,200円"), ("スーパーロング（胸より下）", "＋3,300円"), ("指名料", "550円")],
      "notes": ["ご予約の日時とメニューを決めてからご連絡ください。", "急なキャンセルや遅刻は、次のお客様のご迷惑になるため、お控えください。", "変更は前日までにお電話でお願いします。"]},
 people={"title": "担当するのは、<br>この人たちです。", "lead": "経験と得意なことを、数字でお伝えします。",
         "items": [{"ini": "K", "role": "店長・スタイリスト", "name": "かとう", "stats": [("15", "年", "美容師歴"), ("2", "万人", "担当したお客様"), ("8", "割", "白髪ケアのご相談")],
                    "quals": ["美容師免許", "毛髪診断士"], "msg": "白髪のお悩みは、まず相談だけでも大丈夫です。"},
                   {"ini": "M", "role": "スタイリスト", "name": "みやもと", "stats": [("9", "年", "美容師歴"), ("6", "千人", "担当したお客様"), ("40", "色", "カラーの調合レシピ")],
                    "quals": ["美容師免許", "カラーリスト検定"], "msg": "ブリーチなしの透明感カラーが得意です。"}]},
 updates={"title": "最近の、<br>お店のこと。", "lead": "新しいスタイルやお知らせを、Instagramから並べています。",
          "items": [("12.01", "新作", "冬にぴったりの、深みのあるブラウンカラー", PX(8218487, 600, 600), "ヘアカラーのイメージ写真"),
                    ("11.24", "スタイル", "乾かすだけで決まる、えり足すっきりショート", PX(30911662, 600, 600), "ショートカットのイメージ写真"),
                    ("11.15", "お店", "ヘッドスパの時間を、冬のあいだ10分延長します", PX(13138476, 600, 600), "美容室の店内のイメージ写真")]},
 anshin={"title": "ご来店の前に", "lead": "気になることを、先にまとめました。",
         "tags": ["当日予約OK", "指名予約OK", "個室あり", "キッズスペースあり", "駐車場2台", "カード・電子マネー可"],
         "rows": [("席数", "セット面4席・個室1席"), ("お支払い", "現金・クレジットカード・交通系IC・QR決済"), ("キャンセル", "前日までにお電話で"), ("当日のご予約", "空きがあればお電話で承ります")]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'soft', 'pat': 'terrazzo', 'alt': 'none', 'dark': 'velvet', 'glow': '#ffffff', 'op': '.10'}


# =====================================================================
# 店舗固有の差し替え（ここだけ書き換える。上のお手本の中身は削らない）
#   差し替えてよいもの：店名・地域・ジャンル語・マップ/座標・分かっている住所/電話/営業時間
#   差し替えないもの  ：品書き・価格・店主紹介・強み等のサンプル内容（build が「表示例」注記を付ける）
# =====================================================================
G.update(
    area_line="板橋区・高島平　ヘアーサロン",
    name_small="メトロード西台 ヘアーサロン",
    name_big="Jo- ジョー",
    title_genre="ヘアーサロン",
    description="板橋区高島平・メトロード西台のヘアーサロン「Jo-（ジョー）」のご案内（営業用サンプル）。住所・地図を掲載しています。",
    share_title="メトロード西台 ヘアーサロン Jo-（ヘアーサロン）",
    catch="西台駅そば、<br>メトロード西台のヘアーサロン。",
)
SUBS = [("所沢・日吉町の美容室", "板橋区・高島平のヘアーサロン"), ("所沢・日吉町", "板橋区・高島平"), ("所沢", "西台"), ("日吉町", "高島平"),
        ("hair salon Lien", "メトロード西台 ヘアーサロン Jo-"), ("hair salon", "メトロード西台 ヘアーサロン"), ("Lien", "Jo-"),
        ("毎週火曜", "定休日はお店に確認して記入します"), ("駐車場2台", "駐車場（表示例）")]
