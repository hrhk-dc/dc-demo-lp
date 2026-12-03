"""建築・土木／外構・造園のお手本。架空店舗「みどりの庭 植松」"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "build-gaikou", "外構・造園", "建築・土木", 40
RESEARCH = ["外構・エクステリア業者のサイト構成（施工事例をビフォーアフターで見せる）", "造園業者の年間お手入れプラン（剪定・草刈り・消毒の季節）", "塗装の調査（build-tosou と共通：訪問販売・見積りの透明性）",
            "工務店の調査（build-koumuten と共通：施工事例の絞り込み・対応エリア）", "国民生活センター：庭木の剪定・草むしりの訪問業者トラブル"]

place = {
 "name": "みどりの庭 植松", "name_kana": "みどりのにわ うえまつ", "category": "造園業", "genre": "建築・土木/外構・造園",
 "address": "岐阜県岐阜市長良0-0-0（テスト用の架空店舗）", "area": "岐阜市",
 "phone": "058-000-0000", "phone_digits": "0580000000",
 "hours": [{"day": d, "text": "定休日" if d == "日" else "8:00〜17:00"} for d in "月火水木金土日"],
 "closed_days": "日曜日・雨の日は電話受付のみ", "rating": 4.8, "review_count": 39,
 "review_points": ["手入れが楽な庭を提案してくれたという声", "剪定のあとの片付けがきれいだったという声", "年間の手入れを決まった時期に来てくれるという声"],
 "price_level": None, "website": None,
 "google_maps_url": "https://www.google.com/maps/search/?api=1&query=%E9%95%B7%E8%89%AF%E5%B7%9D",
 "business_status": "OPERATIONAL", "sources": ["test_fixture"], "notes": "お手本用の架空店舗。店名・住所・電話・価格はすべて架空",
}

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".05" numOctaves="2" seed="41"/><feDisplacementMap in="SourceGraphic" scale="1.3"/></filter>'
 '<symbol id="matsu" viewBox="0 0 120 120"><path d="M60 118q-6-40 10-70" stroke="#5B3A22" stroke-width="8" fill="none"/>'
 + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.5}" fill="#2F6B3B" stroke="#1F3A24" stroke-width="2"/>' for x, y, r in [(70, 30, 30), (36, 56, 24), (90, 66, 22)]) + '</symbol>'
 '<symbol id="fence" viewBox="0 0 200 60">' + "".join(f'<rect x="{x}" y="4" width="14" height="54" fill="#C8A57A" stroke="#1F3A24" stroke-width="1.5"/>' for x in range(4, 196, 20)) + '<path d="M0 20h200M0 44h200" stroke="#1F3A24" stroke-width="2"/></symbol>'
 '<symbol id="hasami" viewBox="0 0 80 40"><path d="M4 30l40-14M4 10l40 14" stroke="#9AA3A8" stroke-width="5" stroke-linecap="round"/><path d="M44 20h32" stroke="#5B3A22" stroke-width="8" stroke-linecap="round"/></symbol>'
)

hero = ('<svg class="hero-ill" viewBox="0 0 360 260" role="img" aria-label="松の木と板塀、芝生の庭のイメージイラスト"><rect width="360" height="260" fill="#EEF2E2"/><g filter="url(#rough)">'
        '<path d="M0 190q180-30 360 0v70H0z" fill="#9CBF6F"/><use href="#fence" x="0" y="130" width="200" height="60"/>'
        '<use href="#matsu" x="150" y="40" width="170" height="170"/>' + "".join(f'<circle cx="{x}" cy="226" r="10" fill="#C8BFA8" stroke="#1F3A24" stroke-width="1.5"/>' for x in (60, 100, 140, 180, 220)) +
        '<use href="#hasami" x="30" y="60" width="80" height="40"/></g></svg>')

KJ = [("chusha", "駐車場の土間コンクリート（1台）", 220000), ("fence", "目かくしフェンス（10m）", 330000), ("bousou", "防草シート＋砂利（20㎡）", 110000),
      ("shiba", "芝張り（20㎡）", 88000), ("ue", "シンボルツリーの植え付け（1本）", 55000), ("teire", "年間お手入れ（剪定2回・消毒）", 66000)]
plan = sec("plan2", "plan", h2("やりたいことに、<br>印をつけてください。", "工事の組み合わせで、おおよその金額が出ます。") +
  '<div class="pl"><ul class="pll">' + "".join(f'<li><label><input type="checkbox" value="{p}"{" checked" if i in (0, 2) else ""}><span>{n}</span><b>{p//10000}万円〜</b></label></li>' for i, (k, n, p) in enumerate(KJ)) + '</ul>'
  '<p class="plt" aria-live="polite">合計の目安<b id="plt"></b></p></div>'
  '<p class="note">一般的な広さで計算した例です。土の状態や高低差で変わるので、庭を見てからお見積りします。</p>')

C = dict(main="#1F3A24", main2="#2b4a31", paper="#F7F5EC", wood="#EEF2E2", acc="#B5652D", ink="#1c2a1e", gold="#C8A57A", line="#dcdcc8", on="#F7F5EC", sub="#5b6657")
G = dict(
 place=place, title_genre="外構工事・造園・庭の手入れ", description="岐阜市の外構・造園「みどりの庭 植松」。駐車場やフェンスの工事から、松の剪定、年間のお手入れまで。",
 fonts_href="https://fonts.googleapis.com/css2?family=Zen+Antique+Soft&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap",
 font_head='"Zen Antique Soft",serif', font_body='"Zen Kaku Gothic New",sans-serif', name_weight=400, colors=C, radius="8px", rv_menu=True,
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs=defs, area_line="岐阜市・各務原市・関市　一級造園施工管理技士", name_small="外構と造園", name_big="植松",
 catch="手入れが楽で、<br>長く楽しめる庭を。", hero=hero, btn2=("#plan", "工事の目安を出す"), fixed2=("#reserve", "現地調査"),
 nav=[("#plan", "目安", "bag"), ("#menu", "料金", "menu"), ("#first", "流れ", "first"), ("#access", "エリア", "pin")],
 share_title="みどりの庭 植松（岐阜）", schema="HomeAndConstructionBusiness",
 sections=[
  scene("こんなご相談が、<br>多いです。", "", [("草取り", "雑草を<br>生えにくく", "#plan", ICONS["first"]), ("駐車場", "土の駐車場を<br>コンクリートに", "#plan", ICONS["house"]), ("目かくし", "道路からの<br>視線が気になる", "#plan", ICONS["talk"]), ("剪定", "伸びた木を<br>整えたい", "#menu", ICONS["cal"])], style="tile"),
  plan,
  price_table("お手入れの料金", "すべて税込です。", [
    ("剪定", [("低い木（2m未満）", "1本", "3,300円〜"), ("中くらいの木（2〜4m）", "1本", "8,800円〜"), ("松の手入れ", "1本", "見積り")]),
    ("そのほか", [("草刈り・草取り", "1㎡", "330円〜"), ("消毒", "1回", "5,500円〜"), ("現地調査・お見積り", "", "無料")])],
    note="建設業許可番号は、ご契約後に記入します。切った枝の処分代はふくまれています。"),
  flow("first", "工事の流れ", "", None, "",
       [("現地調査", "庭の広さと日当たり、水はけを見ます。"), ("ご提案", "手入れの手間と金額を、いくつかの案でお見せします。"), ("お見積り", "工事ごとに分けた見積書をお渡しします。"), ("工事", "ご近所へのあいさつをしてから始めます。"), ("お引き渡し", "水やりや手入れの仕方をお伝えします。")]),
  work("切ったあとの、<br>片付けまでが仕事です。", '<svg viewBox="0 0 340 200" role="img" aria-label="剪定ばさみと、手入れした木のイメージイラスト"><rect width="340" height="200" fill="#EEF2E2"/><g filter="url(#rough)"><path d="M0 170h340" stroke="#1F3A24" stroke-width="3"/><use href="#matsu" x="160" y="20" width="150" height="150"/>'
       '<use href="#hasami" x="30" y="70" width="110" height="55"/><path d="M40 160h90l-10-30H50z" fill="#C8A57A" stroke="#1F3A24" stroke-width="2"/></g></svg>',
       [("見立てる", "木の形を見て、来年の伸び方まで考えて切ります。"), ("片付ける", "枝や葉は持ち帰り、掃除してから帰ります。"), ("伝える", "次の手入れの時期を、紙でお渡しします。")]),
  greeting("ごあいさつ", ["庭は、手をかけた分だけ応えてくれます。", "でも、手入れがたいへんでは続きません。", "暮らしに合った、ちょうどいい庭を", "一緒に考えさせてください。"], "親方・一級造園施工管理技士", "植松 茂", None, vertical=True),
  space("資材置き場", '<svg viewBox="0 0 340 200" role="img" aria-label="事務所と資材置き場の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#1F3A24" stroke-width="2"><rect x="8" y="8" width="324" height="170"/><rect x="24" y="24" width="100" height="60" fill="#EEF2E2"/><rect x="150" y="24" width="166" height="80"/>' + "".join(f'<circle cx="{x}" cy="140" r="16" fill="#9CBF6F"/>' for x in (170, 210, 250, 290)) + '<path d="M50 178v-12h50v12" stroke="#B5652D"/></g>'
        '<g font-family="Zen Kaku Gothic New,sans-serif" font-size="12" fill="#1c2a1e"><text x="74" y="58" text-anchor="middle">事務所</text><text x="233" y="68" text-anchor="middle">石・砂利・資材</text><text x="230" y="174" text-anchor="middle">植木の畑</text><text x="75" y="158" fill="#B5652D" text-anchor="middle">入口</text></g></svg>',
        [("植木の畑", "植える木を、実際に見て選べます。"), ("見本", "砂利や石の見本を、手にとって比べられます。"), ("駐車場", "資材置き場に停められます。")]),
  review(place, ["手入れが楽な提案", "片付けがきれい", "決まった時期に来る"]),
  reserve("現地調査の予約", "日にち・ご用件・時間を選ぶだけ。調査とお見積りは無料です。", mode="menu", menus=["外構工事", "剪定", "草取り・防草", "年間お手入れ"], line_text="庭の写真を送っていただければ、まずはLINEで相談できます。"),
  news([("12月01日", "冬の剪定（松・落葉樹）を受け付けています。"), ("11月15日", "春の外構工事のご予約が始まりました。"), ("11月01日", "植木の畑に、もみじが入りました。")], "定休日（日曜）"),
  faq([("剪定1本だけでも来てもらえますか？", "うかがいます。"), ("切った枝は持って帰ってもらえますか？", "はい。処分代は料金にふくまれています。"), ("雨の日はどうなりますか？", "日を改めます。こちらからご連絡します。"),
       ("留守の時でも作業できますか？", None), ("補助金（生け垣など）は使えますか？", None), ("どこまで来てもらえますか？", None)]),
  access(place, "岐阜市・各務原市・関市にうかがいます", "%E9%95%B7%E8%89%AF%E5%B7%9D", title="受付時間・対応エリア"),
 ],
 css="""
