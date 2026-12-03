"""建築・土木／土木・解体のお手本。架空店舗「大森解体工業」"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "build-kaitai", "土木・解体", "建築・土木", 50
RESEARCH = ["国土交通省：空き家の除却への補助（市町村ごとの解体補助金）", "環境省：建設リサイクル法（80㎡以上の解体は届出）", "国民生活センター：解体工事の追加請求トラブル（地中埋設物）",
            "塗装の調査（build-tosou と共通：見積りの透明性・近隣あいさつ）", "不動産の調査（fudosan-baibai と共通：相続した空き家）"]

place = {
 "name": "大森解体工業", "name_kana": "おおもりかいたいこうぎょう", "category": "解体業", "genre": "建築・土木/解体",
 "address": "福島県郡山市富田町0-0-0（テスト用の架空店舗）", "area": "郡山市",
 "phone": "024-000-0000", "phone_digits": "0240000000",
 "hours": [{"day": d, "text": "定休日" if d == "日" else "8:00〜17:30"} for d in "月火水木金土日"],
 "closed_days": "日曜日・祝日", "rating": 4.6, "review_count": 28,
 "review_points": ["見積書に追加費用が出る場合が書いてあったという声", "ご近所へのあいさつと掃除がていねいだったという声", "補助金の申請の相談にのってくれたという声"],
 "price_level": None, "website": None,
 "google_maps_url": "https://www.google.com/maps/search/?api=1&query=%E9%83%A1%E5%B1%B1%E9%A7%85",
 "business_status": "OPERATIONAL", "sources": ["test_fixture"], "notes": "お手本用の架空店舗。店名・住所・電話・価格はすべて架空",
}

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".05" numOctaves="2" seed="43"/><feDisplacementMap in="SourceGraphic" scale="1.4"/></filter>'
 '<symbol id="juki" viewBox="0 0 220 150"><rect x="20" y="110" width="130" height="30" rx="15" fill="#2A2A2A"/>' + "".join(f'<circle cx="{x}" cy="125" r="9" fill="#777"/>' for x in (38, 66, 94, 122)) +
 '<rect x="40" y="66" width="90" height="46" rx="6" fill="#F2B705" stroke="#2A2A2A" stroke-width="3"/><rect x="92" y="40" width="40" height="40" rx="4" fill="#F2B705" stroke="#2A2A2A" stroke-width="3"/><rect x="100" y="48" width="24" height="20" fill="#CFE3EE"/>'
 '<path d="M130 70L180 20l26 40" fill="none" stroke="#F2B705" stroke-width="12" stroke-linejoin="round"/><path d="M130 70L180 20l26 40" fill="none" stroke="#2A2A2A" stroke-width="2"/><path d="M196 56l26 6-6 26-24-4z" fill="#555" stroke="#2A2A2A" stroke-width="2"/></symbol>'
 '<symbol id="cone" viewBox="0 0 40 60"><path d="M20 4l14 48H6z" fill="#E4572E" stroke="#2A2A2A" stroke-width="2"/><path d="M12 30h16M10 40h20" stroke="#fff" stroke-width="4"/><rect x="2" y="50" width="36" height="8" fill="#2A2A2A"/></symbol>'
)

hero = ('<svg class="hero-ill" viewBox="0 0 360 260" role="img" aria-label="重機で古い家を解体している現場のイメージイラスト"><rect width="360" height="260" fill="#E9E4D8"/><g filter="url(#rough)">'
        '<path d="M200 220v-80l50-40 50 40v80" fill="#C9B79C" stroke="#2A2A2A" stroke-width="3"/><path d="M210 150l20 10M240 130l14 30M270 150l10 20" stroke="#2A2A2A" stroke-width="2"/>'
        '<use href="#juki" x="10" y="80" width="230" height="157"/>' + "".join(f'<use href="#cone" x="{x}" y="200" width="24" height="36"/>' for x in (300, 330)) +
        '<path d="M0 236h360" stroke="#2A2A2A" stroke-width="4"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#C9C1B0" opacity=".7"/>' for x, y, r in [(260, 110, 14), (284, 92, 10), (300, 120, 8)]) + '</g></svg>')

KZ = [("moku", "木造", 35000), ("tekkotsu", "鉄骨造", 45000), ("rc", "鉄筋コンクリート造", 60000)]
sim = sec("gaisan", "gaisan", h2("広さとつくりで、<br>費用の目安を出します。", "建物の延べ床面積と、つくりを選んでください。") +
  '<div class="ks"><label><span>延べ床面積</span><span class="ksv"><b id="ksn">30</b>坪</span></label><input type="range" id="ksr" min="10" max="80" step="1" value="30" aria-label="延べ床面積（坪）">'
  '<div class="kst">' + "".join(f'<label><input type="radio" name="kst" value="{p}"{" checked" if i==0 else ""}><span>{n}</span></label>' for i, (k, n, p) in enumerate(KZ)) + '</div>'
  '<p class="ksr2" aria-live="polite">解体費の目安<b id="ksp"></b></p></div>'
  '<p class="note">建物本体の解体と、がれきの処分をふくめた例です（税込）。庭木・ブロック塀・地中から出てきたものは別にお見積りします。市町村の補助金が使える場合があります。</p>')

C = dict(main="#2A2A2A", main2="#393939", paper="#F6F3EC", wood="#E9E4D8", acc="#E4572E", ink="#222", gold="#F2B705", line="#dcd6c8", on="#F6F3EC", sub="#625d55")
G = dict(
 place=place, title_genre="解体工事・土木工事", description="郡山市の解体工事「大森解体工業」。空き家の解体、ブロック塀の撤去、整地まで。追加費用が出る場合も、見積りの時にお伝えします。",
 fonts_href="https://fonts.googleapis.com/css2?family=Zen+Kaku+Gothic+New:wght@400;500;700;900&display=swap",
 font_head='"Zen Kaku Gothic New",sans-serif', font_body='"Zen Kaku Gothic New",sans-serif', name_weight=900, colors=C, radius="4px", rv_menu=True,
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs=defs, area_line="郡山市・須賀川市・本宮市　解体工事業 登録", name_small="解体・土木", name_big="大森解体工業",
 catch="追加でかかるかもしれない費用も、<br>見積りの時にお伝えします。", hero=hero, btn2=("#gaisan", "費用の目安を出す"), fixed2=("#reserve", "現地調査"),
 nav=[("#gaisan", "目安", "bag"), ("#menu", "料金", "menu"), ("#first", "流れ", "first"), ("#access", "エリア", "pin")],
 share_title="大森解体工業（郡山）", schema="HomeAndConstructionBusiness",
 sections=[
  scene("こんなご相談が、<br>多いです。", "", [("空き家", "相続した家を<br>こわしたい", "#gaisan", ICONS["house"]), ("建てかえ", "新しく建てる<br>前の解体", "#first", ICONS["cal"]), ("ブロック塀", "古い塀を<br>撤去したい", "#menu", ICONS["first"]), ("整地", "更地にして<br>売りたい", "#menu", ICONS["pin"])], style="tile"),
  sim,
  price_table("料金の目安", "すべて税込です。", [
    ("解体", [("木造の家（30坪）", "7〜10日", "115万円〜"), ("物置・車庫", "1日", "5.5万円〜"), ("ブロック塀（1m）", "", "8,800円〜")]),
    ("そのほか", [("家の中に残った物の処分", "", "見積り"), ("整地（砕石しき）", "1㎡", "1,650円〜"), ("現地調査・お見積り", "", "無料")])],
    note="解体工事業の登録番号・産業廃棄物収集運搬業の許可番号は、ご契約後に記入します。"),
  flow("first", "解体の流れ", "", None, "",
       [("現地調査", "建物と、道路の広さ、まわりの家との間を見ます。"), ("お見積り", "追加になるかもしれない費用も、先に書いてお渡しします。"), ("届出・あいさつ", "必要な届出をして、ご近所へあいさつにうかがいます。"), ("解体", "ほこりが出ないよう水をまきながら進めます。"), ("整地とお引き渡し", "更地にして、一緒に確かめます。")]),
  work("ご近所への<br>気くばりも、仕事です。", '<svg viewBox="0 0 340 200" role="img" aria-label="養生シートと散水のイメージイラスト"><rect width="340" height="200" fill="#E9E4D8"/><g filter="url(#rough)"><rect x="40" y="30" width="180" height="140" fill="#fff" stroke="#2A2A2A" stroke-width="3"/>' + "".join(f'<path d="M{40+i*30} 30v140" stroke="#ccc"/>' for i in range(1, 6)) +
       '<path d="M260 160q0-60 40-90" stroke="#3A7CA5" stroke-width="5" fill="none"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="#3A7CA5"/>' for x, y in [(290, 60), (300, 50), (280, 52), (310, 62)]) + '<use href="#cone" x="236" y="140" width="30" height="40"/><path d="M20 172h300" stroke="#2A2A2A" stroke-width="3"/></g></svg>',
       [("おおう", "防音・防じんのシートで、まわりをおおいます。"), ("水をまく", "ほこりが立たないよう、水をまきながら進めます。"), ("掃除", "毎日の終わりに、道路を掃除します。")]),
  greeting("ごあいさつ", ["家をこわすのは、さびしいものです。", "思い出のある家だからこそ、", "最後までていねいに片付けます。", "補助金のことも、気軽に聞いてください。"], "代表", "大森 剛志", None, vertical=False),
  space("事務所と重機置き場", '<svg viewBox="0 0 340 200" role="img" aria-label="事務所と重機置き場の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#2A2A2A" stroke-width="2"><rect x="8" y="8" width="324" height="170"/><rect x="24" y="24" width="100" height="60" fill="#E9E4D8"/><rect x="150" y="24" width="166" height="136" fill="#F6F3EC"/><path d="M50 178v-12h50v12" stroke="#E4572E"/></g>'
        '<use href="#juki" x="170" y="50" width="130" height="90"/><g font-family="Zen Kaku Gothic New,sans-serif" font-size="12" fill="#222"><text x="74" y="58" text-anchor="middle">事務所</text><text x="233" y="152" text-anchor="middle">重機置き場</text><text x="75" y="158" fill="#E4572E" text-anchor="middle">入口</text></g></svg>',
        [("重機", "せまい道でも入れる、小さい重機もあります。"), ("事務所", "打ち合わせは事務所でも、ご自宅でも。"), ("駐車場", "事務所の前に停められます。")]),
  review(place, ["追加費用の説明", "ご近所への気くばり", "補助金の相談"]),
  reserve("現地調査の予約", "日にち・ご用件・時間を選ぶだけ。調査とお見積りは無料です。", mode="menu", menus=["家の解体", "ブロック塀", "物置・車庫", "整地"], line_text="建物の写真を送っていただければ、まずはLINEで目安をお伝えします。"),
  news([("12月01日", "年内の着工は、12月15日までのご契約分です。"), ("11月15日", "郡山市の空き家解体の補助金について、ご相談を受け付けています。"), ("11月01日", "小型の重機を入れました。せまい道の現場も対応できます。")], "定休日（日曜・祝日）"),
  faq([("見積りのあとで、費用が増えることはありますか？", "地中から古い基礎などが出てきた場合です。その時は、作業の前にご相談します。"), ("家の中に物が残っていても大丈夫ですか？", "大丈夫です。処分を別にお見積りします。"), ("補助金は使えますか？", "市町村によってあります。申請の前にご相談ください。"),
       ("立ち会いは必要ですか？", None), ("工事の届出は、だれがしますか？", None), ("どこまで来てもらえますか？", None)]),
  access(place, "郡山市・須賀川市・本宮市にうかがいます", "%E9%83%A1%E5%B1%B1%E9%A7%85", title="受付時間・対応エリア"),
 ],
 css="""
