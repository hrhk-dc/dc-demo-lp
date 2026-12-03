"""建築・土木／外壁・屋根塗装のお手本。架空店舗「塗装の山内」"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "build-tosou", "外壁・屋根塗装", "建築・土木", 20
RESEARCH = ["ミツモア：外壁塗装の訪問営業トラブル（国民生活センターへのリフォーム苦情・見積りの中身が薄い）", "高知県消費生活センター：訪問販売の外壁塗装トラブル事例", "国民生活センター：点検商法（地震のあとの訪問業者）",
            "サンリフレ：塗装業者の選び方（塗装技能士・建設業許可）", "ミツモア：外壁塗装の見積もりのやり方（ネットで概算→現地調査）"]

place = {
 "name": "塗装の山内", "name_kana": "とそうのやまうち", "category": "塗装業", "genre": "建築・土木/塗装",
 "address": "茨城県水戸市見川0-0-0（テスト用の架空店舗）", "area": "水戸市",
 "phone": "029-000-0000", "phone_digits": "0290000000",
 "hours": [{"day": d, "text": "定休日" if d == "日" else "8:00〜18:00"} for d in "月火水木金土日"],
 "closed_days": "日曜日・祝日", "rating": 4.8, "review_count": 47,
 "review_points": ["見積書の中身を1行ずつ説明してくれたという声", "工事中の写真を毎日送ってくれたという声", "近所へのあいさつもしてくれたという声"],
 "price_level": None, "website": None,
 "google_maps_url": "https://www.google.com/maps/search/?api=1&query=%E6%B0%B4%E6%88%B8%E9%A7%85",
 "business_status": "OPERATIONAL", "sources": ["test_fixture"], "notes": "お手本用の架空店舗。店名・住所・電話・価格はすべて架空",
}

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="31"/><feDisplacementMap in="SourceGraphic" scale="1.2"/></filter>'
 '<symbol id="house2" viewBox="0 0 200 170"><path d="M10 70L100 10l90 60" fill="#4A4F57" stroke="#22262B" stroke-width="3" stroke-linejoin="round"/><rect x="26" y="64" width="148" height="100" stroke="#22262B" stroke-width="2.5"/>'
 '<rect x="46" y="84" width="30" height="26" fill="#DDE8EE" stroke="#22262B" stroke-width="2"/><rect x="124" y="84" width="30" height="26" fill="#DDE8EE" stroke="#22262B" stroke-width="2"/><rect x="88" y="116" width="26" height="48" fill="#22262B"/></symbol>'
 '<symbol id="ashiba" viewBox="0 0 40 170"><path d="M8 0v170M32 0v170M8 30h24M8 70h24M8 110h24M8 150h24M8 30l24 40M8 110l24 40" stroke="#E2A23B" stroke-width="3" fill="none"/></symbol>'
 '<symbol id="roller" viewBox="0 0 60 80"><rect x="4" y="4" width="52" height="18" rx="9" fill="#F4F1EA" stroke="#22262B" stroke-width="2"/><path d="M30 22v14h-14v40" stroke="#22262B" stroke-width="4" fill="none"/></symbol>'
)

hero = ('<svg class="hero-ill" viewBox="0 0 360 260" role="img" aria-label="足場を組んで外壁を塗りかえている家のイメージイラスト"><rect width="360" height="260" fill="#DDE8EE"/><g filter="url(#rough)">'
        '<use href="#house2" x="60" y="60" width="220" height="186" fill="#F4F1EA"/><rect x="88" y="130" width="80" height="112" fill="#C9D6CF" opacity=".9"/>'
        '<use href="#ashiba" x="40" y="70" width="40" height="176"/><use href="#ashiba" x="270" y="70" width="40" height="176"/><use href="#roller" x="150" y="100" width="40" height="54"/>'
        '<path d="M0 246h360" stroke="#22262B" stroke-width="3"/></g></svg>')

TORYO = [("si", "シリコン", 2300, "10〜13年"), ("fu", "フッ素", 3800, "15〜18年"), ("mu", "無機", 4500, "18〜22年")]
sim = sec("gaisan", "gaisan", h2("家の広さから、<br>概算を出します。", "延べ床面積（坪）と塗料を選んでください。外壁塗装だけの概算です。") +
  '<div class="gs"><label><span>延べ床面積</span><span class="gsv"><b id="gsn">30</b>坪</span></label><input type="range" id="gsr" min="15" max="60" step="1" value="30" aria-label="延べ床面積（坪）">'
  '<div class="gst" role="radiogroup">' + "".join(f'<label><input type="radio" name="gst" value="{p}" data-y="{y}"{" checked" if i==0 else ""}><span>{n}<small>もちの目安 {y}</small></span></label>' for i, (k, n, p, y) in enumerate(TORYO)) + '</div>'
  '<p class="gsr" aria-live="polite">概算<b id="gsp"></b></p><p class="gsf" id="gsf"></p></div>'
  '<p class="note">壁の面積＝延べ床面積×1.2で計算し、足場・高圧洗浄・下地処理の目安をふくめた例です。実際の金額は、家を見てからお出しします。</p>')

C = dict(main="#22262B", main2="#30353b", paper="#F4F1EA", wood="#DDE8EE", acc="#D2552D", ink="#1e2226", gold="#E2A23B", line="#dcd8cd", on="#F4F1EA", sub="#5d636a")
G = dict(
 place=place, title_genre="外壁塗装・屋根塗装", description="水戸市の外壁・屋根塗装「塗装の山内」。一級塗装技能士の職人が直接うかがいます。訪問販売はしていません。",
 fonts_href="https://fonts.googleapis.com/css2?family=Zen+Kaku+Gothic+New:wght@400;500;700;900&display=swap",
 font_head='"Zen Kaku Gothic New",sans-serif', font_body='"Zen Kaku Gothic New",sans-serif', name_weight=900, colors=C, radius="6px", rv_menu=True,
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs=defs, area_line="水戸市・ひたちなか市・笠間市　一級塗装技能士", name_small="外壁・屋根塗装", name_big="塗装の山内",
 catch="訪問販売は、していません。<br>見積書は、1行ずつ説明します。", hero=hero, btn2=("#gaisan", "概算を出してみる"), fixed2=("#reserve", "現地調査"),
 nav=[("#gaisan", "概算", "bag"), ("#menu", "料金", "menu"), ("#first", "流れ", "first"), ("#access", "アクセス", "pin")],
 share_title="塗装の山内（水戸）", schema="HousePainter",
 sections=[
  scene("こんな時は、<br>ご相談ください。", "", [("色あせ", "壁の色が<br>うすくなった", "#gaisan", ICONS["house"]), ("チョーキング", "さわると<br>白い粉がつく", "#first", ICONS["first"]), ("ひび", "壁や目地に<br>ひびがある", "#first", ICONS["talk"]), ("屋根", "瓦やスレートの<br>色あせ", "#menu", ICONS["house"])], style="tile"),
  sim,
  price_table("料金の目安", "すべて税込です。30坪の家で、塗料はシリコンの場合の例です。", [
    ("外壁", [("外壁塗装（足場・洗浄こみ）", "10〜14日", "95万円〜"), ("目地（コーキング）の打ちかえ", "2〜3日", "18万円〜")]),
    ("屋根", [("屋根塗装（スレート）", "5〜7日", "45万円〜"), ("外壁と屋根をいっしょに", "14〜18日", "135万円〜")]),
    ("そのほか", [("現地調査・お見積り", "1時間ほど", "無料"), ("雨どい・ベランダの塗装", "", "見積り")])],
    note="建設業許可番号・保険の内容は、ご契約後に記入します。"),
  flow("first", "工事の流れ", "", None, "",
       [("現地調査", "はしごで屋根にも上がり、写真を撮ってお見せします。"), ("お見積り", "工程ごとに、使う塗料と回数を書いた見積書をお渡しします。"), ("ご近所あいさつ", "工事の前に、ご近所へあいさつにうかがいます。"), ("工事", "下塗り・中塗り・上塗りの3回。毎日写真をお送りします。"), ("完成と点検", "一緒に見て回り、気になるところは直します。")]),
  work("3回塗りを、<br>写真でお見せします。", '<svg viewBox="0 0 340 200" role="img" aria-label="下塗り・中塗り・上塗りの3つの層のイメージイラスト"><rect width="340" height="200" fill="#DDE8EE"/><g filter="url(#rough)">' + "".join(f'<rect x="{30+i*30}" y="{40+i*20}" width="{260-i*60}" height="110" fill="{c}" stroke="#22262B" stroke-width="2"/>' for i, c in enumerate(["#B8B3A8", "#E7E1D3", "#9FB5A6"])) +
       '<g font-family="Zen Kaku Gothic New,sans-serif" font-size="13" font-weight="700" fill="#22262B"><text x="44" y="60">下塗り</text><text x="74" y="80">中塗り</text><text x="104" y="100">上塗り</text></g><use href="#roller" x="250" y="96" width="50" height="66"/></g></svg>',
       [("下塗り", "壁と塗料をくっつける、大事な最初の1回。"), ("中塗り", "色と厚みをつけます。"), ("上塗り", "仕上げの1回。ムラがないか、明るい時間に確かめます。")]),
  greeting("ごあいさつ", ["「近くで工事をしていて」と突然来られて、", "不安になったという話をよく聞きます。", "うちは、呼ばれてからうかがいます。", "見積りだけでも、遠慮なくどうぞ。"], "代表・一級塗装技能士", "山内 剛", None, vertical=False),
  space("事務所と倉庫", '<svg viewBox="0 0 340 200" role="img" aria-label="事務所と倉庫の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="#22262B" stroke-width="2"><rect x="8" y="8" width="324" height="170"/><path d="M150 8v170"/><rect x="24" y="30" width="110" height="60" fill="#DDE8EE"/><rect x="166" y="30" width="150" height="130" fill="#F4F1EA"/><path d="M40 178v-12h60v12" stroke="#D2552D"/></g>'
        '<g font-family="Zen Kaku Gothic New,sans-serif" font-size="12" fill="#1e2226"><text x="79" y="64" text-anchor="middle">打ち合わせ</text><text x="241" y="98" text-anchor="middle">塗料・足場の倉庫</text><text x="70" y="158" fill="#D2552D" text-anchor="middle">入口</text></g></svg>',
        [("打ち合わせ", "色見本を見ながら相談できます。"), ("色見本", "実際の塗り板を、お家に持っていけます。"), ("駐車場", "事務所の前に3台。")]),
  review(place, ["見積書の説明", "毎日の写真", "ご近所へのあいさつ"]),
  reserve("現地調査の予約", "日にちと時間を選ぶだけ。調査とお見積りは無料です。", mode="menu", menus=["外壁の調査", "屋根の調査", "外壁と屋根", "相談だけ"], line_text="壁の写真を送っていただければ、まずはLINEで相談できます。"),
  news([("12月01日", "年内の工事は、残りわずかです。"), ("11月15日", "春の工事のご予約を受け付けています。"), ("11月01日", "色見本の塗り板を新しくしました。")], "定休日（日曜・祝日）"),
  faq([("訪問販売はしていますか？", "していません。お電話やLINEでご依頼をいただいてからうかがいます。"), ("見積りだけでもいいですか？", "もちろんです。無料です。"), ("雨の日も工事しますか？", "塗装はしません。その分、工期が延びることがあります。"),
       ("工事中も家にいていいですか？", "大丈夫です。窓を開けられない日があります。"), ("補助金は使えますか？", None), ("保証はありますか？", None)]),
  access(place, "水戸市内は30分以内にうかがいます", "%E6%B0%B4%E6%88%B8%E9%A7%85", title="受付時間・対応エリア"),
 ],
 css="""
