"""実店舗デモ：demo-lp/2026-12-05/watou-nishidai-r5k8（お手本 genres/chuka.py の全コピーから作成）
お手本の構造・全セクション・機能は削らない。書き換えるのは末尾の「店舗固有の差し替え」ブロックだけ。
トップ画像・メニュー写真など：お手本の img/ と同じ枚数・配置が自動でコピーされる（ジャンルに合う画像）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "food-chuka", "中華・餃子", "飲食店", 100
RESEARCH = ["とん珍亭（町中華・冷凍餃子の自販機）", "中華屋 龍（冷凍餃子の通販）", "老舗中華屋の冷凍生餃子（ふるさと納税）", "町中華 縁（石巻）", "中華れすとらん とらの子（石巻）",
            "札幌の町中華（Retty）", "町中華の餃子（東洋経済）", "散歩の達人 町中華"]

import json, pathlib
OUT = "demo-lp/2026-12-05/watou-nishidai-r5k8"
TEMPLATE = "chuka"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

GY = '<path d="M6 30q34-34 68 0q-34 14-68 0z" fill="#F6E7C6" stroke="#8a6a3e" stroke-width="1.5"/><path d="M6 30q34 10 68 0l-2 6q-32 8-64 0z" fill="#C98A3E"/>' + "".join(f'<path d="M{18+i*10} {20-abs(i-2)*2}q3 4 0 8" stroke="#c9b48a" stroke-width="1.5" fill="none"/>' for i in range(5))
defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="5"/><feDisplacementMap in="SourceGraphic" scale="1.5"/></filter>'
 f'<symbol id="gyoza" viewBox="0 0 80 40">{GY}</symbol>'
 '<symbol id="sara" viewBox="0 0 200 100"><ellipse cx="100" cy="62" rx="94" ry="32" fill="#fff" stroke="#1d1d1d" stroke-width="2"/><ellipse cx="100" cy="60" rx="80" ry="24" fill="none" stroke="#C8322B" stroke-width="3" stroke-dasharray="6 4"/></symbol>'
 '<symbol id="chahan" viewBox="0 0 200 100"><use href="#sara"/><path d="M40 62q60-70 120 0z" fill="#EBC56A"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="{c}"/>' for x, y, c in [(70,46,"#7FA34B"),(90,36,"#E5536A"),(110,40,"#7FA34B"),(128,48,"#F2D27A"),(100,52,"#E5536A"),(80,56,"#7FA34B"),(118,56,"#7FA34B")]) + '</symbol>'
 '<symbol id="mabo" viewBox="0 0 200 100"><ellipse cx="100" cy="66" rx="80" ry="28" fill="#1d1d1d"/><ellipse cx="100" cy="58" rx="80" ry="26" fill="#fff" stroke="#1d1d1d" stroke-width="2"/><ellipse cx="100" cy="58" rx="66" ry="18" fill="#B8301E"/>' + "".join(f'<rect x="{x}" y="{y}" width="14" height="10" rx="2" fill="#FBF3E2"/>' for x, y in [(60,50),(84,56),(106,48),(124,58),(96,62)]) + '<path d="M70 46h4M120 50h4" stroke="#7FA34B" stroke-width="4"/></symbol>'
 '<symbol id="renge" viewBox="0 0 80 40"><path d="M4 18q20-14 44-6l26-6-2 8-24 6q-22 16-44-2z" fill="#fff" stroke="#1d1d1d" stroke-width="1.5"/><path d="M60 8l4 6" stroke="#C8322B" stroke-width="2"/></symbol>'
)

def gyo_plate(label, n=6):
    u = "".join(f'<use href="#gyoza" x="{22+i*19}" y="{38+(i%2)*4}" width="54" height="27" transform="rotate(-20 {49+i*19} 51)"/>' for i in range(n))
    return f'<svg viewBox="0 0 200 100" role="img" aria-label="{label}のイメージイラスト"><g filter="url(#rough)"><use href="#sara"/>{u}</g></svg>'
def dish(label, sym):
    return f'<svg viewBox="0 0 200 100" role="img" aria-label="{label}のイメージイラスト"><g filter="url(#rough)"><use href="#{sym}"/></g></svg>'

hero = ('<svg class="hero-ill" viewBox="0 0 360 270" role="img" aria-label="赤いテーブルに並んだ餃子とチャーハンと麻婆豆腐のイメージイラスト"><rect width="360" height="270" fill="#FFF7E8"/>'
        '<path d="M0 0h360v40H0z" fill="#C8322B"/><path d="M8 54h352" stroke="#C8322B" stroke-width="30" stroke-dasharray="26 20"/>' +
        '<g filter="url(#rough)"><rect x="0" y="170" width="360" height="100" fill="#C8322B"/><path d="M0 170h360" stroke="#1d1d1d" stroke-width="3"/>'
        '<use href="#chahan" x="10" y="110" width="170" height="85"/><use href="#mabo" x="180" y="100" width="170" height="85"/>'
        '<use href="#sara" x="60" y="180" width="240" height="120"/>' + "".join(f'<use href="#gyoza" x="{90+i*34}" y="208" width="70" height="35"/>' for i in range(5)) +
        '<use href="#renge" x="290" y="200" width="70" height="35"/></g><text x="180" y="30" text-anchor="middle" font-family="Dela Gothic One,sans-serif" font-size="22" fill="#FFF7E8" letter-spacing="10">餃子　炒飯　定食</text>'
        '<g class="steam" fill="none" stroke="#fff" stroke-width="3" stroke-opacity=".8"><path d="M100 110q-8-12 0-24t0-24"/><path d="M260 100q-8-12 0-24t0-24"/></g></svg>')

calc = sec("gcalc", "gyoza", h2("餃子のお持ち帰り、<br>いくつにしますか。", "焼き・生・冷凍と個数を選ぶと、合計と家での焼き方が出ます。") +
  '<div class="gc"><div class="gcf"><fieldset><legend>種類</legend>' + "".join(f'<label><input type="radio" name="gk" value="{k}" data-p="{p}"{" checked" if k=="nama" else ""}><span><b>{n}</b>{p}円／6個</span></label>' for k, n, p in [("yaki", "焼き餃子", 420), ("nama", "生餃子", 380), ("reito", "冷凍（30個）", 1650)]) +
  '</fieldset><label class="cnt2">数　<button type="button" id="gm" aria-label="減らす">−</button><output id="gn">2</output><button type="button" id="gp" aria-label="増やす">＋</button></label></div>'
  '<div class="gr" aria-live="polite"><svg viewBox="0 0 200 100" aria-hidden="true"><use href="#sara"/><g id="gpl"></g></svg><p class="gt">合計 <b id="gt">760</b>円</p><ol id="gh" class="gh"></ol></div></div>'
  '<p class="note">金額は表示例です。冷凍餃子は店頭の自販機でも買えるイメージです。</p>')

C = dict(main="#C8322B", main2="#A82822", paper="#FFF7E8", wood="#F7E3C0", acc="#1d1d1d", ink="#1d1d1d", gold="#E8B931", line="#ecd9b5", on="#FFF7E8", sub="#5f5246")
G = dict(
 place=place, title_genre="中華・餃子・持ち帰り", description="川口・本町の町中華「中華料理 福龍」。手包みの餃子と炒飯、ボリュームの定食。生餃子・冷凍餃子のお持ち帰りも。",
 fonts_href="https://fonts.googleapis.com/css2?family=Dela+Gothic+One&family=Zen+Kaku+Gothic+New:wght@400;500;700;900&display=swap",
 font_head='"Zen Kaku Gothic New",sans-serif', font_body='"Zen Kaku Gothic New",sans-serif', name_weight=900, colors=C, radius="6px",
 tex=dict(paper="none", wood=grid("#C8322B", .07, 18), main=noise(1,1,1,.05,".8",3), alt=grid("#C8322B", .06, 18)),
 defs=defs, ticker=["冷凍餃子は店頭の自販機で24時間（表示例）", "木曜定休・昼は11時から（表示例）"],
 area_line="川口・本町　創業四十年の町中華", name_small="中華料理", name_big="福龍",
 catch="手包みの餃子と、<br>鍋をふる炒飯と、<br>おなかいっぱいの定食を。", hero=hero, btn2=("#gyoza", "餃子の持ち帰り"), fixed2=("#gyoza", "持ち帰り"),
 nav=[("#menu", "メニュー", "menu"), ("#gyoza", "持ち帰り", "bag"), ("#seats", "お席", "seat"), ("#access", "営業時間", "pin")],
 share_title="中華料理 福龍（川口の町中華）", schema="Restaurant",
 sections=[
  scene("今日は、<br>なにを食べに。", "お昼の定食から、夜の一杯まで。", [("昼の定食", "ご飯<br>大盛り無料", "#menu", ICONS["menu"]), ("餃子で一杯", "焼き餃子と<br>生ビール", "#menu", ICONS["talk"]), ("家族で", "テーブル<br>小上がり", "#seats", ICONS["house"]), ("持ち帰り", "生・冷凍<br>餃子", "#gyoza", ICONS["bag"])], style="tile"),
  menu_cards("名物と定番", "定食はご飯・スープ・小鉢つき。ご飯大盛りは無料です。", [
    ("焼き餃子（6個）", "420円", "名物", "毎朝、店で皮から包みます。野菜たっぷり", gyo_plate("焼き餃子")),
    ("五目チャーハン", "850円", "人気", "強火でぱらっと。スープつき", dish("五目チャーハン", "chahan")),
    ("麻婆豆腐定食", "980円", None, "山椒は控えめ。辛さは言っていただければ調整します", dish("麻婆豆腐", "mabo"))],
    [("餃子定食", "880円"), ("ラーメン", "650円"), ("レバニラ定食", "980円"), ("生ビール（中）", "550円")]),
  calc,
  work("皮から、<br>手で包む。", gyo_plate("包みたての餃子", 6).replace('role="img"', 'role="img"'),
       [("練る", "皮は小麦粉から毎朝練ります。"), ("包む", "あんは国産の豚肉と、キャベツ・白菜・にら。"), ("焼く", "鉄の鍋で、羽根がつくまで焼きます。")], "内容は、お店の実際のやり方に合わせて書き直します。"),
  greeting("ごあいさつ", ["昭和の終わりに、夫婦でこの店を開きました。", "いまは息子と三人で、鍋をふっています。", "近所の方の、毎日のお昼ごはんの店でありたいと思っています。"], "店主", "福龍", None, vertical=False),
  space("お席のご案内", '<svg viewBox="0 0 340 210" role="img" aria-label="店内の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#1d1d1d" stroke-width="2"><rect x="8" y="8" width="324" height="180"/><rect x="24" y="24" width="160" height="34" fill="#F7E3C0"/><rect x="220" y="24" width="96" height="140" fill="#fbeedd"/><path d="M60 188v-14h50v14" stroke="#C8322B"/></g>'
        '<path d="M34 74h140" stroke="#1d1d1d" stroke-width="16" stroke-linecap="round" stroke-dasharray="0 28"/><path d="M34 74h140" stroke="#fff" stroke-width="12" stroke-linecap="round" stroke-dasharray="0 28"/>'
        + "".join(f'<rect x="{x}" y="110" width="56" height="40" fill="#C8322B" opacity=".25" stroke="#1d1d1d"/>' for x in (30, 110)) +
        '<g font-family="Zen Kaku Gothic New,sans-serif" font-size="12" fill="#1d1d1d"><text x="104" y="46" text-anchor="middle">厨房</text><text x="104" y="100" text-anchor="middle">カウンター 6席</text><text x="96" y="168" text-anchor="middle">テーブル 4名×2</text><text x="268" y="92" text-anchor="middle">小上がり</text><text x="268" y="108" text-anchor="middle">（〜12名）</text><text x="140" y="180" fill="#C8322B" text-anchor="middle">入口</text></g></svg>',
        [("カウンター", "6席。お一人でもどうぞ。"), ("テーブル", "4名様×2卓。"), ("小上がり", "最大12名様。お子様連れや宴会に。")]),
  review(place, ["餃子がもちもち", "定食のボリューム", "家族で入りやすい"]),
  reserve("小上がり・宴会のご予約", "日にち・人数・時間を選ぶだけ。お昼は予約なしでどうぞ。", line_text="冷凍餃子の入荷や、臨時休業をお知らせ。"),
  news([("12月01日", "年末の餃子・オードブルのご予約を承ります。"), ("11月15日", "店頭に冷凍餃子の自販機を置きました。"), ("11月01日", "冬限定の酸辣湯麺を始めました。")], "店休日（毎週木曜）"),
  faq([("定休日はいつですか？", "毎週木曜日です。"), ("ご飯の大盛りはできますか？", "定食のご飯は大盛り無料です。"), ("餃子は何個から持ち帰れますか？", "6個からです。"),
       ("辛さは調整できますか？", "麻婆豆腐などはご相談ください。"), ("出前はしていますか？", None), ("駐車場はありますか？", None), ("カードや電子マネーは使えますか？", None)]),
  access(place, "JR川口駅から歩いて8分", "%E5%B7%9D%E5%8F%A3%E9%A7%85"),
 ],
 css="""
