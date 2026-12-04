"""実店舗デモ：demo-lp/2026-12-04/harmony-hirata-w6t2（お手本 genres/setsubi.py の全コピーから作成）
お手本の構造・全セクション・機能は削らない。書き換えるのは末尾の「店舗固有の差し替え」ブロックだけ。
トップ画像・メニュー写真など：お手本の img/ と同じ枚数・配置が自動でコピーされる（ジャンルに合う画像）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "build-setsubi", "水道・電気・設備", "建築・土木", 30
RESEARCH = ["国民生活センター：水回り修理の高額請求トラブル（広告の安い料金と実際の請求がちがう）", "消費者庁：「水道局指定」をかたる業者への注意喚起", "各市の水道局：指定給水装置工事事業者の一覧（地元業者の確認先）",
            "塗装の調査（build-tosou と共通：訪問販売・見積りの透明性）", "工務店の調査（build-koumuten と共通：対応エリアと施工事例）"]

import json, pathlib
OUT = "demo-lp/2026-12-04/harmony-hirata-w6t2"
TEMPLATE = "setsubi"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".05" numOctaves="2" seed="37"/><feDisplacementMap in="SourceGraphic" scale="1"/></filter>'
 '<symbol id="jaguchi" viewBox="0 0 100 90"><rect x="4" y="10" width="20" height="40" rx="4" fill="#C9D3DA" stroke="#1D3557" stroke-width="2.5"/><path d="M24 22h44q16 0 16 16v10" fill="none" stroke="#1D3557" stroke-width="12" stroke-linecap="round"/><path d="M24 22h44q16 0 16 16v10" fill="none" stroke="#C9D3DA" stroke-width="7" stroke-linecap="round"/>'
 '<rect x="36" y="2" width="22" height="10" rx="3" fill="#E63946" stroke="#1D3557" stroke-width="2"/><path d="M84 56q-6 10 0 14q6-4 0-14" fill="#4FA3D1"/></symbol>'
 '<symbol id="spanner" viewBox="0 0 120 40"><path d="M14 8a14 14 0 1 0 14 22h86v-14H28A14 14 0 0 0 14 8z" fill="#9AA6B2" stroke="#1D3557" stroke-width="2.5"/><path d="M6 14l8 6-8 6" fill="#F1FAEE"/></symbol>'
)

hero = ('<svg class="hero-ill" viewBox="0 0 360 260" role="img" aria-label="蛇口とスパナ、点検に来た車のイメージイラスト"><rect width="360" height="260" fill="#F1FAEE"/><g filter="url(#rough)">'
        '<rect x="0" y="0" width="360" height="120" fill="#DCEAF3"/><use href="#jaguchi" x="60" y="20" width="170" height="150"/><use href="#spanner" x="220" y="118" width="120" height="40"/>'
        '<rect x="70" y="170" width="220" height="56" rx="10" fill="#fff" stroke="#1D3557" stroke-width="3"/><path d="M220 170h50l20 26v30h-70z" fill="#1D3557"/><circle cx="110" cy="230" r="14" fill="#1D3557"/><circle cx="250" cy="230" r="14" fill="#1D3557"/><text x="140" y="204" font-family="Zen Kaku Gothic New,sans-serif" font-size="16" font-weight="900" fill="#E63946" text-anchor="middle">まるやま設備</text></g></svg>')

TR = [("mizumore", "水もれ", "蛇口の根元や、下の配管から水がもれている。", "家の外にある元栓（メーター横）を、時計まわりに閉めてください。", [("パッキンの交換", "8,800円〜"), ("蛇口の交換（部品代別）", "16,500円〜")]),
      ("tsumari", "つまり", "トイレや台所の水が流れにくい。", "何度も流さず、水があふれないよう止めてください。", [("トイレのつまり（軽いもの）", "8,800円〜"), ("排水管の高圧洗浄", "22,000円〜")]),
      ("yu", "お湯が出ない", "給湯器のエラー表示が出ている。", "リモコンのエラー番号をメモして、電源を入れ直してみてください。", [("給湯器の点検", "5,500円"), ("給湯器の交換（本体こみ）", "見積り")]),
      ("denki", "電気", "ブレーカーがよく落ちる・コンセントがこげている。", "こげたコンセントは使わず、そのままにしてください。", [("コンセント・スイッチの交換", "6,600円〜"), ("ブレーカーまわりの点検", "5,500円〜")])]
trb = sec("komari", "komari", h2("いま、どう<br>なっていますか。", "近いものを選ぶと、まずやることと料金の目安が出ます。") +
  '<div class="tr"><div class="trb">' + "".join(f'<button type="button" aria-pressed="{"true" if i==0 else "false"}" data-i="{i}">{n}</button>' for i, (k, n, *_ ) in enumerate(TR)) + '</div>'
  '<div class="trr" aria-live="polite"><p id="trs"></p><div class="trm"><small>まず、これをしてください</small><b id="trm"></b></div><ul id="trl"></ul></div></div>'
  '<p class="note">出張料は津市内3,300円。作業の前に金額をお伝えし、ご了承いただいてから始めます。料金は表示例です。</p>')

C = dict(main="#1D3557", main2="#26446b", paper="#F1FAEE", wood="#DCEAF3", acc="#E63946", ink="#152639", gold="#4FA3D1", line="#d3dfe6", on="#F1FAEE", sub="#56636f")
G = dict(
 place=place, title_genre="水道修理・電気工事・給湯器", description="津市の水道・電気の修理「まるやま設備」。作業の前に金額をお伝えします。年中無休・夜7時まで受付。",
 fonts_href="https://fonts.googleapis.com/css2?family=Zen+Kaku+Gothic+New:wght@400;500;700;900&display=swap",
 font_head='"Zen Kaku Gothic New",sans-serif', font_body='"Zen Kaku Gothic New",sans-serif', name_weight=900, colors=C, radius="10px", rv_menu=True,
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs=defs, area_line="津市・鈴鹿市・松阪市　水道と電気の町の修理屋", name_small="水道・電気の修理", name_big="まるやま設備",
 catch="作業の前に、<br>金額をお伝えします。", hero=hero, btn2=("#komari", "困りごとを選ぶ"), fixed2=("#komari", "困りごと"),
 nav=[("#komari", "困りごと", "first"), ("#menu", "料金", "bag"), ("#first", "流れ", "talk"), ("#access", "エリア", "pin")],
 share_title="まるやま設備（津市）", schema="Plumber",
 sections=[
  scene("こんな工事も、<br>しています。", "", [("水まわり", "蛇口・トイレ<br>台所・お風呂", "#komari", ICONS["house"]), ("給湯器", "点検と<br>交換", "#komari", ICONS["first"]), ("電気", "コンセント<br>照明・換気扇", "#komari", ICONS["talk"]), ("リフォーム", "トイレや<br>洗面台の入れかえ", "#menu", ICONS["menu"])], style="tile"),
  trb,
  price_table("料金の目安", "すべて税込です。部品代は別にかかります。", [
    ("基本", [("出張料（津市内）", "", "3,300円"), ("お見積り", "", "無料"), ("夜間（19時以降）", "", "＋5,500円")]),
    ("入れかえ工事", [("トイレの入れかえ（本体こみ）", "半日", "165,000円〜"), ("洗面台の入れかえ（本体こみ）", "半日", "110,000円〜")])],
    note="指定給水装置工事事業者の番号・電気工事業の登録番号は、ご契約後に記入します。"),
  flow("first", "修理の流れ", "", None, "",
       [("お電話", "どこが、どうなっているかを教えてください。"), ("おうかがい", "到着の時間をお伝えして、うかがいます。"), ("見て、お見積り", "原因と直し方、金額をお伝えします。ここでお断りいただいても出張料だけです。"), ("作業", "ご了承いただいてから始めます。"), ("確認とお支払い", "水を流したり電気をつけたりして、一緒に確かめます。")]),
  work("直し方を、<br>説明してから。", '<svg viewBox="0 0 340 200" role="img" aria-label="工具箱と配管のイメージイラスト"><rect width="340" height="200" fill="#DCEAF3"/><g filter="url(#rough)"><path d="M20 60h120v80h60" fill="none" stroke="#1D3557" stroke-width="16" stroke-linejoin="round"/><path d="M20 60h120v80h60" fill="none" stroke="#C9D3DA" stroke-width="10" stroke-linejoin="round"/>'
       '<rect x="210" y="110" width="110" height="60" rx="6" fill="#E63946" stroke="#1D3557" stroke-width="2.5"/><path d="M240 110v-14h50v14" fill="none" stroke="#1D3557" stroke-width="5"/><use href="#spanner" x="60" y="150" width="120" height="40"/></g></svg>',
       [("原因", "何が原因かを、見せながらお話しします。"), ("選べる", "直す・取りかえる、の両方の金額をお出しします。"), ("片付け", "作業のあとは、床まで拭いて帰ります。")]),
  greeting("ごあいさつ", ["水や電気のトラブルは、あわてるものです。", "電話では、まず止め方をお伝えします。", "うかがったら、作業の前に金額をお伝えします。", "町の修理屋として、気軽に呼んでください。"], "代表", "丸山 浩二", None, vertical=False),
  space("事務所と車", '<svg viewBox="0 0 340 200" role="img" aria-label="事務所と作業車の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#1D3557" stroke-width="2"><rect x="8" y="8" width="324" height="170" rx="10"/><rect x="24" y="24" width="140" height="70" fill="#DCEAF3"/><rect x="190" y="24" width="56" height="130" rx="8"/><rect x="260" y="24" width="56" height="130" rx="8"/><path d="M60 178v-12h60v12" stroke="#E63946"/></g>'
        '<g font-family="Zen Kaku Gothic New,sans-serif" font-size="12" fill="#152639"><text x="94" y="64" text-anchor="middle">事務所・部品庫</text><text x="218" y="94" text-anchor="middle">作業車</text><text x="288" y="94" text-anchor="middle">作業車</text><text x="90" y="158" fill="#E63946" text-anchor="middle">入口</text></g></svg>',
        [("作業車", "2台。よく使う部品は積んでいます。"), ("部品庫", "パッキンなどは、その日に交換できます。"), ("来店", "部品だけのご相談も、事務所でどうぞ。")]),
  review(place, ["先に金額", "夜も電話に出る", "直し方の説明"]),
  reserve("点検・お見積りの予約", "急ぎでない工事は、日にちと時間を選んでください。急ぎの時はお電話を。", mode="menu", menus=["水まわりの点検", "給湯器", "電気", "入れかえ工事"], line_text="こわれたところの写真を送っていただければ、目安の金額をお返事します。"),
  news([("12月01日", "冬は給湯器の故障がふえます。気になる音は早めにご相談を。"), ("11月15日", "寒い朝の水道管の凍結にご注意ください。"), ("11月01日", "LINEでの写真相談を始めました。")], "臨時休業日"),
  faq([("作業の前に料金はわかりますか？", "はい。見てから金額をお伝えし、ご了承いただいてから作業します。"), ("見積りだけで断ってもいいですか？", "大丈夫です。出張料だけいただきます。"), ("夜や日曜日も来てもらえますか？", "19時までは通常料金です。それ以降はご相談ください。"),
       ("賃貸の部屋でも頼めますか？", "管理会社か大家さんに先に連絡をお願いします。"), ("カードや電子マネーは使えますか？", None), ("どこまで来てもらえますか？", None)]),
  access(place, "所在地：埼玉県川口市芝樋ノ爪１丁目１６−３０（Googleマップで道順を確認できます）", "%E5%9F%BC%E7%8E%89%E7%9C%8C%E5%B7%9D%E5%8F%A3%E5%B8%82%E8%8A%9D%E6%A8%8B%E3%83%8E%E7%88%AA%EF%BC%91%E4%B8%81%E7%9B%AE%EF%BC%91%EF%BC%96%E2%88%92%EF%BC%93%EF%BC%90%20%E3%83%8F%E3%83%BC%E3%83%A2%E3%83%8B%E3%83%BC%E3%83%92%E3%83%A9%E3%82%BF%20%28%E6%9C%89%29%E5%B9%B3%E7%94%B0%E5%95%86%E4%BC%9A", title="受付時間・対応エリア"),
 ],
 css="""
