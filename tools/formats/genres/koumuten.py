"""建築・土木／工務店・注文住宅のお手本。架空の会社「森下工務店」"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "build-koumuten", "工務店・注文住宅・リフォーム", "建築・土木", 10
RESEARCH = ["平成建設", "無垢スタイル建築設計", "のぞみ工作所", "木族の家", "アイム・コラボレーション", "晃栄建設", "四季工房", "ひだまりほーむ", "善光建設", "タマホーム",
            "新進建設", "ウィル", "リガード", "黒澤工務店", "サンプロ（Before/After）", "アットホーム", "小川建美", "大共建設", "さくら", "安成工務店", "あすなろ", "サラダホーム",
            "工務店サイトの必須9ページ（解説記事）"]

place = {
 "name": "森下工務店", "name_kana": "もりしたこうむてん", "category": "工務店", "genre": "建築・土木/工務店",
 "address": "茨城県つくば市研究学園0-0-0（テスト用の架空の会社）", "area": "つくば・研究学園",
 "phone": "029-000-0000", "phone_digits": "0290000000",
 "hours": [{"day": d, "text": "定休日" if d == "水" else ("9:00〜17:00" if d == "日" else "9:00〜18:00")} for d in "月火水木金土日"],
 "closed_days": "水曜日", "rating": 4.7, "review_count": 52,
 "review_points": ["打ち合わせで何度も図面を書き直してくれたという声", "引き渡し後の点検にも来てくれるという声", "小さな修理でもすぐ来てくれたという声"],
 "price_level": None, "website": None,
 "google_maps_url": "https://www.google.com/maps/search/?api=1&query=%E7%A0%94%E7%A9%B6%E5%AD%A6%E5%9C%92%E9%A7%85",
 "business_status": "OPERATIONAL", "sources": ["test_fixture"], "notes": "お手本用の架空の会社。社名・住所・電話・事例・金額はすべて架空",
}

defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".03" numOctaves="2" seed="9"/><feDisplacementMap in="SourceGraphic" scale="1.3"/></filter>'
 '<pattern id="hogan" width="16" height="16" patternUnits="userSpaceOnUse"><path d="M16 0V16H0" fill="none" stroke="#2F6FB0" stroke-opacity=".18"/></pattern>'
 '<marker id="arw" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0l10 5-10 5z" fill="#2F6FB0"/></marker>'
 '<symbol id="house" viewBox="0 0 240 180"><path d="M20 80L120 14l100 66" fill="none" stroke="#23303A" stroke-width="4" stroke-linejoin="round"/><path d="M36 76v94h168V76" fill="#fff" stroke="#23303A" stroke-width="3"/>'
 '<path d="M20 80L120 14l100 66z" fill="#5B6B74"/>' + "".join(f'<path d="M{30+i*10} {80-i*6.6:.0f}L120 {14+0}" stroke="#4a5960" stroke-width="1"/>' for i in range(0)) +
 '<rect x="56" y="98" width="40" height="34" fill="#CFE0EE" stroke="#23303A" stroke-width="2"/><path d="M76 98v34M56 115h40" stroke="#23303A" stroke-width="1.5"/>'
 '<rect x="140" y="110" width="36" height="60" fill="#D8C3A0" stroke="#23303A" stroke-width="2"/><circle cx="168" cy="142" r="2.5" fill="#23303A"/>'
 '<rect x="150" y="30" width="18" height="30" fill="#8a6b4a" stroke="#23303A" stroke-width="2"/>' + "".join(f'<path d="M36 {90+i*8}h168" stroke="#D8C3A0" stroke-opacity=".5"/>' for i in range(10)) + '</symbol>'
 '<symbol id="hiraya" viewBox="0 0 240 180"><path d="M8 92L120 50l112 42z" fill="#5B6B74" stroke="#23303A" stroke-width="3" stroke-linejoin="round"/><path d="M20 90v80h200V90" fill="#fff" stroke="#23303A" stroke-width="3"/>'
 '<rect x="36" y="108" width="70" height="34" fill="#CFE0EE" stroke="#23303A" stroke-width="2"/><path d="M71 108v34" stroke="#23303A"/><rect x="150" y="112" width="34" height="58" fill="#D8C3A0" stroke="#23303A" stroke-width="2"/><path d="M20 170h200" stroke="#8a6b4a" stroke-width="6"/></symbol>'
 '<symbol id="nikai" viewBox="0 0 240 180"><path d="M40 60L120 10l80 50z" fill="#5B6B74" stroke="#23303A" stroke-width="3" stroke-linejoin="round"/><path d="M52 58v112h136V58" fill="#fff" stroke="#23303A" stroke-width="3"/><path d="M52 112h136" stroke="#23303A" stroke-width="2"/>'
 '<rect x="66" y="72" width="30" height="26" fill="#CFE0EE" stroke="#23303A" stroke-width="2"/><rect x="144" y="72" width="30" height="26" fill="#CFE0EE" stroke="#23303A" stroke-width="2"/><rect x="66" y="126" width="30" height="26" fill="#CFE0EE" stroke="#23303A" stroke-width="2"/><rect x="136" y="122" width="30" height="48" fill="#D8C3A0" stroke="#23303A" stroke-width="2"/><path d="M188 112h30v58h-30" fill="#E9E2D3" stroke="#23303A" stroke-width="2"/></symbol>'
 '<symbol id="tree" viewBox="0 0 60 120"><rect x="27" y="70" width="6" height="48" fill="#8a6b4a"/><circle cx="30" cy="50" r="26" fill="#7FA36A" stroke="#23303A" stroke-width="2"/><circle cx="20" cy="40" r="10" fill="#9BBE84"/></symbol>'
 '<symbol id="kanna" viewBox="0 0 120 50"><rect x="4" y="16" width="112" height="26" rx="4" fill="#D8C3A0" stroke="#23303A" stroke-width="2"/><path d="M50 16l14-14h8l-8 14" fill="#9aa5aa" stroke="#23303A" stroke-width="2"/><path d="M20 30q40-8 80 0" stroke="#b39a74" fill="none"/></symbol>'
 '<symbol id="sashigane" viewBox="0 0 120 120"><path d="M6 6h14v94h94v14H6z" fill="#C9D1D6" stroke="#23303A" stroke-width="2"/>' + "".join(f'<path d="M{20+i*10} 100v8M6 {20+i*10}h8" stroke="#23303A" stroke-width="1"/>' for i in range(9)) + '</symbol>'
)

hero = ('<svg class="hero-ill" viewBox="0 0 360 280" role="img" aria-label="方眼紙に描いた家の立面図と寸法線、さしがねとかんなのイメージイラスト"><rect width="360" height="280" fill="#fff"/><rect width="360" height="280" fill="url(#hogan)"/><g filter="url(#rough)">'
        '<use href="#house" x="50" y="40" width="240" height="180"/><use href="#tree" x="282" y="114" width="56" height="112"/><use href="#tree" x="10" y="130" width="46" height="92"/>'
        '<path d="M70 236h200" stroke="#2F6FB0" stroke-width="1.6" marker-start="url(#arw)" marker-end="url(#arw)"/><path d="M70 226v20M270 226v20M308 60v150" stroke="#2F6FB0" stroke-width="1.2"/>'
        '<use href="#sashigane" x="4" y="4" width="74" height="74"/><use href="#kanna" x="230" y="6" width="120" height="50"/></g>'
        '<text x="170" y="256" text-anchor="middle" font-size="12" font-family="Zen Kaku Gothic Antique,sans-serif" fill="#2F6FB0">9,100</text></svg>')

def mini(label, sym, extra=""):
    return f'<svg viewBox="0 0 240 180" role="img" aria-label="{label}のイメージイラスト"><rect width="240" height="180" fill="url(#hogan)"/><g filter="url(#rough)"><use href="#{sym}"/>{extra}</g></svg>'
CASES = [("shin", "新築", "平屋の家", "つくば市", "延床 28坪", "5か月", "2,800万円台", mini("平屋の家", "hiraya")),
         ("shin", "新築", "二世帯の家", "土浦市", "延床 42坪", "6か月", "3,900万円台", mini("二世帯の家", "nikai", '<use href="#tree" x="190" y="80" width="40" height="90"/>')),
         ("reform", "リフォーム", "キッチンと浴室", "つくば市", "築28年", "3週間", "320万円", mini("キッチンと浴室のリフォーム", "house", '<rect x="56" y="98" width="40" height="34" fill="#F2B880"/>')),
         ("reform", "リフォーム", "外壁の張り替え", "牛久市", "築22年", "4週間", "260万円", mini("外壁の張り替え", "nikai", '<rect x="52" y="58" width="136" height="112" fill="#2F6FB0" opacity=".25"/>')),
         ("small", "小さな工事", "手すりと段差", "つくば市", "築35年", "1日", "8万円", mini("手すりの取り付け", "hiraya", '<path d="M110 150h36" stroke="#C2672D" stroke-width="6" stroke-linecap="round"/>'))]
jirei = sec("jirei", "works", h2("施工事例", "工事の種類で絞り込めます。地域・広さ・工期・費用の目安も一緒に。") +
  '<div class="ftabs" role="group" aria-label="工事の種類で絞り込む">' + "".join(f'<button type="button" aria-pressed="{"true" if k=="all" else "false"}" data-f="{k}">{n}</button>' for k, n in [("all", "すべて"), ("shin", "新築"), ("reform", "リフォーム"), ("small", "小さな工事")]) + '</div>'
  '<div class="cases">' + "".join(f'<article class="case" data-k="{k}"><div class="cill">{svg}</div><span class="ck">{kn}</span><h3>{t}</h3><dl><dt>地域</dt><dd>{a}</dd><dt>規模</dt><dd>{s}</dd><dt>工期</dt><dd>{w}</dd><dt>費用</dt><dd>{p}</dd></dl></article>' for k, kn, t, a, s, w, p, svg in CASES) + '</div>' + CAP +
  '<p class="note">事例と金額は表示例です。ご契約後、実際の写真と内容に差し替えます。事例は「地域・広さ・工期・費用」をそろえて載せると、お客様が自分の条件に近い例を探しやすくなります。</p>')

work_svg = ('<svg viewBox="0 0 340 200" role="img" aria-label="家の断面と断熱材のイメージイラスト"><rect width="340" height="200" fill="#fff"/><rect width="340" height="200" fill="url(#hogan)"/><g filter="url(#rough)">'
            '<path d="M40 90L170 20l130 70" fill="none" stroke="#23303A" stroke-width="4"/><path d="M60 86v100h220V86" fill="none" stroke="#23303A" stroke-width="3"/>'
            '<path d="M66 92v88M274 92v88" stroke="#F2B880" stroke-width="10"/><path d="M60 186h220" stroke="#5B6B74" stroke-width="10"/><path d="M110 130h120M170 92v94" stroke="#D8C3A0" stroke-width="8"/>'
            '<path d="M300 60q20 20 0 40" fill="none" stroke="#2F6FB0" stroke-width="3" marker-end="url(#arw)"/><text x="306" y="120" font-size="12" fill="#2F6FB0" font-family="sans-serif">断熱</text></g></svg>')

area_svg = ('<svg viewBox="0 0 340 240" role="img" aria-label="会社を中心にした対応エリアの地図のイメージイラスト" class="plan"><rect width="340" height="240" fill="#F5F3EE"/>'
            '<circle cx="170" cy="120" r="104" fill="#2F6FB0" opacity=".08" stroke="#2F6FB0" stroke-dasharray="6 6"/><circle cx="170" cy="120" r="56" fill="#2F6FB0" opacity=".12"/>'
            '<path d="M20 60q80 30 150 20t150 40M60 220q40-60 110-100t120-90" stroke="#9aa5aa" stroke-width="4" fill="none"/>'
            '<g font-family="Zen Kaku Gothic Antique,sans-serif" font-size="13" fill="#23303A"><circle cx="170" cy="120" r="8" fill="#C2672D"/><text x="170" y="146" text-anchor="middle" font-weight="700">森下工務店</text>'
            '<text x="110" y="70">土浦市</text><text x="230" y="90">牛久市</text><text x="80" y="180">つくばみらい市</text><text x="232" y="190">阿見町</text><text x="150" y="40">石岡市</text></g>'
            '<text x="330" y="232" text-anchor="end" font-size="11" fill="#2F6FB0" font-family="sans-serif">会社から車で30分圏内</text></svg>')

C = dict(main="#23303A", main2="#2E3E4A", paper="#F5F3EE", wood="#E9E2D3", acc="#2F6FB0", ink="#1D262E", gold="#D8C3A0", line="#d6d1c4", on="#F5F3EE", sub="#5a636a")
G = dict(
 place=place, title_genre="工務店・注文住宅・リフォーム", description="つくば市の工務店「森下工務店」。地元の木で建てる注文住宅から、水まわりのリフォーム、手すり一本の小さな工事まで。",
 fonts_href="https://fonts.googleapis.com/css2?family=Zen+Kaku+Gothic+Antique:wght@500;700;900&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap",
 font_head='"Zen Kaku Gothic Antique",sans-serif', font_body='"Zen Kaku Gothic New",sans-serif', name_weight=900, colors=C, radius="4px", rv_menu=True,
 tex=dict(paper="none", wood=grid("#2F6FB0", .08, 16), main=grid("#fff", .05, 24), alt=grid("#2F6FB0", .06, 16)),
 defs=defs, ticker=["11月23日（日）完成見学会　牛久市・平屋の家（表示例）", "年末の小さな修理、受付中です（表示例）"],
 area_line="つくば・土浦・牛久の工務店", name_small="創業1978年", name_big="森下工務店",
 catch="地元の木で建てる注文住宅から、<br>手すり一本の小さな工事まで。", hero=hero, btn2=("#reserve", "無料相談を予約"), fixed2=("#reserve", "無料相談"),
 nav=[("#works", "施工事例", "house"), ("#flow", "流れ", "first"), ("#reserve", "相談・見学会", "cal"), ("#access", "会社案内", "pin")],
 share_title="森下工務店（つくばの工務店）", schema="HomeAndConstructionBusiness",
 sections=[
  scene("どんなことを<br>お考えですか。", "大きな工事も、小さな修理も、まずはご相談ください。", [("家を建てる", "注文住宅<br>平屋・二世帯", "#works", ICONS["house"]), ("直したい", "キッチン<br>浴室・外壁", "#works", ICONS["menu"]), ("小さな工事", "手すり・段差<br>網戸・建具", "#works", ICONS["seat"]), ("まず話を聞きたい", "無料相談<br>見学会", "#reserve", ICONS["talk"])], style="tile"),
  jirei,
  price_table("工事の種類と費用の目安", "建物の状態で変わります。現地を見てから、内訳つきのお見積もりを出します。", [
    ("新築", [("注文住宅（木造2階建て）", "5〜6か月", "お問い合わせ"), ("平屋", "4〜5か月", "お問い合わせ")]),
    ("リフォーム", [("キッチンの入れ替え", "1〜2週間", "80万円〜"), ("浴室（ユニットバス）", "1週間", "100万円〜"), ("外壁の塗り替え", "2〜3週間", "120万円〜")]),
    ("小さな工事", [("手すりの取り付け", "半日", "2万円〜"), ("網戸・障子の張り替え", "1日", "3,000円〜")])],
    note="金額は表示例です（税込）。ご契約時に、会社の実際の目安を確認して記入します。"),
  work("見えないところを、<br>ていねいに。", work_svg, [("組む", "柱や梁は、地元の製材所から仕入れた木を使います。"), ("包む", "壁と屋根の断熱は、図面と写真で記録してお渡しします。"), ("守る", "引き渡し後も、1年・5年・10年に点検にうかがいます。")], "内容は、会社の実際の工法・保証に合わせて書き直します。"),
  flow("flow", "家づくりの流れ", "はじめてのご相談から、お引き渡しまで。おおよそ8か月〜1年です。", None, "",
       [("ご相談", "土地や予算、今の暮らしの困りごとを伺います。"), ("プランとお見積もり", "間取りと内訳つきの見積もりを出します。何度でも書き直します。"), ("ご契約", "内容と工程表を確認して、ご契約。"), ("着工", "地鎮祭・基礎工事から。現場はいつでも見に来てください。"), ("お引き渡し", "検査をして鍵をお渡しします。"), ("点検", "1年・5年・10年に点検にうかがいます。")]),
  greeting("ごあいさつ", ["父が大工として始めた工務店を、二代目として継いでいます。", "建てたあとも、同じ町で顔を合わせる仕事です。", "大きな家でも、手すり一本でも、", "同じように話を聞くところから始めます。"], "代表", "森下工務店", None, vertical=False),
  space("対応エリア", area_svg, [("車で30分圏内", "つくば市・土浦市・牛久市・つくばみらい市・阿見町・石岡市"), ("それ以外", "新築はご相談ください。小さな工事は圏内のみです。")], id_="area"),
  review(place, ["打ち合わせが丁寧", "建てたあとも安心", "小さな修理も"]),
  reserve("無料相談・見学会の予約", "日にち・内容・時間を選ぶだけ。定休日は選べないようになっています。", mode="menu", menus=["家づくりの相談", "リフォームの相談", "完成見学会", "小さな工事の相談"], line_text="見学会の日程や、施工事例の更新をお知らせ。"),
  news([("11月23日", "牛久市で平屋の完成見学会を行います。"), ("11月10日", "年末の小さな修理の受付をはじめました。"), ("11月01日", "施工事例に「二世帯の家」を追加しました。")], "定休日（毎週水曜）"),
  faq([("見積もりは無料ですか？", "はい、現地調査とお見積もりは無料です。"), ("小さな工事だけでも頼めますか？", "はい、手すり一本からうかがいます。"), ("対応エリアはどこまでですか？", "会社から車で30分圏内です。"),
       ("住宅ローンの相談もできますか？", None), ("土地探しから相談できますか？", None), ("保証やアフター点検の内容は？", None), ("工事中の近所へのあいさつはしてもらえますか？", None)]),
  access(place, "つくばエクスプレス 研究学園駅から車で5分", "%E7%A0%94%E7%A9%B6%E5%AD%A6%E5%9C%92%E9%A7%85", title="会社案内・アクセス"),
 ],
 css="""
