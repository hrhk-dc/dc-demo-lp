"""飲食店／バー・スナックのお手本。架空店舗「スナック ひだまり」"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "food-snack", "バー・スナック", "飲食店", 120
RESEARCH = ["スナックポケット（留寿都）", "スナックの料金の分かりにくさ（Business Insider）", "スナックとカラオケの料金比較（ファイナンシャルフィールド）", "スナック うまい棒（小倉）",
            "スナックぽてと（Time Out）", "スナック&バーさかべ（神戸ポートタワーホテル）", "値札を下げたウイスキー（Precious）", "沖縄市のスナック（琉球新報）"]

place = {
 "name": "スナック ひだまり", "name_kana": "すなっく ひだまり", "category": "スナック", "genre": "飲食店/スナック",
 "address": "静岡県沼津市大手町0-0-0（テスト用の架空店舗）", "area": "沼津・大手町",
 "phone": "055-000-0000", "phone_digits": "0550000000",
 "hours": [{"day": d, "text": "定休日" if d == "日" else "19:00〜24:00"} for d in "月火水木金土日"],
 "closed_days": "日曜日", "rating": 4.6, "review_count": 41,
 "review_points": ["料金が分かりやすく、初めてでも安心して入れたという声", "ママの手料理がおいしいという声", "ひとりで行っても常連さんと話せて楽しいという声"],
 "price_level": "3,000〜5,000円", "website": None,
 "google_maps_url": "https://www.google.com/maps/search/?api=1&query=%E6%B2%BC%E6%B4%A5%E9%A7%85",
 "business_status": "OPERATIONAL", "sources": ["test_fixture"], "notes": "お手本用の架空店舗。店名・住所・電話・料金はすべて架空",
}

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="6"/><feDisplacementMap in="SourceGraphic" scale="1.4"/></filter>'
 '<symbol id="btl" viewBox="0 0 40 120"><path d="M14 0h12v30q12 8 12 26v62H2V56q0-18 12-26z"/><rect x="6" y="70" width="28" height="26" fill="#F6EBD8"/></symbol>'
 '<symbol id="mic" viewBox="0 0 60 140"><circle cx="30" cy="24" r="22" fill="#C9CED3" stroke="#1d1d1d" stroke-width="2"/><path d="M12 18h36M10 28h40" stroke="#8a9096"/><path d="M22 44h16l-4 90h-8z" fill="#2a2a2a"/></symbol>'
 '<symbol id="hb" viewBox="0 0 60 90"><path d="M8 10h44l-4 76H12z" fill="#fff" fill-opacity=".35" stroke="#F6EBD8" stroke-width="2"/><path d="M11 34h38l-3 50H14z" fill="#E9B04A" opacity=".85"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="2" fill="#fff" opacity=".7"/>' for x, y in [(22,70),(30,58),(38,74),(26,48)]) + '<rect x="16" y="26" width="16" height="12" fill="#fff" opacity=".6"/></symbol>'
)

hero = ('<svg class="hero-ill" viewBox="0 0 360 270" role="img" aria-label="ボトルが並ぶ棚とカウンターのハイボールとマイクのイメージイラスト"><rect width="360" height="270" fill="#2A1726"/>'
        '<circle cx="180" cy="80" r="70" fill="#E9B04A" opacity=".18"/><g filter="url(#rough)"><rect x="20" y="110" width="320" height="6" fill="#8a5a3a"/><rect x="20" y="40" width="320" height="6" fill="#8a5a3a"/>'
        + "".join(f'<use href="#btl" x="{30+i*34}" y="{46 if i%2 else 52}" width="22" height="64" fill="{c}"/>' for i, c in enumerate(["#3B6B4A", "#7A3A20", "#2E3E6B", "#8A6A2A", "#5A2A4A", "#3B6B4A", "#7A3A20", "#2E3E6B", "#8A6A2A"])) +
        '<rect x="0" y="190" width="360" height="80" fill="#7A4A2A"/><path d="M0 190h360" stroke="#E9B04A" stroke-width="3"/>'
        '<use href="#hb" x="60" y="128" width="60" height="90"/><use href="#mic" x="250" y="104" width="44" height="102" transform="rotate(14 272 155)"/></g>'
        '<text x="180" y="30" text-anchor="middle" font-family="Hachi Maru Pop,sans-serif" font-size="20" fill="#F7A9C4">♪ はじめての方も、どうぞ</text></svg>')

calc = sec("kcalc", "ryokin", h2("お会計、<br>先に計算できます。", "人数と時間、カラオケを歌う曲数を入れると、だいたいの合計が出ます。") +
  '<div class="kc"><div class="kf">'
  '<label>人数　<output id="kn">2</output>人<input type="range" id="kni" min="1" max="8" value="2"></label>'
  '<fieldset><legend>セット</legend>' + "".join(f'<label class="opt"><input type="radio" name="kset" value="{p}" data-m="{m}"{" checked" if m == 90 else ""}><span><b>{m}分</b>{p:,}円／人（飲み放題）</span></label>' for m, p in [(60, 3000), (90, 4000)]) + '</fieldset>'
  '<label>延長（30分ごと 1,000円／人）　<output id="ke">0</output>回<input type="range" id="kei" min="0" max="4" value="0"></label>'
  '<label>カラオケ（1曲 100円）　<output id="kk">5</output>曲<input type="range" id="kki" min="0" max="30" value="5"></label></div>'
  '<div class="kr" aria-live="polite"><p>だいたいの合計</p><p class="kt"><b id="kt">8,500</b>円</p><p id="kd" class="kd"></p><p class="cap">料金は表示例です。実際の料金をご契約時に確認して記入します。</p></div></div>')

C = dict(main="#2A1726", main2="#3A2236", paper="#FBF4EE", wood="#F3E3D8", acc="#C2416E", ink="#24141F", gold="#E9B04A", line="#ead6ca", on="#FBF4EE", sub="#655462")
G = dict(
 place=place, title_genre="スナック・カラオケ", description="沼津・大手町の「スナック ひだまり」。90分飲み放題のセット料金で、はじめての方もひとりでも。ママの手料理とカラオケを。",
 fonts_href="https://fonts.googleapis.com/css2?family=Hachi+Maru+Pop&family=Zen+Maru+Gothic:wght@400;500;700&display=swap",
 font_head='"Zen Maru Gothic",sans-serif', font_body='"Zen Maru Gothic",sans-serif', font_name='"Hachi Maru Pop",sans-serif', name_weight=400, colors=C, radius="14px",
 tex=dict(paper="none", wood="none", main=dots("#E9B04A", .06, 24, 1.4), alt="none"),
 defs=defs, ticker=["はじめての方も、おひとりでも大歓迎です", "今月のママの手料理：おでん（表示例）"],
 area_line="沼津・大手町　ママの手料理とカラオケ", name_small="スナック", name_big="ひだまり",
 catch="はじめてでも、ひとりでも。<br>料金はぜんぶ、先にお伝えします。", hero=hero, btn2=("#ryokin", "料金を計算する"), fixed2=("#ryokin", "料金"),
 nav=[("#ryokin", "料金", "menu"), ("#first", "はじめての方", "first"), ("#reserve", "ご予約", "cal"), ("#access", "アクセス", "pin")],
 share_title="スナック ひだまり（沼津）", schema="BarOrPub",
 sections=[
  scene("今夜は、<br>どんな気分？", "", [("ひとりで", "ママと<br>おしゃべり", "#first", ICONS["talk"]), ("歌いたい", "カラオケ<br>1曲100円", "#ryokin", ICONS["first"]), ("仲間と", "貸切<br>〜15名", "#reserve", ICONS["house"]), ("二次会に", "90分<br>飲み放題", "#ryokin", ICONS["menu"])], style="tile"),
  calc,
  price_table("料金", "すべて税込です。チャージや席料は、セット料金に入っています。", [
    ("セット（飲み放題）", [("60分", "", "3,000円"), ("90分", "", "4,000円"), ("延長30分", "", "1,000円")]),
    ("そのほか", [("カラオケ", "1曲", "100円"), ("ボトルキープ（焼酎）", "3か月", "4,000円〜"), ("ママの手料理", "日替わり", "500円〜")])], dark=False),
  flow("first", "はじめての方へ", "スナックがはじめてでも大丈夫です。", '<svg viewBox="0 0 300 160" role="img" aria-label="カウンターに置いたハイボールとおつまみのイメージイラスト"><rect width="300" height="160" rx="14" fill="#3A2236"/><g filter="url(#rough)"><rect x="0" y="110" width="300" height="50" fill="#7A4A2A"/><use href="#hb" x="40" y="40" width="54" height="81"/><use href="#hb" x="100" y="46" width="48" height="72"/><ellipse cx="210" cy="112" rx="56" ry="12" fill="#fff"/><path d="M170 108q40-20 80 0" fill="#E9B04A"/></g></svg>', '<div class="sizes"><div><b>服装</b>なんでも</div><div><b>ひとり</b>大歓迎</div><div><b>支払い</b>お帰りの時に</div></div>',
       [("扉をあけたら", "「はじめてです」と言ってください。料金を先にご説明します。"), ("セットを選ぶ", "60分か90分。途中で延長もできます。"), ("歌っても、話すだけでも", "カラオケは歌いたい時だけ。お話しだけの方も多いです。"), ("お会計", "お帰りの時に、明細をお見せします。")]),
  greeting("ごあいさつ", ["この町でお店を始めて十五年。", "仕事帰りにほっとひと息つける、", "ひだまりみたいな場所でありたいと思っています。", "はじめての方も、どうぞ気軽に。"], "ママ", "ひだまり", None, vertical=False),
  space("お店のなか", '<svg viewBox="0 0 340 200" role="img" aria-label="店内の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#24141F" stroke-width="2"><rect x="8" y="8" width="324" height="170" rx="10"/><path d="M30 40h200q20 0 20 20v20" stroke-width="10" stroke="#C9A06A"/><rect x="250" y="110" width="70" height="56" rx="8" fill="#F3E3D8"/><path d="M40 178v-12h50v12" stroke="#C2416E"/></g>'
        '<path d="M40 92h190" stroke="#24141F" stroke-width="16" stroke-linecap="round" stroke-dasharray="0 27"/><path d="M40 92h190" stroke="#fff" stroke-width="12" stroke-linecap="round" stroke-dasharray="0 27"/>'
        '<g font-family="Zen Maru Gothic,sans-serif" font-size="12" fill="#24141F"><text x="130" y="122" text-anchor="middle">カウンター 8席</text><text x="285" y="142" text-anchor="middle">ボックス</text><text x="290" y="40" text-anchor="middle">カラオケ</text><text x="65" y="160" fill="#C2416E" text-anchor="middle">入口</text></g></svg>',
        [("カウンター", "8席。ママの目の前です。"), ("ボックス席", "6名様まで。"), ("貸切", "15名様までご相談ください。")]),
  review(place, ["料金が分かりやすい", "手料理がおいしい", "ひとりでも楽しい"]),
  reserve("ご予約・貸切", "人数と時間を選ぶだけ。貸切は15名様までご相談ください。", line_text="今日の手料理や、貸切でお休みの日をお知らせ。"),
  news([("12月01日", "忘年会の貸切のご予約を承ります。"), ("11月20日", "今月の手料理はおでんです。"), ("11月01日", "年末年始の営業日のご案内。")], "店休日（毎週日曜）"),
  faq([("ひとりでも入れますか？", "はい、おひとりのお客さまも多いです。"), ("料金は先に教えてもらえますか？", "はい、入店時にご説明します。"), ("歌わなくても大丈夫ですか？", "はい、お話しだけの方も多いです。"),
       ("たばこは吸えますか？", None), ("カードや電子マネーは使えますか？", None), ("駐車場はありますか？", None)]),
  access(place, "JR沼津駅から歩いて5分", "%E6%B2%BC%E6%B4%A5%E9%A7%85", title="営業時間・アクセス"),
 ],
 css="""