.fv h1 .nm{font-size:clamp(96px,30vw,190px);color:#E8B931;letter-spacing:.04em;line-height:1}
h2{font-weight:900}
.fv h1 .nm{text-shadow:4px 4px 0 #1d1d1d}
.tile a{border:2px solid #1d1d1d;border-radius:6px;box-shadow:3px 3px 0 #C8322B}
.mcard{background:#FFF7E8!important;color:#1d1d1d;border:2px solid #1d1d1d}
.gcalc{background:var(--paper)}
.gc{display:grid;gap:16px;margin-top:22px}
.gcf{background:#fff;border:2px solid #1d1d1d;padding:14px}
.gcf fieldset{border:none}.gcf legend{font-weight:700;margin-bottom:6px}
.gcf label{display:block;margin-bottom:6px}
.gcf input{position:absolute;opacity:0}
.gcf span{display:flex;justify-content:space-between;gap:8px;border:2px solid #ecd9b5;padding:10px 12px;cursor:pointer}
.gcf input:checked+span{border-color:#C8322B;background:#fdeceb}
.gcf input:focus-visible+span{outline:3px solid #1d1d1d}
.cnt2{display:flex!important;align-items:center;gap:12px;font-weight:700;margin-top:10px}
.cnt2 button{width:48px;height:48px;border:2px solid #1d1d1d;background:#fff;font-size:22px;border-radius:6px}
.cnt2 output{font-size:22px;min-width:2em;text-align:center}
.gr{background:#fff;border:2px solid #1d1d1d;padding:14px}
.gr svg{width:100%;max-width:320px;display:block;margin:0 auto}
.gt{font-size:18px;text-align:center}.gt b{font-family:"Dela Gothic One",sans-serif;font-weight:400;font-size:40px;color:#C8322B}
.gh{margin:8px 0 0 1.2em;font-size:14px}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.job{border-top-color:#C8322B}.job b{color:#C8322B}
.aisatsu{background:#1d1d1d!important}
.rep{background:#A82822!important}
@media(min-width:760px){.gc{grid-template-columns:1fr 1fr}}
""",
 js="""(function(){let n=2;const o=document.getElementById("gn"),pl=document.getElementById("gpl");
const HOW={yaki:["お店で焼いたものをお渡しします","温め直すときは、フライパンで弱火2分"],nama:["フライパンに油をひいて並べる","水を餃子の半分の高さまで入れ、ふたをして中火5分","水がなくなったらふたを取り、ごま油をたらして焼き色をつける"],reito:["凍ったまま並べる（解凍しない）","熱湯を餃子の半分まで入れ、ふたをして中火6分","水がなくなったら、ごま油で焼き色をつける"]};
function upd(){const c=document.querySelector("input[name=gk]:checked");document.getElementById("gt").textContent=(+c.dataset.p*n).toLocaleString();o.textContent=n;
document.getElementById("gh").innerHTML=HOW[c.value].map(s=>`<li>${s}</li>`).join("");
const k=Math.min(c.value==="reito"?12:n*6,12);pl.innerHTML=Array.from({length:k},(_,i)=>`<use href="#gyoza" x="${20+(i%6)*26}" y="${30+Math.floor(i/6)*20}" width="56" height="28"/>`).join("")}
document.querySelector(".gcf").addEventListener("change",upd);document.getElementById("gm").onclick=()=>{n=Math.max(1,n-1);upd()};document.getElementById("gp").onclick=()=>{n=Math.min(20,n+1);upd()};upd();})();""",
)


from sora_conf import apply_sora
apply_sora(globals(), "chuka")

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 kanban={"title": "まずは、この3つを。", "lead": "毎朝包む餃子と、鍋をふる定番です。",
         "items": [("焼き餃子（6個）", "420円", "毎朝、店で皮から包みます。野菜たっぷりの、名物の餃子です。", PX(1860195, 900, 900), "焼き餃子のイメージ写真"),
                   ("五目チャーハン", "850円", "強火でぱらっと炒めた、スープつきの一皿です。", PX(8584426, 900, 900), "チャーハンのイメージ写真"),
                   ("麻婆豆腐定食", "980円", "山椒は控えめ。辛さは、お好みで調整します。", PX(960856, 900, 900), "麻婆豆腐のイメージ写真")],
         "more": ("#menu", "品書きをすべて見る")},
 story={"title": "焼き餃子は、<br>四口で食べ分けます。", "lead": "焼き目のパリッとした香ばしさから、中のジューシーさまで。",
        "src": PX(7287719, 900, 1100), "alt": "焼き餃子のイメージ写真",
        "steps": [("起", "まずは焼き目から。ごま油の香ばしい香りが、先に広がります。"),
                  ("承", "そのまま一口。野菜の甘みと、肉汁がじゅわっと出てきます。"),
                  ("転", "酢醤油にくぐらせて。さっぱりとした酸味で、味がぐっと引き締まります。"),
                  ("結", "ご飯と一緒に。最後の一個まで、お茶碗の味が続きます。")]},
 anshin={"title": "ご来店の前に", "lead": "お昼のお一人様から、小上がりの宴会まで。",
         "tags": ["予約なしでOK", "小上がりあり（12名様まで）", "宴会のご予約OK", "テイクアウトOK", "お子様連れOK", "現金・電子マネー可"],
         "rows": [("席数", "カウンター6席・テーブル4名様×2卓・小上がり（最大12名様）"), ("個室・貸切", "個室はございません。小上がりは宴会の貸切もご相談ください。"),
                  ("お支払い", "現金・クレジットカード・電子マネー"), ("キャンセル規定", "宴会・オードブルは前日までにお電話でご連絡ください。"),
                  ("予約の締め切り", "前日の18時まで（当日の小上がりは、空きがあればお電話で承ります）")],
         "notes": ["混み合うお昼は、お待ちいただく場合があります。", "餃子のお持ち帰りは、お電話でも承ります。", "お子様連れの方は、小上がりをご案内できます。"]},
 people={"title": "鍋をふるのは、<br>この家族です。", "lead": "夫婦と息子の三人で、毎日の昼ごはんをつくっています。",
         "items": [{"ini": "H", "role": "店主", "name": "ひらの", "stats": [("37", "年", "鍋をふってきた年数"), ("5", "時", "毎朝、餃子を包み始める時刻"), ("3", "人", "夫婦と息子で営むお店")],
                    "quals": ["中華料理店での修業", "食品衛生責任者"], "msg": "毎朝、店で皮から包みます。"}]},
 updates={"title": "最近の、<br>お店のこと。", "lead": "年末の餃子と、冬の一杯のお知らせです。",
          "items": [("12.01", "お知らせ", "年末の餃子・オードブルのご予約を承ります", PX(1860195, 600, 600), "焼き餃子のイメージ写真"),
                    ("11.15", "お店", "店頭に、冷凍餃子の自販機を置きました", PX(8584426, 600, 600), "チャーハンのイメージ写真"),
                    ("11.01", "季節の新メニュー", "冬限定の酸辣湯麺を始めました", PX(960856, 600, 600), "麻婆豆腐のイメージ写真")]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'paper', 'pat': 'fret', 'alt': 'waves', 'dark': 'velvet', 'darkpat': 'fret', 'glow': '#fff1d8', 'op': '.08'}


# =====================================================================
# 店舗固有の差し替え（ここだけ書き換える。上のお手本の中身は削らない）
#   差し替えてよいもの：店名・地域・ジャンル語・マップ/座標・分かっている住所/電話/営業時間
#   差し替えないもの  ：品書き・価格・店主紹介・強み等のサンプル内容（build が「表示例」注記を付ける）
# =====================================================================
G.update(
    area_line="板橋区・蓮根　四川・広東の中華",
    name_small="中華料理・",
    name_big="和唐 西台店",
    title_genre="中華料理・四川・広東",
    description="板橋区・蓮根の中華料理「和唐 西台店」のご案内（営業用サンプル）。四川料理と広東料理、ランチ、コース・飲み放題。",
    share_title="中華料理・和唐 西台店（板橋区・蓮根）",
)
SUBS = [("毎週木曜日です。", "定休日は営業時間の表をご覧ください。最新の営業日はお店にご確認ください。"), ("川口駅から歩いて8分", "板橋区・蓮根にあります"), ("創業四十年の町中華", "四川・広東の中華"), ("中華料理 福龍", "中華料理・和唐 西台店"), ("福龍", "和唐 西台店"), ("川口・本町", "板橋区・蓮根"), ("川口", "板橋区"), ("本町", "蓮根"), ("ひらの", "店主")]