.fv{background:#F5F3EE;color:#1D262E}
.fv .catch,.fv .area{color:#1D262E}
.fv h1 small{font-size:14px;letter-spacing:.3em;color:#2F6FB0}
.fv h1 .nm{font-size:clamp(52px,15vw,108px);letter-spacing:.04em}
.fv .status{background:#fff;border-color:#d6d1c4}
.fv .btn.line{color:#1D262E;border-color:#1D262E}
.fv .cap{color:#5a636a}
.est{display:none}
.hero-ill{border:2px solid #23303A}
h2{font-weight:900;letter-spacing:.04em}
.pnav{background:#fff}
.tile a{border:2px solid #23303A;border-radius:4px;box-shadow:none}
.jirei{background:#fff}
.ftabs{display:flex;flex-wrap:wrap;gap:8px;margin-top:20px}
.ftabs button{min-height:44px;padding:0 16px;border:2px solid #23303A;background:#fff;font:inherit;font-weight:700;cursor:pointer}
.ftabs button[aria-pressed="true"]{background:#23303A;color:#fff}
.cases{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:16px}
.case h3{font-size:16px!important}.case dl{font-size:12px!important;grid-template-columns:2.6em 1fr!important}
.case{border:1px solid #d6d1c4;background:#F5F3EE;padding:12px}
.case[hidden]{display:none}
.cill svg{width:100%;display:block;background:#fff}
.ck{display:inline-block;background:#2F6FB0;color:#fff;font-size:12px;font-weight:700;padding:1px 8px;margin-top:8px}
.case h3{font-size:19px;margin-top:4px}
.case dl{display:grid;grid-template-columns:3em 1fr;gap:2px 8px;font-size:14px;margin-top:6px}
.case dt{color:#5a636a}
.case dd{font-weight:700}
.note{font-size:13px;color:var(--sub);margin-top:12px}
.menu{background:var(--wood)}
.job{border-top-color:#2F6FB0}.job b{color:#23303A}
.aisatsu{background:#23303A!important}
.seats{background:#fff}
@media(min-width:760px){.cases{grid-template-columns:repeat(3,1fr)}}
""",
 js="""(function(){const bs=[...document.querySelectorAll(".ftabs button")],cs=[...document.querySelectorAll(".case")];bs.forEach(b=>b.onclick=()=>{bs.forEach(x=>x.setAttribute("aria-pressed",x===b));cs.forEach(c=>c.hidden=!(b.dataset.f==="all"||c.dataset.k===b.dataset.f))})})();""",
)

from sora_conf import apply_sora
apply_sora(globals(), "koumuten")

# ---- 人気店サイトから学んだ型（2026-12-02、kata.py）----
from sora_conf import PX
G["kata"] = dict(
 anshin={"title": "ご相談の前に", "lead": "家づくりの不安を、先にまとめました。",
         "tags": ["無料相談OK", "現地調査は無料", "見積もり無料", "住宅ローンの相談OK", "土日の打ち合わせOK", "駐車場あり"],
         "rows": [("相談", "お電話かウェブで、日にちを決めてご来店いただけます"), ("見積もり", "図面と希望を伺ってから、2週間ほどでお出しします"), ("対応エリア", "つくば市・土浦市・牛久市ほか県南地域"), ("お支払い", "着工金・中間金・完成時の3回に分けてお支払い。現金・銀行振込"), ("駐車場", "店の前に5台")],
         "notes": ["見積もりの内容は、契約の前に一つずつご説明します。", "ご予算は、最初に遠慮なくお伝えください。"]},
 updates={"title": "施工事例と、<br>お知らせ。", "lead": "最近完成した家や、お知らせを載せています。",
          "items": [("12.01", "施工事例", "平屋の家に、中庭のある暮らし", PX(8830259, 600, 600), "新築住宅の外観のイメージ写真"),
                    ("11.20", "施工事例", "骨組みから建てる注文住宅", PX(17410734, 600, 600), "木造の骨組みを組む職人のイメージ写真"),
                    ("11.05", "お知らせ", "冬の見学会を、12月の土日に開きます", PX(8820187, 600, 600), "住宅の内装のイメージ写真")]},
 kanban={"title": "まず見ていただきたい、<br>3つの家づくり。", "lead": "建てた家の写真は、完成後のお客様の許可をいただいて載せています。", "tag": "施工事例",
         "items": [("平屋に、中庭のある暮らし", "", "家族の気配が伝わる、ひと続きの間取りです。", PX(8830259, 900, 900), "新築住宅の外観のイメージ写真"),
                   ("骨組みから建てる注文住宅", "", "構造が見える段階から、職人が一本ずつ組み上げます。", PX(17410734, 900, 900), "木造の骨組みを組む職人のイメージ写真"),
                   ("木の骨組みを、職人の手で", "", "木のぬくもりを生かした、落ち着く家づくりです。", PX(8820187, 900, 900), "骨組みを組む大工のイメージ写真")],
         "more": ("#works", "施工事例をすべて見る")},
 slider={"title": "完成した家", "lead": "施工例のイメージです。横にスワイプできます。",
         "items": [(PX(8830259, 800, 1000), "新築住宅の外観のイメージ写真", "平屋の外観"), (PX(17410734, 800, 1000), "木造の骨組みを組む職人のイメージ写真", "木の骨組み"), (PX(8820187, 800, 1000), "骨組みを組む大工のイメージ写真", "大工の仕事")]},
 people={"title": "担当するのは、<br>この人です。", "lead": "家づくりの経験を、数字でお伝えします。",
         "items": [{"ini": "モ", "role": "代表・一級建築士", "name": "もりした", "stats": [("30", "年", "家づくりの経験"), ("600", "棟", "手がけた住宅"), ("80", "件", "リフォームの施工")],
                    "quals": ["一級建築士", "1級建築施工管理技士"], "msg": "図面を見ながら、暮らしの話から始めます。"}]},
)

# 背景デザイン（質感・模様・光）。backdrop.py が使う
BACKDROP = {'tex': 'wood', 'pat': 'blueprint', 'alt': 'none', 'dark': 'wood', 'darkpat': 'grid', 'glow': '#fff6e8', 'op': '.09'}