.fv h1 .nm{font-size:clamp(70px,21vw,150px);color:#F7A9C4;text-shadow:0 0 18px rgba(247,169,196,.6)}
.tile a{border-radius:18px}
.kcalc{background:var(--paper)}
.kc{display:grid;gap:16px;margin-top:22px}
.kf{background:#fff;border:1px solid #ead6ca;border-radius:16px;padding:16px;display:grid;gap:14px}
.kf label{font-weight:700;display:block}
.kf input[type=range]{width:100%;accent-color:#C2416E;height:30px}
.kf output{font-size:20px;color:#C2416E}
.kf fieldset{border:none}.kf legend{font-weight:700;margin-bottom:6px}
.opt{display:block;margin-bottom:6px}
.opt input{position:absolute;opacity:0}
.opt span{display:block;border:2px solid #ead6ca;border-radius:12px;padding:10px 12px;cursor:pointer;font-weight:500}
.opt span b{margin-right:8px}
.opt input:checked+span{border-color:#C2416E;background:#fbe7ee}
.opt input:focus-visible+span{outline:3px solid #2A1726}
.kr{background:#2A1726;color:#FBF4EE;border-radius:16px;padding:18px}
.kt b{font-family:"Hachi Maru Pop",sans-serif;font-size:52px;color:#E9B04A;margin-right:4px}
.kd{font-size:14px;opacity:.85}
.kr .cap{color:#d8c8d2}
.aisatsu{background:#2A1726!important}
.rep{background:#3A2236!important}
@media(min-width:760px){.kc{grid-template-columns:1fr 1fr;align-items:start}}
""",
 js="""(function(){const f=document.querySelector(".kf");function upd(){const n=+document.getElementById("kni").value,e=+document.getElementById("kei").value,k=+document.getElementById("kki").value,s=document.querySelector("input[name=kset]:checked");
document.getElementById("kn").textContent=n;document.getElementById("ke").textContent=e;document.getElementById("kk").textContent=k;
const t=n*+s.value+n*e*1000+k*100;document.getElementById("kt").textContent=t.toLocaleString();
document.getElementById("kd").textContent=`${s.dataset.m}分セット ${(+s.value).toLocaleString()}円×${n}人`+(e?`＋延長${e*30}分`:"")+(k?`＋カラオケ${k}曲`:"");}
f.addEventListener("input",upd);upd();})();""",
)


from sora_conf import apply_sora
apply_sora(globals(), "snack")

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 kanban={"title": "まずは、この3つを。", "lead": "はじめての方も、この3つから楽しめます。",
         "items": [("ママの手料理", "500円〜", "日替わりの手料理です。おでんは、ママの定番になっています。", PX(17010905, 900, 900), "おでんのイメージ写真"),
                   ("セット（60分）", "3,000円", "飲み放題つきの60分。延長は30分ごと1,000円です。", PX(372959, 900, 900), "グラスのイメージ写真"),
                   ("ボトルキープ（焼酎）", "4,000円〜", "3か月のお預かり。次に来た時も、お好みの一本で。", PX(5371913, 900, 900), "お店のボトル棚のイメージ写真")],
         "more": ("#ryokin", "料金をすべて見る")},
 story={"title": "ママのおでんは、<br>四つの順で。", "lead": "お酒と一緒に、ゆっくり味わう一皿です。",
        "src": PX(4691225, 900, 1100), "alt": "おでんのイメージ写真",
        "steps": [("起", "まずは、だしの香り。カウンターに湯気が立つ時間です。"),
                  ("承", "大根をひと口。味が、しみ込んだところから楽しめます。"),
                  ("転", "お好みの練り物を、からしを少しだけ。お酒の味が引き立ちます。"),
                  ("結", "最後は、だしを一杯。体がふわっと温まって、お開きの一杯になります。")]},
 anshin={"title": "ご来店の前に", "lead": "はじめての方も、お一人でも。",
         "tags": ["はじめてでもOK", "お一人でもOK", "ボックス席あり", "貸切OK（15名様まで）", "ボトルキープOK", "カード可"],
         "rows": [("席数", "カウンター8席・ボックス席6名様まで"), ("個室・貸切", "個室はございません。貸切は15名様までご相談ください。"),
                  ("お支払い", "現金・クレジットカード（表示例）"), ("キャンセル規定", "貸切は前日までにお電話でご連絡ください。"),
                  ("予約の締め切り", "前日の20時まで（当日の空きはお電話でご確認ください）")],
         "notes": ["はじめての方は、扉をあけて「はじめてです」と声をかけてください。", "料金は、ご入店の時に先にご説明します。", "貸切の日は、お休みの日程をお知らせします。"]},
 people={"title": "お店をひらいているのは、<br>この人です。", "lead": "十五年、この町で続けてきました。",
         "items": [{"ini": "M", "role": "ママ", "name": "みやうち", "stats": [("15", "年", "この町で続けた年数"), ("20", "年", "接客の経験"), ("19", "時", "毎日、お店を開ける時刻")],
                    "quals": ["接客の経験", "食品衛生責任者"], "msg": "はじめての方の料金も、先にご説明します。"}]},
 updates={"title": "最近の、<br>お店のこと。", "lead": "冬のおでんと、年末年始のお知らせです。",
          "items": [("12.01", "お知らせ", "年末年始のお休みを、店頭でご案内しています", PX(17010905, 600, 600), "おでんのイメージ写真"),
                    ("11.20", "季節の新メニュー", "寒い季節に、おでんの具を増やしました", PX(4691225, 600, 600), "おでんのイメージ写真"),
                    ("11.03", "今日の仕込み", "朝、おでんのだしを取り始めました", PX(372959, 600, 600), "グラスのイメージ写真")]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'paper', 'pat': 'deco', 'alt': 'sparkle', 'dark': 'velvet', 'darkpat': 'deco', 'glow': '#ffe8ef', 'op': '.10', 'darkop': '.10'}