.fv{background:#F2B705;color:#222}
.fv .area,.fv .catch{color:#222}
.fv h1 .nm{font-weight:900;font-size:clamp(40px,12.5vw,96px);letter-spacing:.02em;color:#2A2A2A;white-space:nowrap}
.fv .status{background:#fff;border-color:#2A2A2A}.fv .btn.line{color:#222;border-color:#222}.fv .cap{color:#3d3a30}
.fv .btn.acc{background:#2A2A2A;color:#fff}
.tile a{background:#fff;border:2px solid #2A2A2A}
.gaisan{background:#2A2A2A;color:#F6F3EC}.gaisan h2,.gaisan .lead{color:#F6F3EC}
.ks{background:#F6F3EC;color:#222;padding:18px;margin-top:18px;border-top:8px solid #F2B705}
.ks>label{display:flex;justify-content:space-between;align-items:baseline;font-weight:700}
.ksv b{font-size:44px;font-weight:900;color:#E4572E}
#ksr{width:100%;height:36px;accent-color:#E4572E}
.kst{display:grid;gap:8px;margin-top:10px}
.kst input{position:absolute;opacity:0}
.kst span{display:flex;align-items:center;min-height:52px;padding:0 14px;border:2px solid #2A2A2A;font-weight:700;cursor:pointer}
.kst input:checked+span{background:#2A2A2A;color:#F2B705}
.kst input:focus-visible+span{outline:3px solid #E4572E}
.ksr2{display:flex;justify-content:space-between;align-items:baseline;flex-wrap:wrap;margin:14px 0 0;font-weight:700}
.ksr2 b{font-size:32px;font-weight:900;color:#E4572E}
.gaisan .note{color:#cfc9bd}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.menu{background:#E9E4D8}
.job{border-top-color:#F2B705}.job b{color:#E4572E}
""",
 js="""(function(){const r=document.getElementById("ksr");function u(){const t=+r.value,p=+document.querySelector(".kst input:checked").value,
lo=Math.round(t*p*1.1/10000),hi=Math.round(t*p*1.1*1.3/10000);document.getElementById("ksn").textContent=t;document.getElementById("ksp").textContent=`${lo}〜${hi}万円`}
r.oninput=u;document.querySelectorAll(".kst input").forEach(i=>i.onchange=u);u();})();""",
)

from sora_conf import apply_sora
apply_sora(globals(), "kaitai")

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 kanban={"title": "得意な工事は、<br>3つあります。", "lead": "近所への配慮と、重機の安全な扱いを、いちばん大事にしています。", "tag": "得意な工事",
         "items": [("解体前の、建物の確認", "", "壊す前に、構造や傷み具合を現地で確認します。", PX(8820187, 900, 900), "骨組みを組む職人のイメージ写真"),
                   ("ブロック塀の撤去", "", "倒れないように、一段ずつ外して運び出します。", PX(11555191, 900, 900), "更地のイメージ写真"),
                   ("跡地の整地と確認", "", "解体のあとは整地して、土地の状態を一緒に確認します。", PX(36688918, 900, 900), "庭の小道のイメージ写真")],
         "more": ("#menu", "工事の内容と流れを見る")},
 story={"title": "解体の順番", "lead": "工事の日までに、いくつかの手続きがあります。順番に並べました。",
        "src": PX(8830259, 900, 1100), "alt": "建物の外観のイメージ写真",
        "steps": [("現地調査", "建物の状態と、道路やお隣との距離を見ます。"), ("契約と届出", "見積もりに納得していただいてから、解体の届出を出します。"), ("近隣へのご挨拶", "工事の前に、お隣や近所の方へお伺いします。"), ("解体工事", "養生をして、内装から順に外します。"), ("処理票のお渡し", "廃棄物の処理票の写しをお渡しします。整地をご確認いただいて完了です。")]},
 slider={"title": "施工事例", "lead": "解体の前後の写真です。横にスワイプできます。",
         "items": [(PX(8830259, 800, 1000), "建物の外観のイメージ写真", "解体前の建物の確認"), (PX(11555191, 800, 1000), "更地のイメージ写真", "住宅の解体（整地後）"),
                   (PX(8820187, 800, 1000), "骨組みを組む職人のイメージ写真", "建物の構造の確認"), (PX(36688918, 800, 1000), "庭の小道のイメージ写真", "跡地の敷地の様子")]},
 fee={"title": "見積もりの<br>内訳", "lead": "費用は、項目ごとに分けてお出しします。「一式」だけの表示はしていません。",
      "rows": [("本体の解体工事", "建物の構造と広さで決まります"), ("仮設工事（養生・仮囲い）", "見積もりに明記します"), ("廃棄物の運搬・処分", "処理した分だけ実費"), ("重機の回送", "現場の広さで変わります"), ("届出の代行", "見積もりに含めます")],
      "notes": ["追加の工事が出た時は、作業の前にご相談します。", "お支払いは、着工時と完了時の2回に分けられます。"]},
 anshin={"title": "ご相談の前に", "lead": "解体は、近所の方への気づかいから始まります。",
         "tags": ["現地調査は無料", "見積もりは無料", "近所へのご挨拶を代行", "産業廃棄物の処理票あり", "駐車場あり", "分割払い相談OK"],
         "rows": [("相談", "お電話で日にちを決めて、現地を見にうかがいます"), ("見積もり", "現地調査のあと、1週間ほどでお出しします"), ("対応エリア", "郡山市・須賀川市・本宮市ほか中通り地域"), ("お支払い", "着工時と完了時の2回に分けて、現金・銀行振込"), ("立ち会い", "ご本人の立ち会いは、基本的に現地調査の時だけで大丈夫です")],
         "notes": ["工事の日は、近所の方へ事前にご挨拶にうかがいます。", "庭木や残すものは、作業の前に一緒に確認します。"]},
 updates={"title": "施工事例と、<br>お知らせ。", "lead": "解体した跡地や、お知らせを載せています。",
          "items": [("12.01", "施工事例", "空き家を解体して、跡地を更地にしました", PX(11555191, 600, 600), "更地のイメージ写真"),
                    ("11.20", "施工事例", "解体前に、建物の構造を確認しました", PX(8820187, 600, 600), "骨組みを組む職人のイメージ写真"),
                    ("11.05", "お知らせ", "年末の現地調査は12月25日まで受け付けています", PX(36688918, 600, 600), "庭の小道のイメージ写真")]},
 people={"title": "担当するのは、<br>この人です。", "lead": "解体の経験を、数字でお伝えします。",
         "items": [{"ini": "オ", "role": "代表", "name": "おおもり", "stats": [("18", "年", "解体の経験"), ("400", "件", "解体工事の施工"), ("15", "年", "近所への挨拶の経験")],
                    "quals": ["解体工事施工技士"], "msg": "近所の方への一言を、いちばん大事にしています。"}]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'concrete', 'pat': 'grid', 'alt': 'none', 'dark': 'concrete', 'darkpat': 'grid', 'glow': '#ffffff', 'op': '.07'}