.fv{background:#F4F1EA;color:#1e2226}
.fv .area,.fv .catch{color:#1e2226}
.fv h1 .nm{font-size:clamp(52px,16vw,120px);color:#22262B;white-space:nowrap;letter-spacing:.02em}
.fv .status{background:#fff;border-color:#dcd8cd}.fv .btn.line{color:#1e2226;border-color:#1e2226}.fv .cap{color:#5d636a}
.tile a{background:#fff;border:2px solid #22262B}
.gaisan{background:#22262B;color:#F4F1EA}.gaisan h2,.gaisan .lead{color:#F4F1EA}
.gs{background:#F4F1EA;color:#1e2226;padding:18px;border-radius:8px;margin-top:18px}
.gs>label{display:flex;justify-content:space-between;align-items:baseline;font-weight:700}
.gsv b{font-size:44px;font-weight:900;color:#D2552D}
#gsr{width:100%;height:36px;accent-color:#D2552D}
.gst{display:grid;gap:8px;margin-top:10px}
.gst label{cursor:pointer}.gst input{position:absolute;opacity:0}
.gst span{display:flex;justify-content:space-between;align-items:center;min-height:52px;padding:0 14px;border:2px solid #22262B;border-radius:6px;font-weight:700}
.gst small{font-weight:400;font-size:13px}
.gst input:checked+span{background:#22262B;color:#fff}
.gst input:focus-visible+span{outline:3px solid #E2A23B}
.gsr{display:flex;justify-content:space-between;align-items:baseline;flex-wrap:wrap;margin:14px 0 0;font-weight:700}
.gsr b{font-size:32px;font-weight:900;color:#D2552D}
.gsf{font-size:13px;color:#5d636a;margin:2px 0 0}
.gaisan .note{color:#c7ccd2}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.menu{background:#DDE8EE}
.job{border-top-color:#D2552D}.job b{color:#D2552D}footer .sns-t{display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:8px 10px}footer .sns-t .tag{margin:0}
""",
 js="""(function(){const r=document.getElementById("gsr");function u(){const t=+r.value,c=document.querySelector(".gst input:checked"),m=t*3.3*1.2,
base=m*(+c.value)+m*3000+250000,lo=Math.round(base*1.1/10000),hi=Math.round(base*1.1*1.15/10000);
document.getElementById("gsn").textContent=t;document.getElementById("gsp").textContent=`${lo}〜${hi}万円`;document.getElementById("gsf").textContent=`壁の面積の目安 約${Math.round(m)}㎡　もちの目安 ${c.dataset.y}`}
r.oninput=u;document.querySelectorAll(".gst input").forEach(i=>i.onchange=u);u();})();""",
)

from sora_conf import apply_sora
apply_sora(globals(), "tosou")

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 anshin={"title": "ご相談の前に", "lead": "塗装のことが初めてでも、分かりやすくご説明します。",
         "tags": ["現地調査は無料", "見積もりは無料", "工事中も在宅OK", "分割払い相談OK", "駐車場あり", "近所へのご挨拶あり"],
         "rows": [("相談", "お電話で日にちを決めて、現地を見にうかがいます"), ("見積もり", "現地調査のあと、1週間ほどでお出しします"), ("対応エリア", "水戸市・ひたちなか市・笠間市ほか県央地域"), ("お支払い", "着工時・中間・完成時の3回に分けて、現金・銀行振込"), ("工事の期間", "一般的な住宅で、およそ2〜3週間")],
         "notes": ["色は、小さなサンプル板を見てから決めてください。", "雨の日は作業を休みます。その分の日程は事前にお伝えします。"]},
 updates={"title": "施工事例と、<br>お知らせ。", "lead": "塗り替えた家の写真や、お知らせを載せています。",
          "items": [("12.01", "施工事例", "10年ぶりの外壁塗装、グレーの色で", PX(994164, 600, 600), "外壁のイメージ写真"),
                    ("11.18", "施工事例", "白い外壁を、ローラーで塗り替え", PX(5583116, 600, 600), "白い壁にローラーで塗るイメージ写真"),
                    ("11.05", "お知らせ", "年末前の現地調査、まだ空きがあります", PX(5799054, 600, 600), "赤い壁にローラーで塗るイメージ写真")]},
 kanban={"title": "ご依頼の多い、<br>3つの工事です。", "lead": "どの工事も、現地を見てから内訳つきのお見積りをお出しします。", "tag": "施工事例",
         "items": [("外壁の塗り替え", "95万円〜", "足場・洗浄・3回塗りまでふくめた例です。", PX(994164, 900, 900), "外壁のイメージ写真"),
                   ("部分塗装・塗り足し", "45万円〜", "色あせた部分を、ローラーで丁寧に塗ります。", PX(5583116, 900, 900), "白い壁にローラーで塗るイメージ写真"),
                   ("外壁の色を変える塗り替え", "110万円〜", "色見本で確かめてから、3回塗りで仕上げます。", PX(5799054, 900, 900), "赤い壁にローラーで塗るイメージ写真")],
         "more": ("#menu", "料金の目安を見る")},
 slider={"title": "仕上がり", "lead": "塗り替えの施工例のイメージです。横にスワイプできます。",
         "items": [(PX(994164, 800, 1000), "外壁のイメージ写真", "外壁の仕上がり"), (PX(5583116, 800, 1000), "白い壁にローラーで塗るイメージ写真", "ローラーでの塗り重ね"), (PX(5799054, 800, 1000), "赤い壁にローラーで塗るイメージ写真", "色を変える塗り替え")]},
 people={"title": "担当するのは、<br>この人です。", "lead": "塗装の経験を、数字でお伝えします。",
         "items": [{"ini": "ヤ", "role": "代表・一級塗装技能士", "name": "やまうち", "stats": [("25", "年", "塗装の経験"), ("900", "棟", "塗り替えた住宅"), ("3", "回", "塗り重ねを写真で確認")],
                    "quals": ["一級塗装技能士"], "msg": "3回塗りを、写真でお見せしながら進めます。"}]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'concrete', 'pat': 'brush', 'alt': 'dots', 'dark': 'velvet', 'glow': '#ffffff', 'op': '.07'}