.fv{background:#F7F5EC;color:#1c2a1e}
.fv .area,.fv .catch{color:#1c2a1e}
.fv h1 .nm{font-size:clamp(110px,34vw,220px);color:#1F3A24;line-height:1}
.fv .status{background:#fff;border-color:#dcdcc8}.fv .btn.line{color:#1c2a1e;border-color:#1c2a1e}.fv .cap{color:#5b6657}
.tile a{background:#fff;border:1px solid #dcdcc8}
.plan2{background:#fff}
.pl{background:#EEF2E2;padding:16px;border-radius:12px;margin-top:18px}
.pll{list-style:none;padding:0;margin:0;display:grid;gap:8px}
.pll label{display:grid;grid-template-columns:24px 1fr auto;gap:10px;align-items:center;min-height:54px;padding:8px 12px;background:#fff;border:1.5px solid #1F3A24;border-radius:8px;cursor:pointer;font-weight:700;line-height:1.4}
.pll input{width:22px;height:22px;accent-color:#B5652D}
.pll b{color:#B5652D;white-space:nowrap}
.pll label:has(input:checked){background:#1F3A24;color:#fff}.pll label:has(input:checked) b{color:#F0C79A}
.plt{display:flex;justify-content:space-between;align-items:baseline;margin:14px 0 0;font-weight:700}
.plt b{font-family:"Zen Antique Soft",serif;font-size:32px;color:#B5652D}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.menu{background:#EEF2E2}
.job{border-top-color:#B5652D}.job b{color:#1F3A24}
""",
 js="""(function(){const is=[...document.querySelectorAll(".pll input")];function u(){const s=is.filter(i=>i.checked).reduce((a,i)=>a+ +i.value,0);
document.getElementById("plt").textContent=s?Math.round(s/10000)+"万円〜":"選んでください"}is.forEach(i=>i.onchange=u);u();})();""",
)

from sora_conf import apply_sora
apply_sora(globals(), "gaikou")

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 anshin={"title": "ご相談の前に", "lead": "庭のことは、現地を見てから一緒に考えます。",
         "tags": ["現地調査は無料", "見積もりは無料", "留守の時も作業OK", "お片付けまで承ります", "駐車場あり", "分割払い相談OK"],
         "rows": [("相談", "お電話かメールで、現地調査の日を決めます"), ("見積もり", "現地を見てから、2週間ほどでお出しします"), ("対応エリア", "岐阜市・各務原市・関市ほか岐阜県南部"), ("お支払い", "作業後の一括払い、または2回に分けてお支払い。現金・銀行振込"), ("お片付け", "切った枝や草は、その日のうちに持ち帰ります")],
         "notes": ["木を切る時期は、鳥の巣や季節によって相談させてください。", "隣の敷地に枝が越えている時は、その場でお知らせします。"]},
 updates={"title": "施工事例と、<br>お知らせ。", "lead": "手入れをした庭や、お知らせを載せています。",
          "items": [("12.01", "施工事例", "冬の前に、生け垣の剪定をしました", PX(30278083, 600, 600), "生け垣のイメージ写真"),
                    ("11.20", "施工事例", "玄関まわりに、飛び石とアプローチを作りました", PX(33565618, 600, 600), "飛び石のイメージ写真"),
                    ("11.05", "お知らせ", "年内の現地調査は12月20日まで", PX(36688918, 600, 600), "庭の手入れのイメージ写真")]},
 kanban={"title": "ご依頼の多い、<br>3つの庭仕事。", "lead": "現地を見てから、内容と金額をお伝えします。", "tag": "施工事例",
         "items": [("生け垣の剪定", "", "冬の前に、形を整えます。", PX(30278083, 900, 900), "生け垣のイメージ写真"),
                   ("飛び石とアプローチ", "", "玄関まわりを歩きやすく。", PX(33565618, 900, 900), "飛び石のイメージ写真"),
                   ("庭木の手入れ", "", "枝おろしから片付けまで。", PX(36688918, 900, 900), "庭の手入れのイメージ写真")],
         "more": ("#menu", "料金の目安を見る")},
 slider={"title": "手入れした庭", "lead": "施工例のイメージです。横にスワイプできます。",
         "items": [(PX(30278083, 800, 1000), "生け垣のイメージ写真", "生け垣"), (PX(33565618, 800, 1000), "飛び石のイメージ写真", "飛び石"), (PX(36688918, 800, 1000), "庭の手入れのイメージ写真", "庭木の手入れ")]},
 people={"title": "担当するのは、<br>この人です。", "lead": "庭仕事の経験を、数字でお伝えします。",
         "items": [{"ini": "ウ", "role": "親方・一級造園施工管理技士", "name": "うえまつ", "stats": [("28", "年", "造園の経験"), ("1200", "件", "剪定・外構の施工"), ("2", "種", "造園関係の資格")],
                    "quals": ["一級造園施工管理技士"], "msg": "切ったあとの片付けまで、きちんと仕事として最後まで行います。"}]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'canvas', 'pat': 'leaves', 'alt': 'none', 'dark': 'wood', 'darkpat': 'leaves', 'glow': '#fbfff0', 'op': '.10'}