.fv{background:#F1FAEE;color:#152639}
.fv .area,.fv .catch{color:#152639}
.fv h1 .nm{font-size:clamp(48px,15vw,116px);color:#1D3557;white-space:nowrap}
.fv .status{background:#fff;border-color:#d3dfe6}.fv .btn.line{color:#152639;border-color:#152639}.fv .cap{color:#56636f}
.tile a{background:#fff;border:2px solid #DCEAF3}
.komari{background:#1D3557;color:#F1FAEE}.komari h2,.komari .lead{color:#F1FAEE}
.trb{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:18px}
.trb button{min-height:56px;border:2px solid #F1FAEE;background:transparent;color:#F1FAEE;border-radius:10px;font:inherit;font-weight:900;font-size:17px;cursor:pointer}
.trb button[aria-pressed="true"]{background:#E63946;border-color:#E63946}
.trr{background:#F1FAEE;color:#152639;border-radius:12px;padding:16px;margin-top:12px}
.trr>p{margin:0 0 10px}
.trm{background:#fff;border-left:6px solid #E63946;padding:10px 12px;border-radius:6px}
.trm small{display:block;color:#E63946;font-weight:700}.trm b{line-height:1.6}
.trr ul{list-style:none;padding:0;margin:10px 0 0}
.trr li{display:flex;justify-content:space-between;gap:10px;padding:8px 0;border-bottom:1px dashed #d3dfe6}.trr li b{color:#1D3557;white-space:nowrap}
.komari .note{color:#c4d0dc}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.menu{background:#DCEAF3}
.job{border-top-color:#E63946}.job b{color:#1D3557}
""",
 js="""(function(){const T=%s;const bs=[...document.querySelectorAll(".trb button")];function s(b){const t=T[+b.dataset.i];bs.forEach(x=>x.setAttribute("aria-pressed",x===b));
document.getElementById("trs").textContent=t[0];document.getElementById("trm").textContent=t[1];document.getElementById("trl").innerHTML=t[2].map(r=>`<li><span>${r[0]}</span><b>${r[1]}</b></li>`).join("")}
bs.forEach(b=>b.onclick=()=>s(b));s(bs[0]);})();""" % str([[s, m, [list(r) for r in rows]] for _, _, s, m, rows in TR]).replace("'", '"'),
)

from sora_conf import apply_sora
apply_sora(globals(), "setsubi")

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 aki={"title": "今日・明日の<br>空き状況", "lead": "水もれや停電は、なるべく早くうかがいます。空きのある時間を○で示しています。",
      "times": ["8:00", "10:00", "13:00", "15:00", "17:00", "19:00"]},
 slider={"title": "施工の様子", "lead": "修理や入れかえの作業写真です。横にスワイプできます。",
         "items": [(PX(5534767, 800, 1000), "手袋とレンチで作業するイメージ写真", "水栓まわりの作業"), (PX(14953886, 800, 1000), "給水ホースと図面のイメージ写真", "給水ホースの点検"),
                   (PX(7532498, 800, 1000), "工具のイメージ写真", "蛇口パッキンの交換"), (PX(36688918, 800, 1000), "作業現場のイメージ写真", "給湯器の点検と交換")]},
 fee={"title": "料金の<br>追加と、お願い", "lead": "見積もりの金額に、以下の追加が加わることがあります。",
      "rows": [("出張料（津市外）", "1,100円〜"), ("夜間（19時以降）", "＋5,500円"), ("日曜・祝日", "＋3,300円"), ("部品代（実費）", "見積もりに含めて表示")],
      "notes": ["作業の前に、追加料金があるかどうかをお伝えします。", "見積もりの後に追加作業が必要な時は、確認をいただいてから始めます。", "部品の在庫がない時は、取りよせの日数をお伝えします。"]},
 anshin={"title": "ご依頼の前に", "lead": "急な水漏れや停電でも、まずお電話ください。",
         "tags": ["作業前に金額をお伝え", "見積もりは無料", "当日対応OK（空きがあれば）", "賃貸のお部屋もOK", "夜間の相談OK", "クレジットカード可"],
         "rows": [("ご依頼", "お電話で状況を伺い、伺う日時を決めます"), ("見積もり", "現場を見てから、その場でお伝えできる内容は即日お出しします"), ("対応エリア", "津市・鈴鹿市・松阪市ほか三重県中央部"), ("お支払い", "現金・クレジットカード・銀行振込"), ("お立ち会い", "大家さんや管理会社への連絡も、ご相談できます")],
         "notes": ["作業の前に、どこを直すかを写真でお見せします。", "見積もりの金額は、作業の前にご確認いただきます。"]},
 updates={"title": "施工事例と、<br>お知らせ。", "lead": "直した場所や、お知らせを載せています。",
          "items": [("12.01", "施工事例", "キッチンの水栓を、入れかえました", PX(5534767, 600, 600), "キッチンの水栓のイメージ写真"),
                    ("11.20", "施工事例", "賃貸アパートの給水ホースを点検しました", PX(14953886, 600, 600), "給水ホースと図面のイメージ写真"),
                    ("11.05", "お知らせ", "年末は12月29日まで受け付けています", PX(7532498, 600, 600), "工具のイメージ写真")]},
 people={"title": "担当するのは、<br>この人です。", "lead": "修理の経験を、数字でお伝えします。",
         "items": [{"ini": "マ", "role": "代表・電気工事士", "name": "まるやま", "stats": [("20", "年", "設備の仕事"), ("5000", "件", "修理・点検の対応"), ("2", "種", "取得した国家資格")],
                    "quals": ["第一種電気工事士"], "msg": "直し方を説明してから、作業を始めます。"}]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'paper', 'pat': 'blueprint', 'alt': 'grid', 'dark': 'velvet', 'darkpat': 'blueprint', 'glow': '#ffffff', 'op': '.10'}


# =====================================================================
# 店舗固有の差し替え（ここだけ書き換える。上のお手本の中身は削らない）
#   差し替えてよいもの：店名・地域・ジャンル語・マップ/座標・分かっている住所/電話/営業時間
#   差し替えないもの  ：品書き・価格・店主紹介・強み等のサンプル内容（build が「表示例」注記を付ける）
# =====================================================================
G.update(
    area_line="埼玉県川口市　水道・電気・設備",      # FVの小さな地域行
    name_small="",                          # 店名を2行にする時の上の行（不要なら "" ）
    name_big="ハーモニーヒラタ (有)平田商会",                      # 店名（一番目立たせる）
    title_genre="設備・住宅関連",
    description="埼玉県川口市の設備・住宅関連「ハーモニーヒラタ (有)平田商会」のご案内（営業用サンプル）。",
    share_title="ハーモニーヒラタ (有)平田商会（設備・住宅関連）",
)
# お手本の架空店舗の言葉 → この店の言葉（HTML全体を置換。長い語を先に）。名前・地域は build が自動でも置換する
SUBS = []
