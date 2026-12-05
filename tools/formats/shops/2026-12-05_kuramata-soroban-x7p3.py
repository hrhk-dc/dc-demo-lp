"""実店舗デモ：demo-lp/2026-12-05/kuramata-soroban-x7p3（お手本 genres/juku.py の全コピーから作成）
お手本の構造・全セクション・機能は削らない。書き換えるのは末尾の「店舗固有の差し替え」ブロックだけ。
トップ画像・メニュー写真など：お手本の img/ と同じ枚数・配置が自動でコピーされる（ジャンルに合う画像）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "school-juku", "学習塾（個別指導・小中高）", "教室・スクール", 10
RESEARCH = ["学習塾の料金比較記事（学年別・週の回数別に月謝を表で並べる見せ方）", "塾の口コミサイトの傾向（料金が内容に見合うか・先生との相性・連絡のこまめさ）",
            "景品表示法の優良誤認（合格実績の数え方・在籍の短い生徒を数えない）", "特定商取引法の特定継続的役務（学習塾：クーリング・オフと中途解約）",
            "これまでの全ジャンルの共通点（料金を先に見せる・はじめての流れ・よくある質問）"]

import json, pathlib
OUT = "demo-lp/2026-12-05/kuramata-soroban-x7p3"
TEMPLATE = "juku"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

N, G2, Y = "#1F3A5A", "#2F5D50", "#F2C14E"
defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="11"/><feDisplacementMap in="SourceGraphic" scale="1.2"/></filter>'
 f'<symbol id="board" viewBox="0 0 220 130"><rect x="4" y="4" width="212" height="112" rx="6" fill="{G2}" stroke="#8a6a44" stroke-width="7"/>'
 '<g fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" opacity=".9"><path d="M24 34h10M29 29v10M44 34q6-8 12 0t12 0"/><path d="M24 64l14 18 26-34"/><path d="M90 30h40M90 44h70M90 58h54"/><circle cx="170" cy="86" r="16"/><path d="M154 86h32M170 70v32"/></g>'
 f'<path d="M30 116h40v6H30z" fill="#fff" opacity=".8"/><rect x="150" y="113" width="22" height="7" rx="2" fill="{Y}"/></symbol>'
 f'<symbol id="desk" viewBox="0 0 160 90"><rect x="6" y="30" width="148" height="12" rx="3" fill="#C9A46A" stroke="{N}" stroke-width="2.4"/><path d="M20 42v44M140 42v44" stroke="{N}" stroke-width="5"/>'
 f'<path d="M30 28l40-6 40 6v-4l-40-6-40 6z" fill="#fff" stroke="{N}" stroke-width="2"/><path d="M70 18v10" stroke="{N}" stroke-width="2"/><path d="M118 26l26-16" stroke="{Y}" stroke-width="5" stroke-linecap="round"/><path d="M144 10l4-3" stroke="{N}" stroke-width="3"/></symbol>'
 f'<symbol id="clock" viewBox="0 0 40 40"><circle cx="20" cy="20" r="17" fill="#fff" stroke="{N}" stroke-width="2.6"/><path d="M20 9v11l7 5" fill="none" stroke="{N}" stroke-width="2.6" stroke-linecap="round"/></symbol>'
 f'<symbol id="kid" viewBox="0 0 60 80"><circle cx="30" cy="20" r="14" fill="#F6D7BE" stroke="{N}" stroke-width="2.4"/><path d="M16 18q2-14 14-14t14 14q-6-6-14-6t-14 6z" fill="{N}"/><path d="M8 80q0-34 22-34t22 34z" fill="{Y}" stroke="{N}" stroke-width="2.4"/></symbol>'
 f'<symbol id="teacher" viewBox="0 0 60 80"><circle cx="30" cy="20" r="14" fill="#F6D7BE" stroke="{N}" stroke-width="2.4"/><path d="M16 20q0-16 14-16t14 16l-4-8q-10 4-20 0z" fill="#5a4636"/><path d="M8 80q0-34 22-34t22 34z" fill="#fff" stroke="{N}" stroke-width="2.4"/><path d="M30 46v34" stroke="{N}" stroke-width="2"/></symbol>'
)

hero = (f'<svg class="hero-ill" viewBox="0 0 360 260" role="img" aria-label="黒板と机、ノートと鉛筆、時計のある教室のイメージイラスト"><rect width="360" height="260" rx="22" fill="#EAF1F6"/><g filter="url(#rough)">'
        '<use href="#board" x="30" y="22" width="220" height="130"/><use href="#clock" x="282" y="30" width="48" height="48"/>'
        '<use href="#teacher" x="262" y="98" width="70" height="94"/><use href="#kid" x="80" y="116" width="64" height="86"/><use href="#desk" x="40" y="168" width="170" height="90"/>'
        f'<path d="M0 240h360" stroke="{N}" stroke-width="3"/></g></svg>')

# 学年ごとの週1・2・3回の月謝（1対2の個別指導・80分・税込の表示例）
GR = [("小学生", [8800, 15400, 20900]), ("中学1・2年", [11000, 19800, 27500]), ("中学3年", [13200, 24200, 33000]), ("高校生", [14300, 26400, 36300])]
chips = lambda name, opts: '<div class="gk" role="group" aria-label="' + name + '">' + "".join(f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}" data-v="{i}">{o}</button>' for i, o in enumerate(opts)) + "</div>"
geppi = sec("geppi", "geppi", h2("学年と回数を選ぶと、<br>月謝の目安が出ます。", "体験授業の前に、だいたいの金額を知っておけます。") +
  '<div class="gp" data-t=\'' + str([p for _, p in GR]).replace(" ", "") + '\'>'
  '<p class="gl">学年</p>' + chips("学年", [g for g, _ in GR]) +
  '<p class="gl">週の回数（1回80分）</p>' + chips("週の回数", ["週1回", "週2回", "週3回"]) +
  '<p class="gl">授業のかたち</p>' + chips("授業のかたち", ["先生1人に生徒2人", "先生1人に生徒1人"]) +
  '<div class="gr" aria-live="polite"><p>月謝の目安<b id="gp-m">—</b></p><p>1か月の授業<b id="gp-h">—</b></p></div>'
  '<ul class="gx"><li><span>入塾金</span><span></span><span>11,000円</span></li><li><span>教材費</span><span></span><span>学年・教科で変わります</span></li><li><span>季節講習（夏・冬・春）</span><span></span><span>希望した人だけ</span></li></ul></div>'
  '<p class="note">金額は表示例です（税込）。実際の料金は塾が決めます。教材費・季節講習は、面談で見積もりを書いてお渡しします。</p>')

C = dict(main=N, main2="#284a6e", paper="#FAFAF6", wood="#EAF1F6", acc="#E2683C", ink="#1b2633", gold=Y, line="#dbe3ea", on="#FAFAF6", sub="#5a6672")
G = dict(
 place=place, title_genre="個別指導・小中高・定期テスト対策", description="宇都宮駅前の「ことのは個別指導塾」。小学生から高校生まで、先生1人に生徒1〜2人。月謝の目安をその場で出せます。無料体験授業あり。",
 fonts_href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;900&family=BIZ+UDPGothic:wght@400;700&display=swap",
 font_head='"Zen Maru Gothic",sans-serif', font_body='"BIZ UDPGothic",sans-serif', name_weight=900, colors=C, radius="12px", rv_menu=True,
 tex=dict(paper=grid(N, .05, 22), wood="none", main="none", alt="none"),
 defs=defs, area_line="宇都宮駅から歩いて4分　小・中・高", name_small="個別指導塾", name_big="ことのは",
 catch="分かるまで、<br>何度でも聞いていい教室です。", hero=hero, btn2=("#reserve", "無料体験を予約"), fixed2=("#geppi", "月謝"),
 nav=[("#geppi", "月謝", "bag"), ("#menu", "コース", "menu"), ("#first", "はじめて", "first"), ("#access", "アクセス", "pin")],
 share_title="ことのは個別指導塾（宇都宮）", schema="EducationalOrganization",
 sections=[
  scene("こんな時に、<br>相談してください。", "", [("テスト前", "定期テストの<br>2週間前から", "#menu", ICONS["cal"]), ("苦手教科", "1教科だけ<br>でもOK", "#geppi", ICONS["talk"]), ("受験", "志望校の<br>相談から", "#first", ICONS["first"]), ("自習", "自習室は<br>何度でも", "#seats", ICONS["house"])], style="tile"),
  geppi,
  price_table("コースと時間割", "授業は1回80分。曜日と時間は、部活や習い事に合わせて選べます。", [
    ("小学生", [("算数・国語の個別指導", "週1回〜", "8,800円〜"), ("中学準備（6年生の冬から）", "週1回〜", "8,800円〜")]),
    ("中学生", [("5教科から選ぶ個別指導", "週1回〜", "11,000円〜"), ("定期テスト対策（テスト前2週間）", "授業のある人", "無料"), ("高校受験コース（中3）", "週2回〜", "24,200円〜")]),
    ("高校生", [("数学・英語の個別指導", "週1回〜", "14,300円〜"), ("大学受験の相談", "月1回", "無料")]),
    ("時間割", [("1時間目", "", "15:30〜16:50"), ("2時間目", "", "17:00〜18:20"), ("3時間目", "", "18:40〜20:00"), ("4時間目（中高生）", "", "20:20〜21:40")])],
    note="料金は月謝（税込）の表示例です。土曜は13:00からの時間割になります。"),
  flow("first", "はじめての方へ", "体験授業のあとに、無理に入塾をすすめることはありません。", None, "",
       [("お問い合わせ", "電話か、このページの予約からどうぞ。"), ("学習相談", "保護者の方と一緒に、今の様子と目標を伺います（30分）。"), ("無料体験授業", "ふだんと同じ80分の授業を受けてみてください。"), ("お見積もり", "曜日・回数と月謝、教材費を紙に書いてお渡しします。")]),
  work("3つの<br>約束ごと。", '<svg viewBox="0 0 340 200" role="img" aria-label="先生が生徒の横に座って、ノートを一緒に見ているイメージイラスト"><rect width="340" height="200" fill="#EAF1F6"/><g filter="url(#rough)">'
       '<use href="#teacher" x="190" y="50" width="90" height="120"/><use href="#kid" x="80" y="60" width="86" height="114"/><use href="#desk" x="40" y="120" width="260" height="96"/>'
       f'<rect x="230" y="18" width="84" height="40" rx="10" fill="#fff" stroke="{N}" stroke-width="2"/><path d="M244 32h56M244 44h36" stroke="{N}" stroke-width="2"/><path d="M60 24l8 8 16-18" fill="none" stroke="{C["acc"]}" stroke-width="4" stroke-linecap="round"/></g></svg>',
       [("聞く", "「分からない」と言いやすいよう、先生は生徒の横に座ります。"), ("備える", "定期テストの2週間前から、学校の範囲に合わせて対策します。"), ("伝える", "毎回の授業の様子を、保護者の方へ連絡帳でお伝えします。")]),
  greeting("塾長からのごあいさつ", ["勉強が苦手なのは、", "どこで分からなくなったかが、見えていないだけのことが多いです。", "一緒にそこまで戻って、", "一歩ずつ進めていきましょう。"], "塾長", "言葉 はじめ", None, vertical=False),
  space("教室のご案内", f'<svg viewBox="0 0 340 200" role="img" aria-label="教室の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="{N}" stroke-width="2"><rect x="8" y="8" width="324" height="170" rx="12"/><path d="M180 8v170"/>'
        + "".join(f'<rect x="{x}" y="{y}" width="44" height="30" rx="4" fill="#EAF1F6"/>' for x in (24, 78, 130) for y in (28, 72)) +
        f'<rect x="200" y="28" width="112" height="70" rx="6" fill="#FDF3D6"/><rect x="200" y="114" width="60" height="50" rx="6"/><path d="M60 178v-12h60v12" stroke="{C["acc"]}"/></g>'
        f'<g font-family="BIZ UDPGothic,sans-serif" font-size="12" fill="#1b2633"><text x="96" y="126" text-anchor="middle">個別ブース</text><text x="256" y="68" text-anchor="middle">自習室</text><text x="230" y="144" text-anchor="middle">面談室</text><text x="90" y="158" fill="{C["acc"]}" text-anchor="middle">入口</text></g></svg>',
        [("個別ブース", "となりを気にせず、先生とだけ話せる仕切りつきの席です。"), ("自習室", "塾生は開いている時間ならいつでも使えます。"), ("面談室", "保護者の方との面談や、進路の相談に使います。"), ("送り迎え", "入口の前に車を一時停車できます。")]),
  review(place, ["質問しやすい", "連絡がこまめ", "自習室が静か"]),
  reserve("無料体験・学習相談の予約", "日にちとご用件を選ぶだけ。日曜日は選べないようになっています。", mode="menu", menus=["無料体験授業", "学習相談（保護者の方）", "自習室の見学"], line_text="時間割の変更や、季節講習のお知らせをお届けします。"),
  news([("12月01日", "冬期講習の受付を始めました（希望した人だけ）。"), ("11月20日", "中学生の期末テスト対策の日程をお知らせします。"), ("11月01日", "高校受験の学習相談を受け付けています。")], "休み（日曜）"),
  faq([("体験授業のあと、入塾しないといけませんか？", "いいえ。体験のあとに一度ご家庭で話し合ってから決めてください。"), ("部活があって決まった曜日に通えません。", "月ごとに曜日を変えられます。休んだ授業の振りかえもご相談ください。"),
       ("途中でやめることはできますか？", "できます。2か月を超え5万円を超える契約は、特定商取引法でクーリング・オフと中途解約のきまりがあります。入塾の前に書面でご説明します。"),
       ("合格実績はありますか？", None), ("兄弟で通うと割引はありますか？", None), ("送り迎えの車はとめられますか？", "入口の前に一時停車できます。")]),
  access(place, "JR宇都宮駅西口から歩いて4分", "%E5%AE%87%E9%83%BD%E5%AE%AE%E9%A7%85", title="開いている時間・アクセス"),
 ],
 css=f"""
