"""教室・スクール／学習塾（個別指導・小中高）のお手本。架空の塾「ことのは個別指導塾」
シグネチャーは「学年・回数・指導の形を選ぶと月謝の目安が出る」計算機。保護者がいちばん知りたい料金を先に見せる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "school-juku", "学習塾（個別指導・小中高）", "教室・スクール", 10
RESEARCH = ["学習塾の料金比較記事（学年別・週の回数別に月謝を表で並べる見せ方）", "塾の口コミサイトの傾向（料金が内容に見合うか・先生との相性・連絡のこまめさ）",
            "景品表示法の優良誤認（合格実績の数え方・在籍の短い生徒を数えない）", "特定商取引法の特定継続的役務（学習塾：クーリング・オフと中途解約）",
            "これまでの全ジャンルの共通点（料金を先に見せる・はじめての流れ・よくある質問）"]

place = {
 "name": "ことのは個別指導塾", "name_kana": "ことのはこべつしどうじゅく", "category": "学習塾", "genre": "教室・スクール/学習塾",
 "address": "栃木県宇都宮市駅前通り0-0-0（テスト用の架空店舗）", "area": "宇都宮・駅前",
 "phone": "028-000-0000", "phone_digits": "0280000000",
 "hours": [{"day": d, "text": "定休日" if d == "日" else ("13:00〜20:00" if d == "土" else "15:00〜22:00")} for d in "月火水木金土日"],
 "closed_days": "日曜日", "rating": 4.6, "review_count": 38,
 "review_points": ["分かるまで何度でも聞ける雰囲気で、質問しやすいという声", "授業のあとに家での様子を伝えてくれて、連絡がこまめという声", "自習室が静かで、テスト前に毎日通えたという声"],
 "price_level": None, "website": None,
 "google_maps_url": "https://www.google.com/maps/search/?api=1&query=%E5%AE%87%E9%83%BD%E5%AE%AE%E9%A7%85",
 "business_status": "OPERATIONAL", "sources": ["test_fixture"], "notes": "お手本用の架空の塾。塾名・住所・電話・料金はすべて架空",
}

N, Y, ACC = "#1F3A5A", "#F2C14E", "#C9501F"
UN = lambda i, w=900: f"https://images.unsplash.com/{i}?auto=format&fit=crop&w={w}&q=70"
PH_CLASS, PH_NOTE, PH_PEN = "photo-1727109369808-fbab005cca4b", "photo-1511871893393-82e9c16b81e3", "photo-1599081595921-238c45c87bda"
_L = "Unsplash License（商用利用可・クレジット不要）"
IMAGES = [
 {"use": "トップ（OGP用・ローカル）", "url": "img/hero-wide.webp, img/hero-tall.webp", "source": "Pexels", "page": "https://www.pexels.com/photo/5905443/", "license": "Pexels License（商用利用可・クレジット不要）"},
 {"use": "トップの写真カード（日本の教室）", "url": UN(PH_CLASS), "source": "Unsplash", "page": "https://unsplash.com/photos/an-empty-classroom-with-desks-and-a-chalkboard-nkgAw4SFsWM", "license": _L},
 {"use": "定期テスト対策（ノートと鉛筆）", "url": UN(PH_NOTE), "source": "Unsplash", "page": "https://unsplash.com/photos/pencil-on-opened-notebook-9n1USijYJZ4", "license": _L},
 {"use": "学習報告（ノートと蛍光ペン）", "url": UN(PH_PEN), "source": "Unsplash", "page": "https://unsplash.com/photos/black-and-white-book-beside-brown-pencil-OFJ4iDE2VuE", "license": _L},
]
IMG = lambda i, alt, cls="": f'<img class="{cls}" src="{UN(i)}" alt="{alt}" width="900" height="600" loading="lazy" decoding="async">'

# ---- 悩み→答え（付せん）
_tr = [("授業についていけない", "どこで分からなくなったか、小テストで一緒に探します。つまずいた所まで戻って、1枚ずつ進めます。", "y"),
       ("家だと勉強しない", "教室で宿題を始める「自習の時間」をつくれます。やる場所とやる時間を先に決めます。", "b"),
       ("テスト前だけ頑張る", "テスト3週間前から計画表をつくり、ふだんの週にも少しずつ復習を入れます。", "p")]
trouble = sec("trouble", "trouble", h2("こんなお悩み、<br>ありませんか。", "付せんをタップすると、教室での答え方が開きます。") +
  '<div class="fusens">' + "".join(f'<details class="fs {c}"><summary><span class="q">Q</span>{q}</summary><p>{a}</p></details>' for q, a, c in _tr) + '</div>')

# ---- 月謝シミュレーター
GR = [("小学生", [8800, 15400, 20900]), ("中1・2", [11000, 19800, 27500]), ("中3", [13200, 24200, 33000]), ("高校生", [14300, 26400, 36300])]
def chips(name, opts):
    return f'<div class="gk" role="group" aria-label="{name}">' + "".join(f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}" data-v="{i}">{o}</button>' for i, o in enumerate(opts)) + '</div>'
geppi = sec("geppi", "geppi", h2("月謝の目安を、<br>その場で。", "3つ選ぶだけ。体験授業の前に、だいたいの金額が分かります。", "月謝シミュレーター") +
  '<div class="gp" data-t=\'' + str([p for _, p in GR]).replace(" ", "") + '\'>'
  '<p class="gl"><i>1</i>学年</p>' + chips("学年", [g for g, _ in GR]) +
  '<p class="gl"><i>2</i>週の回数（1回80分）</p>' + chips("週の回数", ["週1回", "週2回", "週3回"]) +
  '<p class="gl"><i>3</i>授業のかたち</p>' + chips("授業のかたち", ["先生1人に生徒2人", "先生1人に生徒1人"]) +
  '<div class="gr" aria-live="polite"><p class="big">月謝の目安<b><span id="gp-m">—</span><small>円／月</small></b></p>'
  '<p>1か月の授業<b id="gp-h">—</b></p><p>初月の合計の目安<b><span id="gp-f">—</span><small>円</small></b></p></div>'
  '<ul class="gx"><li><span>月謝</span><span></span><span id="gp-a">—</span></li><li><span>入塾金（初月のみ）</span><span></span><span>11,000円</span></li><li><span>教材費・季節講習</span><span></span><span>別途（面談で見積もり）</span></li></ul></div>'
  '<p class="note">金額はすべて表示例です（税込）。実際の料金は塾が決めます。</p>')

# ---- 時間割
_days = "月火水木金土日"
_slots = ["16:30", "18:00", "19:40"]
_fit = {"s": [(0, 1, 2, 3, 4, 5), (0, 1, 2, 3, 4, 5), ()], "m": [(), (0, 1, 2, 3, 4, 5), (0, 1, 2, 3, 4)], "k": [(), (), (0, 1, 2, 3, 4)]}  # 小・中・高×時間ごとの曜日
def _cell(si, d):
    if d == 6: return '<span class="tc off">休</span>'
    if d == 5 and si == 2: return '<span class="tc off">–</span>'
    cl = "".join(k for k in "smk" if d in _fit[k][si])
    return f'<span class="tc" data-g="{cl}">{"●" if cl else "–"}</span>'
_tt = ('<div class="tt" id="tt" role="table" aria-label="1週間の時間割の例（表示例）"><div class="ttr th"><span></span>' + "".join(f'<span class="{"off" if i == 6 else ""}">{d}</span>' for i, d in enumerate(_days)) + '</div>' +
  "".join(f'<div class="ttr"><span class="tl">{t}</span>' + "".join(_cell(si, d) for d in range(7)) + '</div>' for si, t in enumerate(_slots)) + '</div>')
week = sec("week", "week", h2("通いやすい曜日と時間を、<br>見つけてください。", "学年を選ぶと、通いやすいコマが光ります。", "1週間の時間割") +
  '<div class="gk wk" id="wk" role="group" aria-label="学年">' + "".join(f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}" data-g="{c}">{n}</button>' for i, (n, c) in enumerate([("小学生", "s"), ("中学生", "m"), ("高校生", "k")])) + '</div>' + _tt +
  '<p class="note">時間割は表示例です。土曜は13:00〜20:00、日曜は休みです。部活や習い事に合わせて組みます。</p>')

# ---- 定期テスト対策
_st = [("3週間前", "学校の範囲とテスト日を確認し、計画表をつくる"), ("2週間前", "苦手な単元を先生と解き直す"), ("1週間前", "学校のワークを回して、答え合わせをする"), ("前日", "間違えやすい所だけ見直して、早めに休む"), ("テスト後", "答案を見て、次の目標を決める")]
testprep = sec("testprep", "testprep", h2("定期テスト対策の流れ。", "横にスワイプして、5つの段階を見られます。", "テスト対策") +
  '<ol class="steps" tabindex="0" aria-label="定期テスト対策の流れ">' + "".join(f'<li><span class="sn">{i+1}</span><b>{a}</b><p>{b}</p></li>' for i, (a, b) in enumerate(_st)) + '</ol>' +
  f'<figure class="ph">{IMG(PH_NOTE, "開いたノートと鉛筆のイメージ写真")}</figure>')

# ---- 学習報告
report = sec("report", "report", h2("授業のあと、<br>報告が届きます。", "保護者の方へ、その日の様子をお送りします。", "学習報告のイメージ") +
  '<div class="rp-wrap"><div class="phone"><div class="noti"><span class="ap">ことのは個別指導塾</span><span class="tm">いま</span><b>本日の学習報告が届きました</b></div>'
  '<article class="rcard"><h3>学習報告<small>12月2日（火）</small></h3><dl>'
  '<dt>単元</dt><dd>中2 数学：一次関数のグラフ</dd><dt>できたこと</dt><dd>式からグラフをかく手順を、自分で説明できました。</dd>'
  '<dt>次回までの宿題</dt><dd>ワーク p.42〜43（10分ほど）</dd><dt>先生のひとこと</dt><dd>途中式を丁寧に書けていました。次回は文章題に進みます。</dd></dl></article></div>'
  f'<figure class="ph">{IMG(PH_PEN, "ノートと蛍光ペンのイメージ写真")}</figure></div>'
  '<p class="note">報告の見本です（表示例）。実際の形式は塾が決めます。</p>')

# ---- 先生紹介
_tc = [("K", "国語・社会", "言葉", "「どうして？」を大切に、答えまでの道すじを一緒に言葉にします。"), ("M", "数学・理科", "道", "計算ミスの原因を探して、同じ間違いを減らしていきます。"), ("S", "英語", "声", "声に出して読むところから、少しずつ自信をつけます。")]
teachers = sec("teachers", "teachers", h2("先生の紹介。", "担当教科とひとこと。紹介は表示例です。", "講師") +
  '<div class="tcs">' + "".join(f'<article class="tcard"><span class="ini" aria-hidden="true">{i}</span><div><h3>{n}の先生</h3><p class="sub">担当：{n}</p><p>{c}</p></div></article>' for (i, n, _, c) in [(a, b, _x, d) for a, b, _x, d in _tc]) + '</div>')

C = dict(main=N, main2="#284a6e", paper="#FBFCFD", wood="#EEF3F8", acc=ACC, ink="#1b2633", gold=Y, line="#dbe3ea", on="#FFFFFF", sub="#4f5d6b")
G = dict(
 place=place, title_genre="個別指導・小中高・定期テスト対策", description="宇都宮駅前の「ことのは個別指導塾」。小学生から高校生まで、先生1人に生徒1〜2人。月謝の目安をその場で出せます。無料体験授業あり。",
 fonts_href="", font_head='"Zen Maru Gothic",sans-serif', font_body='"BIZ UDPGothic",sans-serif', name_weight=900, colors=C, radius="14px", rv_menu=True,
 tex=dict(paper="none", wood="none", main="none", alt="none"), defs="", area_line="宇都宮駅から歩いて4分　小・中・高", name_small="個別指導塾", name_big="ことのは",
 catch="分かるまで、何度でも聞いていい教室。", hero="", btn2=("#reserve", "無料体験を予約"), fixed2=("#geppi", "月謝"),
 nav=[("#geppi", "月謝", "bag"), ("#menu", "コース", "menu"), ("#reserve", "体験予約", "first"), ("#access", "アクセス", "pin")],
 share_title="ことのは個別指導塾（宇都宮）", schema="EducationalOrganization",
 sections=[
  trouble, geppi, week,
  price_table("コースと料金の表示例", "授業は1回80分。曜日と時間は、部活や習い事に合わせて選べます。", [
    ("小学生", [("算数・国語の個別指導", "週1回〜", "8,800円〜"), ("中学準備（6年生の冬から）", "週1回〜", "8,800円〜")]),
    ("中学生", [("5教科から選ぶ個別指導", "週1回〜", "11,000円〜"), ("定期テスト対策（テスト前）", "授業のある人", "無料"), ("高校受験コース（中3）", "週2回〜", "24,200円〜")]),
    ("高校生", [("数学・英語の個別指導", "週1回〜", "14,300円〜"), ("大学受験の相談", "月1回", "無料")])],
    note="料金は月謝（税込）の表示例です。"),
  testprep, report, teachers,
  greeting("塾長からのごあいさつ", ["勉強が苦手なのは、", "どこで分からなくなったかが、見えていないだけのことが多いです。", "一緒にそこまで戻って、", "一歩ずつ進めていきましょう。"], "塾長", "言葉 はじめ", None, vertical=False),
  space("教室のご案内", f'<svg viewBox="0 0 340 200" role="img" aria-label="教室の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="{N}" stroke-width="2"><rect x="8" y="8" width="324" height="170" rx="12"/><path d="M180 8v170"/>'
        + "".join(f'<rect x="{x}" y="{y}" width="44" height="30" rx="4" fill="#EAF1F6"/>' for x in (24, 78, 130) for y in (28, 72)) +
        f'<rect x="200" y="28" width="112" height="70" rx="6" fill="#FDF3D6"/><rect x="200" y="114" width="60" height="50" rx="6"/><path d="M60 178v-12h60v12" stroke="{ACC}"/></g>'
        f'<g font-family="BIZ UDPGothic,sans-serif" font-size="12" fill="#1b2633"><text x="96" y="126" text-anchor="middle">個別ブース</text><text x="256" y="68" text-anchor="middle">自習室</text><text x="230" y="144" text-anchor="middle">面談室</text><text x="90" y="162" fill="{ACC}" text-anchor="middle">入口</text></g></svg>',
        [("個別ブース", "となりを気にせず、先生とだけ話せる仕切りつきの席です。"), ("自習室", "塾生は開いている時間ならいつでも使えます。"), ("面談室", "保護者の方との面談や、進路の相談に使います。"), ("送り迎え", "入口の前に車を一時停車できます。")]),
  review(place, ["質問しやすい", "連絡がこまめ", "自習室が静か"]),
  reserve("無料体験・学習相談の予約", "日にちとご用件を選ぶだけ。体験授業のあとに、無理に入塾をすすめることはありません。日曜日は選べないようになっています。", mode="menu", menus=["無料体験授業", "学習相談（保護者の方）", "自習室の見学"], line_text="時間割の変更や、季節講習のお知らせをお届けします。"),
  news([("12月01日", "冬期講習の受付を始めました（希望した人だけ）。"), ("11月20日", "中学生の期末テスト対策の日程をお知らせします。"), ("11月01日", "高校受験の学習相談を受け付けています。")], "休み（日曜）"),
  faq([("体験授業のあと、入塾しないといけませんか？", "いいえ。体験のあとに一度ご家庭で話し合ってから決めてください。"), ("部活があって決まった曜日に通えません。", "月ごとに曜日を変えられます。休んだ授業の振りかえもご相談ください。"),
       ("途中でやめることはできますか？", "できます。2か月を超え5万円を超える契約は、特定商取引法でクーリング・オフと中途解約のきまりがあります。入塾の前に書面でご説明します。"),
       ("合格実績はありますか？", None), ("兄弟で通うと割引はありますか？", None), ("送り迎えの車はとめられますか？", "入口の前に一時停車できます。")]),
  access(place, "JR宇都宮駅西口から歩いて4分", "%E5%AE%87%E9%83%BD%E5%AE%AE%E9%A7%85", title="開いている時間・アクセス"),
 ],
 css="",
 js="""(function(){const RM=matchMedia("(prefers-reduced-motion: reduce)").matches;
const g=document.querySelector(".gp");
if(g){const T=JSON.parse(g.dataset.t),S=[0,0,0],F=11000,gs=[...g.querySelectorAll(".gk")],cur={m:0,f:0};
const set=(id,v)=>document.getElementById(id).textContent=v.toLocaleString();
function anim(k,id,to){if(RM){cur[k]=to;set(id,to);return}const a=cur[k],t0=performance.now();(function f(t){const p=Math.min(1,(t-t0)/450),e=1-Math.pow(1-p,3);set(id,Math.round(a+(to-a)*e));if(p<1)requestAnimationFrame(f);else cur[k]=to})(t0)}
function u(){let m=T[S[0]][S[1]];if(S[2]===1)m=Math.round(m*1.6/100)*100;const n=(S[1]+1)*4;
anim("m","gp-m",m);anim("f","gp-f",m+F);document.getElementById("gp-a").textContent=m.toLocaleString()+"円";
document.getElementById("gp-h").innerHTML=n+"回<small>約"+Math.round(n*80/60)+"時間</small>"}
gs.forEach((k,i)=>k.onclick=e=>{const b=e.target.closest("button");if(!b)return;k.querySelectorAll("button").forEach(x=>x.setAttribute("aria-pressed","false"));b.setAttribute("aria-pressed","true");S[i]=+b.dataset.v;u()});u();}
const wk=document.getElementById("wk"),tt=document.getElementById("tt");
if(wk&&tt){function w(c){tt.querySelectorAll(".tc[data-g]").forEach(x=>x.classList.toggle("on",x.dataset.g.includes(c)))}
wk.onclick=e=>{const b=e.target.closest("button");if(!b)return;wk.querySelectorAll("button").forEach(x=>x.setAttribute("aria-pressed","false"));b.setAttribute("aria-pressed","true");w(b.dataset.g)};w("s");}
})();""",
)

THEME_CSS = f"""
:root{{--main:{N};--main2:#284a6e;--paper:#FBFCFD;--wood:#EEF3F8;--acc:{ACC};--ink:#1b2633;--gold:{Y};--line:#dbe3ea;--on:#fff;--sub:#4f5d6b;--r:16px;--card:#fff;--sh:0 10px 28px -18px rgba(31,58,90,.4)}}
body{{font-family:"BIZ UDPGothic",sans-serif;letter-spacing:.02em;line-height:1.85}}
h2,h3,.nm,.pr,.tag{{font-family:"Zen Maru Gothic",sans-serif}}
h2{{font-weight:900;letter-spacing:.03em;color:{N};font-size:clamp(25px,6.4vw,34px)}}
.dark h2,.dark h3{{color:#fff}}
section{{padding:64px 0}}
.tag{{background:#FDF3D6;border:0;color:{N};letter-spacing:.08em;white-space:normal}}
.fv.jh{{background:#FBFCFD repeating-linear-gradient(180deg,transparent 0 31px,rgba(31,58,90,.09) 31px 32px);color:{N};padding:26px 0 30px}}
.fv.jh .wrap{{display:grid;gap:18px}}
.jh .nmline{{font:700 14px "Zen Maru Gothic",sans-serif;color:{N};letter-spacing:.12em}}
.jh h1{{font-family:"Zen Maru Gothic",sans-serif;font-weight:900;font-size:clamp(34px,10.4vw,60px);line-height:1.35;color:{N};letter-spacing:.02em;word-break:keep-all;text-wrap:balance}}
.jh h1 em{{font-style:normal;background:linear-gradient(transparent 55%,rgba(242,193,78,.9) 55% 92%,transparent 92%);padding:0 .06em}}
.jh .lead2{{color:{"#4f5d6b"};max-width:30em}}
.chips3{{display:flex;flex-wrap:wrap;gap:8px;list-style:none}}
.chips3 li{{background:#fff;border:2px solid {N};border-radius:999px;padding:4px 14px;font-weight:700;font-size:14px;color:{N}}}
.jh .status{{background:#fff;border:1px solid var(--line);color:{N}}}
.jh .btn.acc{{background:{N};color:#fff}}.jh .btn.line{{border-color:{N};color:{N}}}
.jh .pcard{{margin:0;border-radius:24px;overflow:hidden;box-shadow:0 18px 36px -22px rgba(31,58,90,.6);border:6px solid #fff;transform:rotate(1.2deg)}}
.jh .pcard img{{display:block;width:100%;height:auto;aspect-ratio:4/3;object-fit:cover}}
.jh .cap{{color:#4f5d6b;text-align:left;padding:0}}
/* トップは中央揃え1列（サイト共通の中央揃えに合わせる）。写真はカードの中に収める */
.fv.jh .wrap{{grid-template-columns:minmax(0,1fr)!important;justify-items:center;text-align:center;gap:16px}}
.fv.jh .wrap>*{{grid-column:1!important;grid-row:auto!important;max-width:100%}}
.jh h1{{font-size:clamp(28px,8.4vw,56px)}}
.jh .lead2{{margin-inline:auto}}
.jh .chips3{{justify-content:center}}
.jh .cap{{text-align:center}}
.jh .pcard{{position:relative;width:100%;max-width:560px;aspect-ratio:4/3}}
.jh .pcard .fv-bg,.jh .pcard img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block;aspect-ratio:auto}}
.fusens{{display:grid;gap:14px;margin-top:24px}}
@media(min-width:760px){{.fusens{{grid-template-columns:repeat(3,1fr);align-items:start}}}}
.fs{{border-radius:4px 4px 18px 4px;padding:16px 16px;box-shadow:0 8px 14px -8px rgba(31,58,90,.35);transform:rotate(-.8deg)}}
.fs:nth-child(2){{transform:rotate(.9deg)}}.fs.y{{background:#FDEFB4}}.fs.b{{background:#DCEBF7}}.fs.p{{background:#FBE0DA}}
.fs summary{{cursor:pointer;font:900 17px "Zen Maru Gothic",sans-serif;color:{N};list-style:none;display:flex;gap:10px;align-items:center;min-height:48px}}
.fs summary::-webkit-details-marker{{display:none}}.fs .q{{flex:0 0 auto;width:30px;height:30px;border-radius:50%;background:{N};color:#fff;display:grid;place-items:center;font-size:15px}}
.fs p{{margin-top:8px;font-size:15px}}
.geppi{{background:var(--wood)}}
.gp{{background:#fff;border-radius:22px;padding:18px;margin-top:20px;max-width:680px;box-shadow:var(--sh)}}
.gl{{display:flex;gap:8px;align-items:center;font:900 15px "Zen Maru Gothic",sans-serif;color:{N};margin:16px 0 8px}}.gl:first-child{{margin-top:0}}
.gl i{{font-style:normal;width:24px;height:24px;border-radius:50%;background:{Y};display:grid;place-items:center;font-size:13px}}
.gk{{display:flex;flex-wrap:wrap;gap:8px}}
.gk button{{flex:1 1 calc(50% - 8px);min-height:56px;padding:0 12px;border:2px solid {N};background:#fff;color:{N};border-radius:14px;font:900 16px "Zen Maru Gothic",sans-serif;cursor:pointer}}
.gk button[aria-pressed="true"]{{background:{N};color:#fff;box-shadow:0 4px 0 {Y}}}
.gr{{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:20px}}
.gr p{{margin:0;background:#EEF3F8;color:{N};border-radius:14px;padding:10px 12px;font-size:13px}}
.gr .big{{grid-column:1/-1;background:{N};color:#fff;padding:14px 16px}}
.gr b{{display:block;font:900 24px "Zen Maru Gothic",sans-serif}}.gr .big b{{color:{Y};font-size:clamp(40px,12vw,56px);line-height:1.2;font-variant-numeric:tabular-nums}}
.gr b small{{font-size:13px;margin-left:6px;color:inherit;font-weight:700}}
.gx{{margin-top:14px;display:grid;gap:4px}}.gx li{{list-style:none;display:flex;gap:8px;align-items:baseline;font-size:14px}}.gx li span:nth-child(2){{flex:1;border-bottom:1px dotted #8896a3}}
.note{{font-size:13px;color:var(--sub);margin-top:12px}}
.week{{background:#fff}}.wk{{margin-top:18px;max-width:520px}}.wk button{{flex:1 1 0}}
.tt{{margin-top:14px;border:2px solid {N};border-radius:14px;overflow:hidden;background:#fff}}
.ttr{{display:grid;grid-template-columns:52px repeat(7,1fr)}}.ttr span{{padding:12px 0;text-align:center;font-size:14px;border-top:1px solid var(--line);border-left:1px solid var(--line)}}
.ttr.th span{{background:{N};color:#fff;font-weight:700;border-color:{N};padding:8px 0}}.ttr.th span.off,.tc.off{{background:#e3e6ea;color:#8a949e}}
.tl{{background:#EEF3F8;font-weight:700;font-size:11px!important}}.tc{{color:#b9c3cd}}
.tc.on{{background:{Y};color:{N};font-weight:900;box-shadow:inset 0 0 0 2px {N}}}
@media(prefers-reduced-motion:no-preference){{.tc{{transition:background .25s}}.tc.on{{animation:glow 1.6s ease-in-out infinite alternate}}.gk button{{transition:background .2s,color .2s}}}}
@keyframes glow{{to{{background:#f8d98a}}}}
.testprep{{background:var(--wood)}}
.steps{{list-style:none;display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;padding:6px 2px 14px;margin:20px -20px 0;padding-inline:20px;scroll-padding-inline:20px;-webkit-overflow-scrolling:touch}}
.steps li{{flex:0 0 72%;max-width:260px;scroll-snap-align:start;background:#fff;border-radius:16px;padding:16px;box-shadow:var(--sh);border-top:6px solid {Y}}}
.steps .sn{{display:inline-grid;place-items:center;width:28px;height:28px;border-radius:50%;background:{N};color:#fff;font-weight:900;margin-right:8px}}
.steps b{{font:900 20px "Zen Maru Gothic",sans-serif;color:{N}}}.steps p{{font-size:14px;margin-top:8px}}
@media(min-width:900px){{.steps li{{flex:1 1 0;max-width:none}}.steps{{margin-inline:0;padding-inline:0}}}}
.ph{{margin:20px 0 0}}.ph img{{width:100%;height:auto;border-radius:18px;display:block;aspect-ratio:3/2;object-fit:cover}}
.report{{background:#fff}}
.rp-wrap{{display:grid;gap:22px;margin-top:20px;align-items:center}}.rp-wrap .ph{{margin:0}}
@media(min-width:860px){{.rp-wrap{{grid-template-columns:1fr 1fr}}}}
.phone{{background:#1b2633;border-radius:30px;padding:16px 12px 18px;max-width:380px;box-shadow:0 20px 36px -22px rgba(31,58,90,.7)}}
.noti{{background:rgba(255,255,255,.94);border-radius:16px;padding:10px 12px;font-size:13px;display:grid;grid-template-columns:1fr auto;gap:2px 8px}}
.noti .ap{{font-size:11px;color:#5a6672}}.noti .tm{{font-size:11px;color:#5a6672}}.noti b{{grid-column:1/-1;color:{N}}}
.rcard{{background:#fff;border-radius:16px;padding:14px;margin-top:10px}}
.rcard h3{{color:{N};font-size:17px;display:flex;justify-content:space-between;align-items:baseline}}.rcard h3 small{{font-size:12px;color:#5a6672;font-weight:400}}
.rcard dt{{font-size:12px;font-weight:700;color:{ACC};margin-top:8px}}.rcard dd{{font-size:14px;margin:0}}
.teachers{{background:var(--wood)}}
.tcs{{display:grid;gap:12px;margin-top:20px}}@media(min-width:760px){{.tcs{{grid-template-columns:repeat(3,1fr)}}}}
.tcard{{display:flex;gap:14px;background:#fff;border-radius:16px;padding:16px;box-shadow:var(--sh)}}
.ini{{flex:0 0 auto;width:56px;height:56px;border-radius:50%;background:{Y};color:{N};font:900 26px "Zen Maru Gothic",sans-serif;display:grid;place-items:center;border:3px solid {N}}}
.tcard h3{{font-size:17px;color:{N}}}.tcard .sub{{font-size:12px;color:var(--sub)}}.tcard p{{font-size:14px;margin-top:4px}}
.menu{{background:#fff}}.demae,.seats{{background:var(--paper)}}
.job,.pgroup h3{{border-color:{Y}}}
.aisatsu{{background:{N}!important}}
.tile a{{background:#fff}}
"""

def _hero_pic(G):
    """トップ写真：img/hero-*.webp（ローカル）があればそれ、無ければ Unsplash の教室写真"""
    hi = G.get("hero_img")
    if hi:
        return (f'<picture class="fv-bg"><source media="(max-width:700px)" srcset="{hi.get("tall") or hi["wide"]}"><img src="{hi["wide"]}" '
                f'alt="{hi.get("alt") or G["place"]["name"] + "のイメージ写真"}" width="1600" height="900" fetchpriority="high" decoding="async"></picture>')
    return f'<img src="{UN(PH_CLASS)}" alt="日本の教室の机と黒板のイメージ写真" width="900" height="675" fetchpriority="high" decoding="async">'


THEME_CSS += f"""
section{{padding:50px 0}}
section>.wrap{{position:relative;z-index:1}}
h2{{position:relative;display:inline-block;padding-bottom:6px}}
h2::after{{content:"";position:absolute;left:0;right:-6px;bottom:0;height:8px;background:linear-gradient(transparent 40%,rgba(242,193,78,.75) 40%);border-radius:4px;z-index:-1}}
.dark h2::after,.testprep h2::after{{background:linear-gradient(transparent 40%,rgba(242,193,78,.55) 40%)}}
.trouble{{background:#fff {grid(N,.06,24)}}}
.trouble::after{{content:"?";position:absolute;right:6%;top:18px;font:900 90px "Zen Maru Gothic",sans-serif;color:rgba(31,58,90,.07);pointer-events:none;transform:rotate(12deg)}}
.geppi{{background:#EEF3F8}}
.geppi::before{{content:"";position:absolute;left:14px;right:14px;top:10px;height:0;border-top:2px dashed rgba(31,58,90,.18);pointer-events:none}}
.gp::before{{content:"";position:absolute}}
.week{{background:#fff repeating-linear-gradient(180deg,transparent 0 33px,rgba(31,58,90,.07) 33px 34px)}}
.week .tag,.report .tag{{outline:2px solid {ACC};outline-offset:3px;border-radius:999px}}
.menu{{background:#FBFCFD {grid(N,.05,22)}}}
.testprep{{background:#2F5D50;color:#fff;box-shadow:inset 0 0 0 6px #8a6a44,inset 0 0 0 8px rgba(0,0,0,.15)}}
.testprep h2,.testprep .lead,.testprep .note{{color:#fff}}
.testprep::after{{content:"";position:absolute;right:18px;bottom:20px;width:46px;height:8px;border-radius:3px;background:#fff;opacity:.8;pointer-events:none}}
.testprep .steps li{{color:#1b2633}}
.report{{background:#FDF8E6}}
.report::before{{content:"";position:absolute;right:-30px;top:30px;width:120px;height:120px;border-radius:50%;border:3px dashed rgba(201,80,31,.25);pointer-events:none}}
.teachers{{background:#E3F0EA}}
.demae{{background:#fff repeating-linear-gradient(180deg,transparent 0 31px,rgba(31,58,90,.07) 31px 32px)}}
.seats{{background:#FBFCFD {grid(N,.05,22)}}}
.rep{{background:#2F5D50!important}}
.fs::before{{content:"";position:absolute;left:50%;top:-8px;width:44px;height:14px;margin-left:-22px;background:rgba(255,255,255,.65);border-radius:2px;transform:rotate(-3deg)}}
.fs{{position:relative}}
.faq{{background:#fff}}
@media(prefers-reduced-motion:reduce){{.trouble::after,.report::before{{transform:none}}}}
"""


def _ln(a, c=N): return f"repeating-linear-gradient(180deg,transparent 0 28px,rgba(31,58,90,{a}) 28px 29px)"
THEME_CSS += f"""
body{{counter-reset:sec}}
section,section.dark{{padding:40px 0}}
@media(min-width:760px){{section,section.dark{{padding:56px 0}}}}
section h2{{margin:0}}.tag{{margin-bottom:8px}}.lead{{margin-top:6px}}
section h2:first-of-type::before{{counter-increment:sec;content:"No." counter(sec,decimal-leading-zero);display:block;width:fit-content;margin:0 0 8px;padding:2px 12px;background:{Y};color:{N};font:900 13px "Zen Maru Gothic",sans-serif;letter-spacing:.1em;border-radius:3px;transform:rotate(-2deg);box-shadow:0 2px 0 rgba(31,58,90,.25);outline:2px solid {ACC};outline-offset:2px}}
.fusens,.gp,.tt,.steps,.tcs,.rp-wrap{{margin-top:14px}}.steps{{margin-top:14px}}.ph{{margin-top:14px}}
.pgroups,.demae .grid,.seats .grid,.news .grid,.access .grid,.mcards,.tiers{{margin-top:14px}}.pgroups{{gap:14px}}
section.trouble{{background:#FFF3C4 {grid(N,.16,24)}}}
section.geppi{{background:linear-gradient(160deg,#CFE2F3,#EAF2FA 60%,#FDF1C9)}}
section.week{{background:#fff {_ln(.2)}}}
section.menu{{background:#fff {grid(N,.18,22)}}}
section.testprep{{background:radial-gradient(circle at 20% 15%,rgba(255,255,255,.14),transparent 45%),radial-gradient(circle at 85% 80%,rgba(255,255,255,.1),transparent 40%),#2F5D50}}
section.report{{background:repeating-linear-gradient(135deg,#FDF1C9 0 14px,#FBE9AE 14px 28px)}}
section.teachers{{background:#CFE6DB radial-gradient(rgba(47,93,80,.28) 1.6px,transparent 1.8px) 0 0/16px 16px}}
section.demae{{background:#fff {_ln(.22)};background-image:linear-gradient(90deg,transparent 22px,rgba(201,80,31,.45) 22px 24px,transparent 24px),{_ln(.22)}}}
section.seats{{background:#DCE8F4 {grid(N,.2,20)}}}
section.rep{{background:linear-gradient(150deg,#1F3A5A,#2F5D7A)!important;color:#fff}}
section.rv{{background:repeating-linear-gradient(135deg,#FFF0B8 0 16px,#FFE79A 16px 32px)}}
section.news{{background:#E6EFF8 {_ln(.2)}}}
section.faq{{background:#fff {grid(N,.16,26)}}}
section.access{{background:#1F3A5A radial-gradient(rgba(242,193,78,.28) 1.6px,transparent 1.8px) 0 0/18px 18px!important;color:#fff}}
section.aisatsu{{background:#2F5D50 {_ln(.16)}!important}}
section.rep h2,section.access h2,section.aisatsu h2,section.rep .lead{{color:#fff}}
/* トップ：少し小さめの角丸写真パネルを背景にして、その上に文字を重ねる（外側のノート罫線はそのまま） */
.fv.jh{{padding:14px 0 18px}}
.fv.jh .wrap{{padding-inline:14px;gap:8px}}
.jh .jpanel{{position:relative;width:100%;justify-self:stretch;border-radius:22px;overflow:hidden;min-height:min(80vh,620px);display:flex;flex-direction:column;justify-content:flex-end;box-shadow:0 18px 36px -22px rgba(31,58,90,.7);border:4px solid #fff;background:#1F3A5A}}
.jh .jpanel>.fv-bg,.jh .jpanel>img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}}
.jh .jpanel>.fv-bg img{{width:100%;height:100%;object-fit:cover;display:block}}
.jh .jpanel::after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(18,34,54,.15) 0%,rgba(18,34,54,.55) 38%,rgba(18,34,54,.88) 100%);pointer-events:none}}
.jh .jin{{position:relative;z-index:1;display:grid;gap:12px;justify-items:center;text-align:center;padding:28px 16px 22px;color:#fff}}
.jh .jin .nmline{{color:#fff;opacity:.92}}
.jh .jin h1{{color:#fff;text-shadow:0 2px 14px rgba(0,0,0,.35);margin:0}}
.jh .jin h1 em{{color:#FFD45C;background:linear-gradient(transparent 84%,rgba(242,193,78,.75) 84% 96%,transparent 96%)}}
.jh .jin .lead2{{color:rgba(255,255,255,.92);margin-inline:auto}}
.jh .jin .chips3{{justify-content:center}}
.jh .jin .chips3 li{{background:rgba(255,255,255,.95);border-color:#fff}}
.jh .jin .status{{background:rgba(255,255,255,.95);margin-inline:auto}}
.jh .jin .btns{{justify-content:center;margin-top:2px}}
.jh .jin .btn.acc{{background:{Y};color:{N}}}
.jh .jin .btn.line{{border:2px solid #fff;color:#fff;background:rgba(255,255,255,.08)}}
.jh .cap{{margin-top:2px}}
@media(min-width:760px){{.fv.jh{{padding:22px 0 24px}}.fv.jh .wrap{{padding-inline:20px}}.jh .jpanel{{min-height:560px;border-radius:28px}}.jh .jin{{padding:44px 40px 36px}}}}
/* 調整：外のノート背景をしっかり見せ、パネルは一回り小さく・低めに */
.fv.jh{{padding:24px 0 20px;background:linear-gradient(90deg,transparent 10px,rgba(201,80,31,.45) 10px 12px,transparent 12px),repeating-linear-gradient(180deg,transparent 0 27px,rgba(31,58,90,.22) 27px 28px),#FBFCFD}}
.fv.jh .wrap{{padding-inline:22px;gap:10px}}
.jh .jpanel{{min-height:clamp(360px,56vh,460px);border-radius:20px;border-width:3px}}
.jh .jin{{gap:8px;padding:18px 14px 16px}}
.jh .jin .nmline{{font-size:12px}}
.jh .jin h1{{font-size:clamp(26px,7.6vw,50px);line-height:1.3}}
.jh .jin .lead2{{font-size:14px;line-height:1.6}}
.jh .jin .chips3{{gap:6px}}.jh .jin .chips3 li{{font-size:12px;padding:2px 10px;border-width:1px}}
.jh .jin .status{{font-size:12px;padding:4px 12px;margin-top:0}}
.jh .jin .btns{{display:grid;grid-template-columns:1fr 1fr;gap:8px;width:100%;max-width:420px;margin-top:4px}}
.jh .jin .btn{{min-height:48px;padding:0 10px;font-size:15px;width:100%}}
.jh .cap{{font-size:12px}}
@media(min-width:760px){{.fv.jh{{padding:36px 0 28px}}.fv.jh .wrap{{padding-inline:48px}}.jh .jpanel{{min-height:440px;max-width:980px;justify-self:center;border-radius:26px}}.jh .jin{{padding:34px 36px 30px;gap:12px}}.jh .jin .lead2{{font-size:16px}}}}
"""

THEME_CSS += f"""
/* ===== 第5ラウンド：上質化（濃紺・白・山吹を少しだけ） ===== */
:root{{--r:14px;--sh:0 14px 32px -24px rgba(31,58,90,.28);--hair:rgba(31,58,90,.14)}}
body{{letter-spacing:.04em;line-height:1.95;color:#1f2a37}}
h1,h2,h3,.nm,.pr,.tag,.jh h1,.fs summary,.gl,.steps b,.tcard h3,.rcard h3,.ini,.gk button,.gr b,.jh .nmline{{font-family:"Shippori Mincho B1","Hiragino Mincho ProN",serif}}
h2{{font-weight:700;letter-spacing:.06em;line-height:1.5;font-size:clamp(22px,5.8vw,30px);color:{N};text-wrap:balance;word-break:keep-all;overflow-wrap:anywhere}}
h3{{font-weight:700;letter-spacing:.05em}}
p,li,dd{{overflow-wrap:anywhere;line-break:strict}}
.lead{{color:#4a5766;font-size:15px}}
.note,.cap,.sub{{font-size:12.5px;color:#5a6672}}
h2::after{{height:1px;left:0;right:auto;width:44px;bottom:0;background:{Y};border-radius:0}}
.dark h2::after,.testprep h2::after,.rep h2::after,.access h2::after,.aisatsu h2::after{{background:{Y}}}
h2{{padding-bottom:12px}}
.tag{{background:transparent;color:#8a6d1f;letter-spacing:.2em;font-size:11.5px;font-weight:700;padding:0;border:0}}
.week .tag,.report .tag{{outline:0}}
section h2:first-of-type::before{{content:"No." counter(sec,decimal-leading-zero);transform:none;background:transparent;box-shadow:none;outline:0;padding:0;border-radius:0;color:#8a6d1f;font:600 12px "Shippori Mincho B1",serif;letter-spacing:.24em;margin-bottom:6px}}
.rep h2:first-of-type::before,.access h2:first-of-type::before,.aisatsu h2:first-of-type::before,.testprep h2:first-of-type::before{{color:{Y}}}
/* 背景：模様は残し、彩度と濃さを落とす */
section.trouble{{background:#F7F5EE {grid(N,.07,24)}}}
.trouble::after{{display:none}}
section.geppi{{background:linear-gradient(170deg,#E9F0F7,#F6F9FC 70%)}}
.geppi::before{{display:none}}
section.week{{background:#fff {_ln(.08)}}}
section.menu{{background:#fff {grid(N,.07,22)}}}
section.testprep{{background:radial-gradient(circle at 20% 15%,rgba(255,255,255,.07),transparent 45%),#233F63;box-shadow:none}}
.testprep::after{{display:none}}
section.report{{background:#F7F5EE repeating-linear-gradient(135deg,transparent 0 14px,rgba(31,58,90,.035) 14px 28px)}}
.report::before{{display:none}}
section.teachers{{background:#EEF3F8 radial-gradient(rgba(31,58,90,.14) 1.2px,transparent 1.4px) 0 0/18px 18px}}
section.demae{{background:#fff {_ln(.08)};background-image:linear-gradient(90deg,transparent 22px,rgba(138,109,31,.3) 22px 23px,transparent 23px),{_ln(.08)}}}
section.seats{{background:#EEF3F8 {grid(N,.08,20)}}}
section.rep{{background:linear-gradient(150deg,#1F3A5A,#2A4B73)!important}}
section.rv{{background:#F7F5EE repeating-linear-gradient(135deg,transparent 0 16px,rgba(242,193,78,.12) 16px 32px)}}
section.news{{background:#F2F6FA {_ln(.08)}}}
section.faq{{background:#fff {grid(N,.06,26)}}}
section.access{{background:#1F3A5A radial-gradient(rgba(242,193,78,.18) 1.2px,transparent 1.4px) 0 0/20px 20px!important}}
section.aisatsu{{background:#233F63 {_ln(.07)}!important}}
.rep{{background:#1F3A5A!important}}
/* 付せん・カード：統一した角丸と極薄の罫線、柔らかい影 */
.fs{{border-radius:var(--r);transform:none!important;box-shadow:var(--sh);border:1px solid var(--hair)}}
.fs::before{{display:none}}
.fs.y{{background:#FBF6E6}}.fs.b{{background:#EEF3F8}}.fs.p{{background:#F6F2EC}}
.fs .q{{background:{N};font-family:"Shippori Mincho B1",serif}}
.fs summary{{font-size:16px;font-weight:700}}
.gp,.tcard,.steps li,.rcard,.tt{{border-radius:var(--r);box-shadow:var(--sh)}}
.tt{{border:1px solid var(--hair)}}
.steps li{{border-top:2px solid {Y}}}
.steps .sn{{background:transparent;color:#8a6d1f;border:1px solid {Y};width:26px;height:26px;font-weight:700}}
.ini{{background:#F6F2E4;border:1px solid {Y};color:{N};font-weight:700}}
.gl i{{background:{Y};font-size:12px}}
.gk button{{border:1px solid {N};border-radius:10px;font-weight:700;font-size:15px}}
.gk button[aria-pressed="true"]{{box-shadow:none;background:{N}}}
.gr p{{background:#F3F6FA;border-radius:10px}}
.gr .big{{background:{N}}}
.gr b{{font-weight:700}}
.tc.on{{box-shadow:none;background:#F8E3A6}}
.ph img,.jh .jpanel{{border-radius:var(--r)}}
.ph img{{filter:saturate(.92) contrast(1.02)}}
.jh .jpanel{{border-radius:18px;border:0;box-shadow:0 22px 40px -28px rgba(31,58,90,.55)}}
.jh .jpanel::after{{background:linear-gradient(180deg,rgba(18,34,54,.12) 0%,rgba(22,40,66,.58) 40%,rgba(22,40,66,.9) 100%)}}
.jh h1{{font-weight:700;letter-spacing:.06em;line-height:1.5}}
.jh .jin h1{{text-shadow:0 1px 12px rgba(0,0,0,.3);font-size:clamp(25px,7vw,46px)}}
.jh .jin h1 em{{color:#fff;background:linear-gradient(transparent 86%,rgba(242,193,78,.9) 86% 92%,transparent 92%)}}
.jh .jin .chips3 li{{background:transparent;color:#fff;border:1px solid rgba(255,255,255,.55);font-weight:500;letter-spacing:.08em}}
.jh .jin .status{{background:rgba(255,255,255,.92);border:0}}
.jh .jin .lead2{{letter-spacing:.06em}}
.fv.jh{{background:linear-gradient(90deg,transparent 10px,rgba(138,109,31,.28) 10px 11px,transparent 11px),repeating-linear-gradient(180deg,transparent 0 27px,rgba(31,58,90,.13) 27px 28px),#FBFCFD}}
/* ボタン：高さ48・角丸10・罫線1px に統一 */
.btn{{border-radius:10px;min-height:48px;font-weight:700;letter-spacing:.1em;box-shadow:none!important;border-width:1px}}
.jh .jin .btn.line{{border:1px solid rgba(255,255,255,.7)}}
.jh .jin .btn.acc{{background:{Y};color:{N}}}
.btn,.tile a,.gk button{{transition:background .25s,color .25s,opacity .25s}}
.btn:hover{{opacity:.9}}
/* スクロール表示（JSが動く時だけ隠す） */
@media(prefers-reduced-motion:no-preference){{
.js section:not(.fv) .wrap>*{{opacity:0;transform:translateY(12px);transition:opacity .6s ease,transform .6s ease}}
.js section:not(.fv) .wrap>*.in{{opacity:1;transform:none}}}}
@media(max-width:480px){{h2{{font-size:clamp(21px,6vw,25px)}}.lead,.note{{line-height:1.9}}}}
"""

def _cal_to_access(html):
    # お知らせ枠（#news）は作らない。店休日カレンダーだけアクセス欄の営業時間の下へ移す（セクション数を絞るため）
    import re
    m = re.search(r'<section class="news[^"]*" id="news"[^>]*>.*?</section>\s*', html, re.S)
    if not m:
        return html
    c = re.search(r'<div class="cal">.*?<p class="legend">.*?</p></div>', m.group(0), re.S)
    html = html.replace(m.group(0), "", 1)
    if c:
        html = re.sub(r'(<section class="access[^"]*" id="access".*?</table>)', lambda x: x.group(1) + c.group(0), html, count=1, flags=re.S)
    return html.replace("</style>", "#access .cal{margin-top:16px;color:#2B2A26}</style>", 1)


def THEME(html, G):
    import re
    html = _cal_to_access(html)
    P = G["place"]
    hero = (f'<header class="fv jh" id="top"><div class="wrap"><div class="jpanel">{_hero_pic(G)}<div class="jin">'
      f'<p class="nmline">{P["name"]}　<span>{G["area_line"]}</span></p>'
      '<h1><em>分かるまで</em>、<em>何度でも</em><br>聞いていい教室。</h1>'
      '<p class="lead2">先生が横に座って、つまずいた所から一緒に進めます。</p>'
      '<ul class="chips3"><li>先生1人に生徒2人まで</li><li>無料体験授業あり</li></ul>'
      '<p class="status" id="status" role="status"><span class="dot"></span><span id="status-text">営業時間を確認しています</span></p>'
      f'<div class="btns"><a class="btn acc" href="tel:{P["phone_digits"]}" aria-label="電話する {P["phone"]}">電話する</a><a class="btn line" href="#reserve">無料体験を予約</a></div>'
      '</div></div>'
      '<p class="cap">※写真はイメージです</p></div></header>')
    html = re.sub(r'<header class="fv.*?</header>', lambda m: hero, html, count=1, flags=re.S)
    link = '<link href="https://fonts.googleapis.com/css2?family=Shippori+Mincho+B1:wght@500;600;700&family=BIZ+UDPGothic:wght@400;700&display=swap" rel="stylesheet">'
    js = ('<script>(function(){var d=document.documentElement;try{if(!("IntersectionObserver" in window)||matchMedia("(prefers-reduced-motion:reduce)").matches)return;d.classList.add("js");'
      'var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add("in");io.unobserve(e.target)}})},{threshold:.08});'
      'document.querySelectorAll("section:not(.fv) .wrap>*").forEach(function(n){io.observe(n)});'
      'setTimeout(function(){document.querySelectorAll("section .wrap>*").forEach(function(n){n.classList.add("in")})},4000)}catch(e){d.classList.remove("js")}})();</script>')
    html = html.replace("</body>", js + "</body>", 1)
    return html.replace("</head>", link + "<style>" + THEME_CSS + "</style></head>", 1)