.fv{{background:#FAFAF6 {grid(N, .06, 22)};color:#1b2633}}
.fv .area,.fv .catch{{color:#1b2633}}
.fv h1 small{{color:{G2}}}
.fv h1 .nm{{font-size:clamp(68px,20.5vw,140px);color:{N};white-space:nowrap;display:inline-block;width:fit-content;line-height:1.1;letter-spacing:0;padding:0 .06em;background:linear-gradient(transparent 66%,rgba(242,193,78,.75) 66%,rgba(242,193,78,.75) 90%,transparent 90%)}}
.fv .status{{background:#fff;border-color:#dbe3ea}}.fv .btn.line{{color:#1b2633;border-color:#1b2633}}.fv .cap{{color:#5a6672}}
.tile a{{background:#fff;border:2px solid #EAF1F6}}
.geppi{{background:#fff}}
.gp{{background:#EAF1F6;border-radius:16px;padding:16px;margin-top:18px;max-width:640px}}
.gl{{font-weight:700;font-size:14px;margin:10px 0 6px}}.gl:first-child{{margin-top:0}}
.gk{{display:flex;flex-wrap:wrap;gap:8px}}
.gk button{{min-height:48px;padding:0 14px;border:2px solid {N};background:#fff;color:{N};border-radius:24px;font:700 15px "BIZ UDPGothic",sans-serif;cursor:pointer}}
.gk button[aria-pressed="true"]{{background:{N};color:#fff}}
.gr{{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:16px}}
.gr p{{margin:0;background:{N};color:#fff;border-radius:12px;padding:10px 12px;font-size:13px}}
.gr b{{display:block;font:900 24px "Zen Maru Gothic",sans-serif;color:{Y}}}.gr b small{{font-size:14px;margin-left:6px;color:#fff}}
.gx{{margin-top:14px;display:grid;gap:4px}}
.gx li{{list-style:none;display:flex;gap:8px;align-items:baseline;font-size:14px}}
.gx li span:nth-child(2){{flex:1;border-bottom:1px dotted #8896a3}}
.note{{font-size:13px;color:var(--sub);margin-top:10px}}
.menu{{background:#EAF1F6}}
.job{{border-top-color:{Y}}}.job b{{color:{N}}}
.aisatsu{{background:{G2}!important}}
""",
 js="""(function(){const g=document.querySelector(".gp");if(!g)return;const T=JSON.parse(g.dataset.t),S=[0,0,0];
const gs=[...g.querySelectorAll(".gk")];
function u(){let m=T[S[0]][S[1]];if(S[2]===1)m=Math.round(m*1.6/100)*100;const n=(S[1]+1)*4;
document.getElementById("gp-m").textContent=m.toLocaleString()+"円";document.getElementById("gp-h").innerHTML=`${n}回<small>約${Math.round(n*80/60)}時間</small>`}
gs.forEach((k,i)=>k.onclick=e=>{const b=e.target.closest("button");if(!b)return;k.querySelectorAll("button").forEach(x=>x.setAttribute("aria-pressed","false"));b.setAttribute("aria-pressed","true");S[i]=+b.dataset.v;u()});u();})();""",
)

from sora_conf import apply_sora
apply_sora(globals(), "juku")

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 kanban={"title": "得意なのは、<br>定期テストと受験の相談です。", "lead": "教科と目標に合わせて、先生の組み方を決めます。", "tag": "得意なコース",
         "items": [("定期テスト対策", "", "学校の範囲に合わせて、テストの2週間前から毎回の授業で練習します。", PX(5905452, 900, 900), "勉強のイメージ写真"),
                   ("中学準備・高校受験", "", "内申と志望校の話を、学習相談で一緒に決めます。", PX(7054755, 900, 900), "学習机とノートのイメージ写真"),
                   ("数学・英語の個別指導", "", "つまずいた単元まで戻って、計算と文法を一つずつ確かめます。", PX(5905439, 900, 900), "勉強のイメージ写真")],
         "more": ("#menu", "コースと時間割を見る")},
 story={"title": "成績の伸びは、<br>こう確かめます。", "lead": "数字だけでなく、授業ごとの理解度を見て進めます。",
        "steps": [("学習計画をつくる", "学習相談で今の成績と目標を伺い、先生が週ごとの計画を立てます。"), ("確認テストで見る", "月に1回、短い確認テストで、どこまで分かっているかを見ます。"),
                  ("授業で直す", "分からなかった所を、次の授業の最初に戻って確かめます。"), ("保護者へ報告", "毎回の様子と確認テストの結果を、連絡帳でお伝えします。")]},
 first={"title": "はじめての方の料金", "lead": "入塾金は、初回だけ割引しています（表示例）。",
        "rows": [("入塾金", "11,000円", "0円"), ("教材費（1教科）", "2,200円", "1,100円")],
        "badges": ["入塾金は初回0円（表示例）", "教材費は初回半額（表示例）", "体験授業のあと、入塾はご自由に"]},
 anshin={"title": "ご入塾の前に", "lead": "体験授業で、教室の雰囲気をご覧ください。",
         "tags": ["無料体験授業あり", "1対1・1対2の個別指導", "自習室あり", "送り迎え（一時停車）OK", "定期テスト対策あり", "小学生から高校生まで"],
         "rows": [("対象", "小学生・中学生・高校生"), ("授業", "1回80分・週1回から（曜日と時間は選べます）"),
                  ("個室・ブース", "仕切りつきの個別ブース、面談室あり"), ("お支払い", "月謝（お支払い方法はご相談ください）"),
                  ("キャンセル規定", "授業の振替は、前日までにお電話でご連絡ください。"), ("予約の締め切り", "無料体験は、ご希望日の前日の20時まで（日曜日はお休みです）")],
         "notes": ["無料体験のあと、無理に入塾をすすめることはありません。", "学習相談は、保護者の方も一緒にご参加いただけます。", "季節講習は、希望した方だけご案内します。"]},
 updates={"title": "最近の、<br>塾だより。", "lead": "冬の講習と、テスト対策のお知らせです。",
          "items": [("12.01", "お知らせ", "冬期講習の受付を始めました。希望した方だけご案内します", PX(7054755, 600, 600), "学習机とノートのイメージ写真"),
                    ("11.20", "塾だより", "中学生の期末テスト対策の日程をお知らせします", PX(5905452, 600, 600), "勉強のイメージ写真"),
                    ("11.01", "塾だより", "高校受験の学習相談を受け付けています", PX(5905439, 600, 600), "勉強のイメージ写真")]},
 people={"title": "教えるのは、<br>この2人です。", "lead": "分からない所まで、一緒に戻ります。",
         "items": [{"ini": "H", "role": "塾長", "name": "ことば", "stats": [("20", "年", "指導の経験"), ("300", "人", "指導してきた生徒の数"), ("2", "つ", "資格（教員免許ほか）")],
                    "quals": ["教員免許（中学・高校）", "学習アドバイザー"], "msg": "「分からない」と言えることが、いちばんの一歩です。"},
                   {"ini": "M", "role": "数学担当の講師", "name": "まつもと", "stats": [("8", "年", "数学の指導経験"), ("120", "人", "高校受験の生徒の数"), ("1", "つ", "資格（数学の検定）")],
                    "quals": ["数学検定 準1級"], "msg": "計算の途中で止まったところから、一緒に見直します。"}]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'paper', 'pat': 'grid', 'alt': 'dots', 'dark': 'velvet', 'darkpat': 'grid', 'glow': '#ffffff', 'op': '.10'}


# =====================================================================
# 店舗固有の差し替え（ここだけ書き換える。上のお手本の中身は削らない）
#   差し替えてよいもの：店名・地域・ジャンル語・マップ/座標・分かっている住所/電話/営業時間
#   差し替えないもの  ：品書き・価格・店主紹介・強み等のサンプル内容（build が「表示例」注記を付ける）
# =====================================================================
G.update(
    area_line="板橋区坂下　珠算・学習",
    name_small="",
    name_big="倉俣珠算塾",
    title_genre="珠算塾・そろばん・学習指導",
    description="板橋区坂下の珠算塾「倉俣珠算塾」のご案内（営業用サンプル）。",
    share_title="倉俣珠算塾（板橋区坂下）",
    catch="そろばんで、<br>計算が好きになる教室です。",
)
SUBS = [("ことのは個別指導塾", "倉俣珠算塾"), ("ことのは", "倉俣珠算塾"), ("個別指導塾", "珠算塾"), ("宇都宮駅", "最寄り駅"), ("まつもと", "数学担当")]
