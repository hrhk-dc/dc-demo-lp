"""その他／汎用のお手本（例：クリーニング店）。架空店舗「あおばクリーニング」。

【使い方（クリーニング以外の業種に差し替える時）】
 1. place（店名・住所・電話・営業時間・定休日）を差し替える。定休日は hours の「定休日」から自動で読み取り、
    ヒーローの「今日出すと、いつ仕上がる？」計算が定休日を飛ばして日付を出す。
 2. CONF の文言と中身をまとめて書き換える。
    - headline / sub        … トップの見出しと補足
    - calc_items            … 計算カードの品目と日数 [(表示名, 日数)]。修理店なら「時計の電池交換 0日」など
    - price_tabs            … 料金表のタブ。[(タブ名, [(アイコン名, 品目, 標準の金額, 上質の金額)])]。アイコンは ICON の名前
    - cols                  … 料金表の2列の見出し（例：標準／上質）
    - compare               … 仕上げの比較カード（左右2枚）
    - steps                 … 受付からお渡しまでの流れ（6段）
    - services              … サービスカード（提供が未定なら「表示例」）
    - SHOW_CARE / SHOW_STAIN … False にすると、洗濯表示の早見・シミ抜きスライダーを丸ごと消せる（クリーニング以外では False）
 3. 色は C、書体は fonts_href / font_head / font_body。店名などは CSS に書かず place から出している。
 4. 料金・日数・口コミはすべて「表示例」。実在の数字・実績は書かない。
"""
from engine import *
import json, re

SLUG, LABEL, GROUP, ORDER = "other-hanyou", "汎用（例：クリーニング）", "その他", 10
RESEARCH = ["白洋舍 https://www.hakuyosha.co.jp/ ：品目ごとの具体的な料金・シミ抜きの見せ方",
            "リネット https://www.lenet.jp/ ：集配の流れ・仕上げコース・保管サービスの説明",
            "ホワイト急便 https://www.white-kyubin.co.jp/ ：受付から仕上げまでの流れ・スマホで常に出る予約導線",
            "ポニークリーニング https://www.pony-cleaning.co.jp/ ：品目別の料金表・店舗情報",
            "せんたく倉庫 https://news.mynavi.jp/home-delivery-cleaning/sentaku-souko/ ：保管サービスの紹介",
            "my-best 宅配クリーニング比較 https://my-best.com/4952 ：利用者が比べる観点（料金・日数・保管）",
            "消費者庁・業界団体：洗濯表示（JIS L 0001）の記号の意味"]

# ============================================================ 設定（ここだけ書き換えれば別業種になる）
SHOW_CARE = True    # 洗濯表示の早見（クリーニング向け）
SHOW_STAIN = True   # シミ抜きのビフォーアフター（クリーニング向け）
CONF = dict(
 headline="シャツ1枚から、<br>仕上がりの日を<wbr>お約束します。",
 sub="お預かりの際に、料金と仕上がり日を<wbr>書面にしてお渡しします。",
 calc_title="本日お預けの場合の仕上がり日",
 calc_items=[("ワイシャツ", 2), ("スーツ上下", 4), ("コート", 5), ("ダウン", 7), ("布団", 10)],
 cols=("標準仕上げ", "上質仕上げ"),
 price_tabs=[
  ("シャツ・ブラウス", [("shirt", "ワイシャツ", "220円", "440円"), ("shirt", "ブラウス", "550円", "880円"), ("shirt", "ポロシャツ・Tシャツ", "440円", "660円"), ("tie", "ネクタイ", "550円", "770円")]),
  ("スーツ・パンツ", [("suit", "スーツ上下", "1,430円", "2,200円"), ("jacket", "ジャケット", "880円", "1,320円"), ("pants", "ズボン・スカート", "550円", "880円"), ("dress", "ワンピース", "1,100円", "1,650円")]),
  ("コート・ダウン", [("coat", "コート", "1,650円", "2,420円"), ("down", "ダウンジャケット", "2,750円", "3,630円"), ("coat", "ダウンコート", "3,300円", "4,400円"), ("knit", "ニット・セーター", "770円", "1,100円")]),
  ("布団・毛布", [("futon", "布団（1枚）", "4,400円", "5,500円"), ("blanket", "毛布", "1,650円", "2,200円"), ("futon", "羽毛布団", "5,500円", "6,600円"), ("blanket", "ベッドパッド", "1,320円", "1,760円")]),
  ("その他", [("bag", "かばん（布製）", "2,200円", "3,300円"), ("hat", "帽子・マフラー", "440円", "660円"), ("stain", "シミ抜き（1か所）", "330円〜", "550円〜"), ("water", "撥水加工", "550円〜", "880円〜")]),
 ],
 price_note="料金と日数は表示例です（税込）。素材や汚れによって変わることがあります。",
 compare=[
  ("標準仕上げ", "ふだんの服に", ["洗い・プレス・ハンガー仕上げ", "仕上がりは2〜3日が目安", "日々のお洗濯に"], "仕事着・ふだん着・子どもの服"),
  ("上質仕上げ", "大切な日の一着に", ["襟・袖口・ボタンまわりを手で整える", "仕上がりは4〜6日が目安", "検品のうえ、袋に入れてお渡しします"], "礼服・ブランド品・思い出の服"),
 ],
 steps=[("受付・検品", "ポケットの中身、シミ、傷みを、その場で一緒に確認します。"), ("洗い", "素材と洗濯表示に合わせて、洗い方を決めます。"), ("シミ抜き", "落ちにくいシミは、結果を率直にお伝えします。"),
        ("仕上げ", "プレスをかけ、形を整えます。"), ("最終検品", "ボタン、ほつれ、シミの残りを確かめます。"), ("お渡し", "お受け取りの際に、仕上がりを一緒にご確認ください。")],
 services=[("保管", "季節のお洋服をお預かりします", "冬物を春から秋まで、お店でお預かりします。次の季節にお渡しします。", "表示例"),
           ("集配", "ご自宅までうかがいます", "布団など大きなお品は、市内に限り集荷にうかがいます。", "表示例"),
           ("お直し", "ボタン付け・すそ上げ", "簡単なお直しは、店頭で承ります。", "表示例")],
)

place = {
 "name": "あおばクリーニング", "name_kana": "あおばくりーにんぐ", "category": "クリーニング店", "genre": "その他/汎用",
 "address": "山形県山形市香澄町0-0-0（テスト用の架空店舗）", "area": "山形市",
 "phone": "023-000-0000", "phone_digits": "0230000000",
 "hours": [{"day": d, "text": "定休日" if d == "日" else ("9:00〜17:00" if d == "土" else "8:00〜19:00")} for d in "月火水木金土日"],
 "closed_days": "日曜日", "rating": 4.5, "review_count": 64,
 "review_points": ["仕上がりの日を紙に書いて渡してくれるという声", "シミのことを正直に説明してくれるという声", "朝8時から開いていて出勤前に寄れるという声"],
 "price_level": None, "website": None,
 "google_maps_url": "https://www.google.com/maps/search/?api=1&query=%E5%B1%B1%E5%BD%A2%E9%A7%85",
 "business_status": "OPERATIONAL", "sources": ["test_fixture"], "notes": "お手本用の架空店舗。店名・住所・電話・価格はすべて架空",
}

_U = "?auto=format&fit=crop&w=900&q=70"
IMG_SHIRT = "https://images.unsplash.com/photo-1584747144270-fd1549a9f6e8" + _U
IMG_HANGER = "https://images.unsplash.com/photo-1501677110325-0b08be6ad95c" + _U
_L = "Unsplash License（商用利用可・クレジット不要）"
IMAGES = [
 {"use": "トップ", "url": "img/hero-wide.webp, img/hero-tall.webp", "source": "Pexels", "page": "https://www.pexels.com/photo/10565603/", "license": "Pexels License（商用利用可・クレジット不要）"},
 {"use": "仕上げの比較", "url": IMG_SHIRT, "source": "Unsplash", "page": "https://unsplash.com/photos/white-and-brown-clothes-hanger-prm2twhXhF8", "license": _L},
 {"use": "サービス（保管）", "url": IMG_HANGER, "source": "Unsplash", "page": "https://unsplash.com/photos/white-textile-on-gray-wire-clothes-hanger-kh_yr3map2o", "license": _L},
]

# ---------------------------------------------------------------- 線画アイコン（24x24）
ICON = {
 "shirt": "M8 3 3 6l2 4 2-1v12h10V9l2 1 2-4-5-3q-1 3-4 3T8 3z", "tie": "M10 3h4l-1 4 2 11-3 3-3-3 2-11z",
 "suit": "M9 3 4 6v15h16V6l-5-3-3 6zM12 9v12", "jacket": "M9 3 4 7v14h16V7l-5-4-3 5zM12 8v13M8 14h2", "pants": "M7 3h10l1 18h-5l-1-9-1 9H6z",
 "dress": "M9 3h6l-1 6 5 12H5l5-12z", "coat": "M9 3 4 6v16h16V6l-5-3-3 4zM12 7v15M9 13h1M14 13h1", "down": "M6 5h12v16H6zM6 10h12M6 15h12M9 5l3 2 3-2",
 "knit": "M8 3 3 7l2 4 2-1v11h10V10l2 1 2-4-5-4q-1 3-4 3T8 3zM9 14h6", "futon": "M3 8h18v9H3zM3 12h18M8 8v9M16 8v9", "blanket": "M4 6h16v12H4zM8 6v12M4 10h16",
 "bag": "M5 8h14l-1 13H6zM9 8V6a3 3 0 0 1 6 0v2", "hat": "M4 16q0-8 8-8t8 8zM2 16h20", "stain": "M12 3q5 6 5 10a5 5 0 0 1-10 0q0-4 5-10z", "water": "M12 3q5 6 5 10a5 5 0 0 1-10 0q0-4 5-10zM10 14a2 2 0 0 0 2 2",
}
def ic(n, cls="ri"): return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true"><path d="{ICON.get(n, ICON["shirt"])}" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/></svg>'

# ---------------------------------------------------------------- 営業日の情報（計算カード用）
_DAYS = "日月火水木金土"
def _dow_info():
    out = {}
    for h in place["hours"]:
        i = _DAYS.index(h["day"]); t = h["text"]
        m = re.match(r"(\d+):", t)
        out[i] = None if (not m) else int(m.group(1))
    return out
DOW = _dow_info()

# ---------------------------------------------------------------- セクション
def _tabs():
    tabs = "".join(f'<button type="button" role="tab" aria-selected="{"true" if i == 0 else "false"}" data-t="{i}">{n}</button>' for i, (n, _) in enumerate(CONF["price_tabs"]))
    c1, c2 = CONF["cols"]
    panels = ""
    for i, (n, rows) in enumerate(CONF["price_tabs"]):
        r = "".join(f'<li>{ic(k)}<span class="pn">{nm}</span><span class="pv"><small>{c1}</small>{a}</span><span class="pv up"><small>{c2}</small>{b}</span></li>' for k, nm, a, b in rows)
        panels += f'<ul class="pl" role="tabpanel" data-p="{i}"{"" if i == 0 else " hidden"}>{r}</ul>'
    return sec("price", "price", h2("品目ごとの料金", "品目をお選びください。") + f'<div class="tabs" role="tablist">{tabs}</div>{panels}<p class="note">{CONF["price_note"]}</p>')

def _compare():
    cards = "".join(f'<article class="{"up" if i else ""}"><span class="tg">{t}</span><h3>{s}</h3><ul>{"".join(f"<li>{x}</li>" for x in pts)}</ul><p class="fit"><b>向いている服</b>{fit}</p></article>' for i, (t, s, pts, fit) in enumerate(CONF["compare"]))
    ph = photo(IMG_SHIRT, "ハンガーにかかったシャツのイメージ写真", 900, 600, "cmp-ph")
    return sec("finish", "finish", h2("仕上げの違い", "ご用途に合わせて、2つの仕上げをご用意しています。") + f'<div class="cmp-ph-w">{ph}</div><div class="cmp">{cards}</div><p class="cap">※写真はイメージです。仕上がりの違いは表示例です。</p>')

CARE = [  # 記号名, SVG内側, 意味, 家で？
 ("洗濯機OK", '<path d="M3 8h18l-2 11H5z M3 8l3-2 3 2 3-2 3 2 3-2 3 2" /><text x="12" y="17" font-size="7" text-anchor="middle" stroke="none" fill="currentColor">40</text>', "洗濯機で洗えます（水温40℃までが目安）。", "家で洗えます。ネットに入れ、おしゃれ着用の洗剤を使うと安心です。"),
 ("手洗い", '<path d="M3 8h18l-2 11H5z M3 8l3-2 3 2 3-2 3 2 3-2 3 2" /><path d="M9 15l2-4 2 3 2-3" />', "手洗いなら洗えます（30℃まで）。洗濯機は使えません。", "家で手洗いできます。押し洗いにして、ねじらないでください。"),
 ("洗濯不可", '<path d="M3 8h18l-2 11H5z M3 8l3-2 3 2 3-2 3 2 3-2 3 2" /><path d="M4 4l16 16M20 4 4 20" />', "家庭での洗濯はできません。", "お店に出してください。水で形がくずれることがあります。"),
 ("漂白不可", '<path d="M12 3 22 20H2z" /><path d="M6 6l12 12M18 6 6 18" />', "漂白剤は使えません。", "家では漂白しないでください。色がぬけることがあります。"),
 ("アイロン（中）", '<path d="M3 17h18v3H3zM4 17q1-8 8-8h8v8" /><circle cx="11" cy="13" r=".8" fill="currentColor"/><circle cx="14" cy="13" r=".8" fill="currentColor"/>', "中くらいの温度（150℃まで）でアイロンできます。", "当て布をすると安心です。形がくずれやすい服はお店へ。"),
 ("ドライ可", '<circle cx="12" cy="12" r="9" /><text x="12" y="16" font-size="10" text-anchor="middle" stroke="none" fill="currentColor">P</text>', "ドライクリーニングができます。", "お店に出すのがおすすめです。家で洗うと縮むことがあります。"),
 ("ドライ不可", '<circle cx="12" cy="12" r="9" /><path d="M5 5l14 14M19 5 5 19" />', "ドライクリーニングはできません。", "水洗いの表示があるか確かめて、お店で相談してください。"),
 ("乾燥機不可", '<rect x="3" y="3" width="18" height="18" /><circle cx="12" cy="12" r="6" /><path d="M5 5l14 14M19 5 5 19" />', "タンブル乾燥（乾燥機）は使えません。", "自然乾燥にしてください。縮みの原因になります。"),
]
def _care():
    b = "".join(f'<button type="button" class="cb" role="tab" aria-selected="{"true" if i == 0 else "false"}" data-c="{i}"><svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round">{s}</svg><span>{n}</span></button>' for i, (n, s, m, h) in enumerate(CARE))
    return sec("care", "care", h2("洗濯表示の早見", "お洋服のタグの記号を、選んでご確認いただけます。") + f'<div class="cbs" role="tablist">{b}</div><div class="cres" aria-live="polite"><b id="cm">{CARE[0][2]}</b><p id="ch">{CARE[0][3]}</p></div><p class="note">目安です。迷ったら、タグごとお店に持ってきてください。</p>')

def _stain():
    return sec("stain", "stain", h2("シミ抜きのイメージ", "つまみを動かすと、シミが薄くなる様子をご覧いただけます。") +
      '<div class="sl"><div class="cloth"><i class="s1"></i><i class="s2"></i><i class="s3"></i></div><input type="range" id="sr" min="0" max="100" value="0" aria-label="シミの消え方（イメージ）"><div class="sl-l"><span>お預かりの時</span><span>シミ抜きのあと</span></div></div>'
      '<p class="cap">※イメージです。実際には、シミの種類や時間によって、とれない場合があります。</p>')

def _steps():
    li = "".join(f'<li><span class="n">{i+1}</span><div><b>{a}</b><p>{b}</p></div></li>' for i, (a, b) in enumerate(CONF["steps"]))
    return sec("flow2", "flow2", h2("受付からお渡しまで", "6つの工程を、ひとつずつ丁寧に進めます。") + f'<ol class="tl">{li}</ol>')

def _services():
    cards = ""
    for i, (t, s, d, tag) in enumerate(CONF["services"]):
        top = photo(IMG_HANGER, "ハンガーの白い布のイメージ写真", 900, 600, "sv-ph") if i == 0 else f'<div class="sv-ic">{ic(["shirt","bag","tie"][i % 3], "sv-svg")}</div>'
        cards += f'<article>{top}<span class="tg">{tag}</span><h3>{t}</h3><b>{s}</b><p>{d}</p></article>'
    return sec("svc", "menu", h2("そのほかのサービス", "お客様のご都合に合わせた、お預かりのかたちです。") + f'<div class="svg3">{cards}</div><p class="cap">※写真はイメージです。</p>')

sections = [
  _tabs(), _compare(),
  *( [_care()] if SHOW_CARE else [] ),
  *( [_stain()] if SHOW_STAIN else [] ),
  _steps(), _services(),
  greeting("ごあいさつ", ["大切なお洋服を、お預かりしています。", "シミが落ちるかどうかは、", "お預かりの際に率直にお伝えします。", "どうぞお気軽にご相談ください。"], "店主", "青葉 和夫", None, vertical=False),
  review(place, ["仕上がり日を紙で", "シミの説明が正直", "朝8時から"]),
  reserve("集荷・お届けの予約", "布団など大きなお品は、集荷にうかがいます（市内）。", mode="people", line_text="仕上がりのお知らせや、衣替えのご案内をお届けします。"),
  news([("12月01日", "年末は12月30日まで承ります。"), ("11月15日", "冬物のお預かりを承っています。"), ("11月01日", "布団の集荷を始めました。")], "定休日（日曜）"),
  faq([("シミはとれますか？", "シミの種類や経過時間によります。お預かりの際に拝見して、お伝えします。"), ("急ぎでお願いできますか？", None), ("仕上がり品はいつまで預かってもらえますか？", "1か月まで、お取りおきします。"),
       ("革やダウンも出せますか？", "お出しいただけます。品物を拝見して、料金をお伝えします。"), ("カードや電子マネーは使えますか？", None), ("駐車場はありますか？", "店の前に2台あります。")]),
  access(place, "JR山形駅東口から歩いて5分", "%E5%B1%B1%E5%BD%A2%E9%A7%85", title="営業時間・アクセス"),
]

# ---------------------------------------------------------------- トップ（THEMEで差し替え）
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
    html = _cal_to_access(html)
    P = G["place"]
    HI = G.get("hero_img") or {"wide": "img/hero-wide.webp", "tall": "img/hero-tall.webp"}
    chips = "".join(f'<button type="button" role="radio" aria-checked="{"true" if i == 0 else "false"}" data-d="{d}">{n}</button>' for i, (n, d) in enumerate(CONF["calc_items"]))
    dow = json.dumps(DOW)
    hero = (f'<header class="fv hx" id="top"><div class="hxw"><div class="hxt">'
      f'<p class="area">{G["area_line"]}</p><h1><small>{P["name"]}</small><span class="hl">{CONF["headline"]}</span></h1><p class="catch">{CONF["sub"]}</p></div>'
      f'<div class="hxph"><picture class="fv-bg"><source media="(max-width:700px)" srcset="{HI.get("tall") or HI["wide"]}"><img src="{HI["wide"]}" alt="{HI.get("alt") or P["name"] + "のイメージ写真"}" width="1600" height="900" fetchpriority="high" decoding="async"></picture></div>'
      f'<div class="calc" id="calc" data-dow=\'{dow}\'><h2>{CONF["calc_title"]}</h2><div class="cch" role="radiogroup" aria-label="出すもの">{chips}</div>'
      '<p class="cout" aria-live="polite"><span id="cd">—</span><small id="ct"></small></p><p class="cn">表示例です。お預かりの時にあらためてお伝えします。</p></div>'
      '<p class="status" id="status" role="status"><span class="dot"></span><span id="status-text">営業時間を確認しています</span></p>'
      f'<div class="btns"><a class="btn acc" href="tel:{P["phone_digits"]}">電話する　{P["phone"]}</a><a class="btn line" href="#price">料金を見る</a></div>'
      '<p class="cap">※写真はイメージです。ご契約後、お店の写真に差し替えます。</p></div></header>')
    return re.sub(r'<header class="fv.*?</header>', lambda m: hero, html, count=1, flags=re.S)

C = dict(main="#0F4C4A", main2="#176360", paper="#F7FBFD", wood="#E6F4FA", acc="#2F7F86", ink="#14302F", gold="#8FC3D1", line="#D3E6EE", on="#F7FBFD", sub="#556B72")
G = dict(
 place=place, title_genre="クリーニング・シミぬき・布団", description="山形駅近くの「あおばクリーニング」。朝8時から。料金と仕上がり日を、その場で紙に書いてお渡しします。",
 fonts_href="https://fonts.googleapis.com/css2?family=Shippori+Mincho+B1:wght@500;700&family=BIZ+UDPGothic:wght@400;700&display=swap",
 font_head='"Shippori Mincho B1",serif', font_body='"BIZ UDPGothic",sans-serif', name_weight=700, colors=C, radius="14px", rv_menu=False,
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs="", area_line="山形駅から歩いて5分　朝8時から", name_small="クリーニング", name_big="あおば",
 catch="料金と仕上がり日を、<br>その場でお伝えします。", hero="", btn2=("#price", "料金を見る"), fixed2=("#price", "料金"),
 nav=[("#price", "料金", "bag"), ("#finish", "仕上げ", "menu"), ("#flow2", "流れ", "first"), ("#access", "アクセス", "pin")],
 share_title="あおばクリーニング（山形）", schema="DryCleaningOrLaundry", sections=sections,
 css="""
body{background:#fff;color:#14302F}
.fv.hx{background:linear-gradient(180deg,#fff 0%,#EAF6FB 100%);color:#14302F;overflow:hidden}
.hx .hxw{max-width:1120px;margin:0 auto;padding:26px 16px 22px;display:grid;gap:16px}
.hx .area{font-size:13px;letter-spacing:.12em;color:#556B72;opacity:1}
.hx h1{font-family:"Shippori Mincho B1",sans-serif;font-weight:700;letter-spacing:.02em;line-height:1.3;text-align:left}
.hx h1 small{display:block;font-size:14px;letter-spacing:.2em;font-weight:700;color:#176360;margin-bottom:8px}
.hx h1 .hl{display:block;font-size:clamp(30px,8.6vw,54px);color:#0F4C4A;word-break:keep-all;text-wrap:balance}
.hx .catch{font-size:15px;color:#14302F;margin:0;text-align:left}
.hx .hxph{position:relative;border-radius:28px;overflow:hidden;aspect-ratio:4/3;box-shadow:0 18px 40px rgba(15,76,74,.16)}
.hx .hxph .fv-bg,.hx .hxph img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}
.hx .hxph img{width:100%;height:100%;object-fit:cover;display:block}
.hx .calc{background:#fff;border:2px solid #BFE0EC;border-radius:22px;padding:16px;box-shadow:0 10px 28px rgba(15,76,74,.10)}
.hx .calc h2{font:700 18px "Shippori Mincho B1",sans-serif;margin:0 0 10px;color:#0F4C4A}
.hx .cch{display:flex;flex-wrap:wrap;gap:8px}
.hx .cch button{min-height:44px;padding:0 16px;border-radius:99px;border:2px solid #BFE0EC;background:#F7FBFD;font:700 15px "BIZ UDPGothic",sans-serif;color:#0F4C4A;cursor:pointer}
.hx .cch button[aria-checked=true]{background:#0F4C4A;border-color:#0F4C4A;color:#fff}
.hx .cout{margin:12px 0 0;background:#E6F4FA;border-radius:14px;padding:12px 14px;line-height:1.4}
.hx .cout span{display:block;font:700 clamp(20px,6vw,26px) "Shippori Mincho B1",sans-serif;color:#0F4C4A}
.hx .cout small{display:block;color:#556B72;font-size:13px}
.hx .cn{font-size:12px;color:#556B72;margin:8px 0 0}
.hx .status{background:#fff;border:1px solid #D3E6EE;color:#14302F;justify-self:start}
.hx .btns{justify-content:flex-start!important}
.hx .btn.acc{background:#0F4C4A;color:#fff}.hx .btn.line{color:#0F4C4A;border-color:#0F4C4A}
.hx .cap{color:#556B72;text-align:left!important;padding:0}
@media(min-width:900px){.hx .hxw{grid-template-columns:1.05fr 1fr;grid-template-areas:"t p" "c p" "s p" "b p" "k p";align-items:center;gap:18px 40px;padding:56px 24px}
.hx .hxt{grid-area:t}.hx .hxph{grid-area:p;aspect-ratio:4/5}.hx .calc{grid-area:c}.hx .status{grid-area:s}.hx .btns{grid-area:b}.hx .hxw>.cap{grid-area:k}}
.hx .wrap{display:block!important}
/* 共通 */
section{--ink:#14302F}
.price,.finish,.care,.stain,.flow2,.svc{background:#fff}.finish,.stain,.svc{background:#F4FAFC}
.tabs{display:flex;gap:8px;overflow-x:auto;padding:4px 2px 10px;margin-top:16px;scrollbar-width:none}.tabs::-webkit-scrollbar{display:none}
.tabs button{flex:none;min-height:44px;padding:0 16px;border-radius:99px;border:2px solid #BFE0EC;background:#fff;font:700 15px "BIZ UDPGothic",sans-serif;color:#0F4C4A;cursor:pointer}
.tabs button[aria-selected=true]{background:#0F4C4A;color:#fff;border-color:#0F4C4A}
.pl{list-style:none;margin:0;padding:0;display:grid;gap:8px}.pl[hidden]{display:none}
.pl li{display:grid;grid-template-columns:28px 1fr auto auto;gap:6px 10px;align-items:center;background:#F7FBFD;border:1px solid #D3E6EE;border-radius:14px;padding:10px 12px}
.pl .ri{width:26px;height:26px;color:#176360}.pl .pn{font-weight:700;line-height:1.35}
.pl .pv{text-align:right;font:700 16px "Shippori Mincho B1",sans-serif;color:#0F4C4A;white-space:nowrap}.pl .pv small{display:block;font:400 10px "BIZ UDPGothic",sans-serif;color:#556B72}
.pl .pv.up{color:#176360;border-left:1px solid #D3E6EE;padding-left:10px}
@media(max-width:420px){.pl li{grid-template-columns:24px 1fr auto auto;padding:10px 8px;gap:4px 6px}.pl .pv{font-size:14px}}
.note{font-size:13px;color:#556B72;margin-top:12px}
.cmp-ph-w{border-radius:22px;overflow:hidden;margin:16px 0;max-height:260px}.cmp-ph{width:100%;height:100%;max-height:260px;object-fit:cover;display:block}
.cmp{display:grid;gap:14px}@media(min-width:760px){.cmp{grid-template-columns:1fr 1fr}}
.cmp article,.svg3 article{background:#fff;border:2px solid #D3E6EE;border-radius:22px;padding:20px 18px}
.cmp article.up{background:#0F4C4A;color:#fff;border-color:#0F4C4A}
.tg{display:inline-block;font-size:12px;font-weight:700;padding:3px 12px;border-radius:99px;background:#E6F4FA;color:#0F4C4A}.cmp .up .tg{background:#7EC4D6;color:#0F4C4A}
.cmp h3,.svg3 h3{font:700 21px "Shippori Mincho B1",sans-serif;margin:10px 0 8px}
.cmp ul{margin:0;padding-left:1.2em;line-height:1.9}.cmp .fit{margin:12px 0 0;padding-top:10px;border-top:1px dashed currentColor;font-size:14px}.cmp .fit b{display:block;font-size:12px;opacity:.75}
.cbs{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-top:16px}
.cb{display:flex;flex-direction:column;align-items:center;gap:4px;min-height:84px;padding:8px 2px;border:2px solid #BFE0EC;border-radius:14px;background:#fff;color:#0F4C4A;font:700 11px "BIZ UDPGothic",sans-serif;cursor:pointer}
.cb svg{width:34px;height:34px}.cb[aria-selected=true]{background:#0F4C4A;color:#fff;border-color:#0F4C4A}
.cres{background:#E6F4FA;border-radius:16px;padding:14px 16px;margin-top:12px}.cres b{display:block;font-size:17px;color:#0F4C4A}.cres p{margin:6px 0 0}
.sl{margin-top:16px}.cloth{position:relative;height:200px;border-radius:20px;background:repeating-linear-gradient(45deg,#F7FBFD 0 6px,#EAF2F6 6px 7px),#F7FBFD;border:2px solid #D3E6EE;overflow:hidden;--o:1}
.cloth i{position:absolute;border-radius:50%;background:radial-gradient(circle,rgba(110,70,40,.75),rgba(150,100,60,.35) 60%,transparent 72%);opacity:var(--o);filter:blur(1px)}
.cloth .s1{width:90px;height:80px;left:18%;top:26%}.cloth .s2{width:56px;height:50px;left:56%;top:48%}.cloth .s3{width:34px;height:30px;left:72%;top:16%}
#sr{width:100%;margin:14px 0 4px;accent-color:#0F4C4A;height:32px}.sl-l{display:flex;justify-content:space-between;font-size:13px;color:#556B72}
.tl{list-style:none;margin:18px 0 0;padding:0;position:relative}.tl::before{content:"";position:absolute;left:19px;top:8px;bottom:8px;width:2px;background:#BFE0EC}
.tl li{display:flex;gap:14px;padding:0 0 18px;position:relative}.tl .n{flex:none;width:40px;height:40px;border-radius:50%;background:#0F4C4A;color:#fff;display:grid;place-items:center;font:700 17px "Shippori Mincho B1",sans-serif;z-index:1}
.tl b{font-size:17px}.tl p{margin:2px 0 0;color:#556B72}
.svg3{display:grid;gap:14px;margin-top:16px}@media(min-width:760px){.svg3{grid-template-columns:repeat(3,1fr)}}
.sv-ph{width:100%;height:150px;object-fit:cover;border-radius:14px;display:block;margin-bottom:10px}
.sv-ic{height:150px;border-radius:14px;background:#E6F4FA;display:grid;place-items:center;margin-bottom:10px;color:#176360}.sv-svg{width:64px;height:64px}
.svg3 p{margin:6px 0 0}.svg3 b{color:#176360}
@media(prefers-reduced-motion:no-preference){.cb,.tabs button,.cch button{transition:background .2s,color .2s}}

/* 第3ラウンド：泡・水・ハンガーの飾り（薄く・端に寄せ・本文の下） */
section{padding:70px 0}
section>.wrap{position:relative;z-index:1}
section::before,section::after{content:"";position:absolute;pointer-events:none;z-index:0}
.price{background:linear-gradient(180deg,#fff,#F1F9FC)}
.price::before{right:-60px;top:20px;width:220px;height:220px;border-radius:50%;background:radial-gradient(circle at 35% 35%,rgba(126,196,214,.35),rgba(126,196,214,0) 70%)}
.price::after{left:-30px;bottom:30px;width:120px;height:120px;border-radius:50%;background:radial-gradient(circle at 40% 40%,rgba(42,157,184,.18),rgba(42,157,184,0) 70%)}
.finish{background:#E6F4FA}
.finish::before{left:0;right:0;top:0;height:22px;opacity:.5;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='60' height='22'%3E%3Cpath d='M0 11q15-12 30 0t30 0' fill='none' stroke='%232A9DB8' stroke-width='1.5'/%3E%3C/svg%3E") repeat-x}
.care{background:#fff}
.care::before{right:8px;top:14px;width:90px;height:60px;opacity:.28;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 80 50'%3E%3Cpath d='M40 14q0-8 7-8t7 7q0 5-14 10L6 44h68L40 24' fill='none' stroke='%23176360' stroke-width='2' stroke-linejoin='round'/%3E%3C/svg%3E") center/contain no-repeat}
.stain{background:#0F4C4A;color:#fff}
.stain h2,.stain .lead,.stain .cap,.stain .sl-l{color:#fff}
.stain::before{left:6%;top:30px;width:90px;height:90px;border-radius:50%;background:radial-gradient(circle at 35% 35%,rgba(255,255,255,.22),rgba(255,255,255,0) 70%)}
.stain::after{right:5%;bottom:40px;width:60px;height:60px;border-radius:50%;background:radial-gradient(circle at 35% 35%,rgba(126,196,214,.3),rgba(126,196,214,0) 70%)}
.flow2{background:#F7FBFD;background-image:radial-gradient(rgba(42,157,184,.12) 1.5px,transparent 1.5px);background-size:22px 22px}
.svc{background:linear-gradient(180deg,#E6F4FA,#F4FAFC)}
.svc::after{right:6px;bottom:6px;width:120px;height:80px;opacity:.25;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 90 70'%3E%3Cpath d='M10 12h70v48H10zM10 28h70M10 44h70M45 12v48' fill='none' stroke='%23176360' stroke-width='2'/%3E%3C/svg%3E") center/contain no-repeat}
.hx::before{content:"";position:absolute;right:-70px;top:-50px;width:260px;height:260px;border-radius:50%;background:radial-gradient(circle at 35% 35%,rgba(126,196,214,.35),rgba(126,196,214,0) 70%);pointer-events:none}
.hx .hxw{position:relative;z-index:1}
@media(prefers-reduced-motion:no-preference){.price::before,.stain::before{animation:fl 9s ease-in-out infinite alternate}@keyframes fl{to{transform:translateY(-12px)}}}

/* 第4ラウンド：無地ゼロ・余白詰め・見出し飾り */
section{padding:40px 0!important;counter-increment:sec}
@media(min-width:760px){section{padding:56px 0!important}}
body{counter-reset:sec}
section .wrap>h2{margin-top:0;margin-bottom:6px}
section .wrap>.lead{margin-top:4px;margin-bottom:0}
section h2::before{display:table;margin:0 auto 8px;padding:3px 12px 3px 28px;border-radius:99px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 20'%3E%3Cpath d='M8 1q6 7 6 11a6 6 0 0 1-12 0q0-4 6-11z' fill='%232A9DB8'/%3E%3C/svg%3E") 8px center/12px 15px no-repeat,#fff;border:1.5px solid #7EC4D6;font:700 12px "BIZ UDPGothic",sans-serif;letter-spacing:.14em;color:#176360}
.dark h2::before,.stain h2::before{background-color:#E6F4FA}
.price h2::before{content:"01  PRICE"}.finish h2::before{content:"02  FINISH"}.care h2::before{content:"03  CARE LABEL"}.stain h2::before{content:"04  STAIN"}
.flow2 h2::before{content:"05  FLOW"}.svc h2::before{content:"06  SERVICE"}.rep h2::before{content:"07  VOICE"}.rv h2::before{content:"08  RESERVE"}
.faq h2::before{content:"09  Q&A"}.access h2::before{content:"10  ACCESS"}
.tabs{margin-top:10px}.cbs,.sl,.tl,.svg3,.cmp{margin-top:12px}.cmp-ph-w{margin:12px 0}.tl li{padding-bottom:12px}
section.price{background:radial-gradient(circle at 90% 14%,rgba(42,157,184,.30) 0 48px,transparent 50px),radial-gradient(circle at 80% 30%,rgba(126,196,214,.45) 0 22px,transparent 24px),radial-gradient(circle at 8% 88%,rgba(42,157,184,.26) 0 64px,transparent 66px),radial-gradient(circle at 18% 70%,rgba(126,196,214,.4) 0 16px,transparent 18px),linear-gradient(180deg,#fff,#C9E8F3)}
section.finish{background:repeating-linear-gradient(90deg,rgba(15,76,74,.12) 0 2px,transparent 2px 16px),linear-gradient(180deg,#DCF0F8,#EAF6FB)}
section.care{background:radial-gradient(rgba(15,76,74,.25) 2.2px,transparent 2.6px) 0 0/20px 20px,#F2FAFC}
section.stain{background:radial-gradient(circle at 12% 20%,transparent 0 34px,rgba(255,255,255,.28) 35px 37px,transparent 38px),radial-gradient(circle at 88% 78%,transparent 0 50px,rgba(126,196,214,.4) 51px 54px,transparent 55px),radial-gradient(circle at 70% 14%,rgba(255,255,255,.18) 0 14px,transparent 16px),linear-gradient(160deg,#0F4C4A,#176360)}
section.flow2{background:linear-gradient(rgba(42,157,184,.22) 1px,transparent 1px) 0 0/26px 26px,linear-gradient(90deg,rgba(42,157,184,.22) 1px,transparent 1px) 0 0/26px 26px,#fff}
section.svc{background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='80' height='24'%3E%3Cpath d='M0 12q20-14 40 0t40 0' fill='none' stroke='%232A9DB8' stroke-opacity='.35' stroke-width='2'/%3E%3C/svg%3E") 0 8px/80px 24px repeat-x,url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='80' height='24'%3E%3Cpath d='M0 12q20-14 40 0t40 0' fill='none' stroke='%232A9DB8' stroke-opacity='.35' stroke-width='2'/%3E%3C/svg%3E") 0 calc(100% - 30px)/80px 24px repeat-x,linear-gradient(180deg,#BFE3F0,#E6F4FA)}
section.rep{background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='80' height='24'%3E%3Cpath d='M0 12q20-14 40 0t40 0' fill='none' stroke='%23fff' stroke-opacity='.22' stroke-width='2'/%3E%3C/svg%3E") 0 12px/80px 24px repeat-x,radial-gradient(circle at 90% 85%,rgba(126,196,214,.3) 0 70px,transparent 72px),linear-gradient(135deg,#0F4C4A,#1d7570)!important;color:#fff}
section.rv{background:repeating-linear-gradient(135deg,rgba(42,157,184,.16) 0 10px,transparent 10px 24px),#E2F2F8}
section.news{background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='80' height='24'%3E%3Cpath d='M0 12q20-14 40 0t40 0' fill='none' stroke='%232A9DB8' stroke-opacity='.35' stroke-width='2'/%3E%3C/svg%3E") 0 100%/80px 24px repeat-x,url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='80' height='24'%3E%3Cpath d='M0 12q20-14 40 0t40 0' fill='none' stroke='%232A9DB8' stroke-opacity='.35' stroke-width='2'/%3E%3C/svg%3E") 0 calc(100% - 20px)/80px 24px repeat-x,linear-gradient(180deg,#fff,#EAF6FB)}
section.faq{background:linear-gradient(90deg,rgba(42,157,184,.14) 50%,transparent 50%) 0 0/36px 36px,linear-gradient(rgba(42,157,184,.14) 50%,transparent 50%) 0 0/36px 36px,#F7FBFD}
section.access{background:linear-gradient(rgba(255,255,255,.12) 1px,transparent 1px) 0 0/28px 28px,linear-gradient(90deg,rgba(255,255,255,.12) 1px,transparent 1px) 0 0/28px 28px,linear-gradient(160deg,#14302F,#0F4C4A)!important;color:#fff}
section::before,section::after{display:none}
.hx h1,.hx .hxw{margin-top:0}
.hx .hxw{padding-top:18px;padding-bottom:16px;gap:12px}

/* 第5ラウンド：上質化（書体・配色・細部の統一） */
:root{--hr:1px solid #D3E4EA;--rad:14px;--shd:0 10px 30px rgba(15,76,74,.07);--g:#0F4C4A;--g2:#176360;--bl:#E6F4FA;--mut:#5A6F75}
body{font-family:"BIZ UDPGothic",sans-serif;line-height:1.9;letter-spacing:.03em;color:#1B3534;font-feature-settings:"palt" 0}
h1,h2,h3{font-family:"Shippori Mincho B1",serif;font-weight:700;letter-spacing:.06em}
section h2{font-size:clamp(22px,6vw,30px);line-height:1.5;text-align:center;color:var(--g);word-break:keep-all;overflow-wrap:anywhere;text-wrap:balance}
section h2::after{content:"";display:block;width:36px;height:1px;background:#8FC3D1;margin:12px auto 0}
section .lead{text-align:center;font-size:14px;color:var(--mut);line-height:1.9;text-wrap:balance;word-break:keep-all;overflow-wrap:anywhere}
section p,section li{text-wrap:pretty;overflow-wrap:anywhere}
h3{font-size:19px;line-height:1.5}
.cap,.note{font-size:12px;color:var(--mut);letter-spacing:.04em}
section h2::before{display:table;margin:0 auto 10px;padding:0 0 0 17px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 20'%3E%3Cpath d='M8 1q6 7 6 11a6 6 0 0 1-12 0q0-4 6-11z' fill='%235FA8B8'/%3E%3C/svg%3E") 0 50%/9px 12px no-repeat!important;border:0!important;border-radius:0;font:500 11px "BIZ UDPGothic",sans-serif;letter-spacing:.28em;color:var(--g2)}
.dark h2::before,.stain h2::before,.rep h2::before,.access h2::before{background-color:transparent!important;color:#BFE0EC}
.stain h2,.rep h2,.access h2{color:#fff}
.price h2::before{content:"01 ／ PRICE"}.finish h2::before{content:"02 ／ FINISH"}.care h2::before{content:"03 ／ CARE LABEL"}.stain h2::before{content:"04 ／ STAIN"}
.flow2 h2::before{content:"05 ／ FLOW"}.svc h2::before{content:"06 ／ SERVICE"}.rep h2::before{content:"07 ／ VOICE"}.rv h2::before{content:"08 ／ RESERVE"}
.faq h2::before{content:"09 ／ Q&A"}.access h2::before{content:"10 ／ ACCESS"}
.tag,.tg{font-size:11px;font-weight:400;letter-spacing:.12em;padding:2px 12px;border-radius:99px;background:transparent;border:1px solid #9CC9D6;color:var(--g2)}
.cmp .up .tg{background:transparent;color:#CFE8EF;border-color:rgba(207,232,239,.6)}
/* 背景：同じ主張で彩度を下げる */
section.price{background:radial-gradient(circle at 92% 12%,rgba(95,168,184,.20) 0 52px,transparent 54px),radial-gradient(circle at 6% 90%,rgba(95,168,184,.16) 0 70px,transparent 72px),radial-gradient(circle at 80% 32%,rgba(143,195,209,.28) 0 18px,transparent 20px),linear-gradient(180deg,#fff,#DCEEF4)}
section.finish{background:repeating-linear-gradient(90deg,rgba(15,76,74,.07) 0 1px,transparent 1px 18px),linear-gradient(180deg,#E3F1F6,#F0F8FA)}
section.care{background:radial-gradient(rgba(15,76,74,.16) 1.6px,transparent 2px) 0 0/22px 22px,#F4FAFB}
section.flow2{background:linear-gradient(rgba(15,76,74,.10) 1px,transparent 1px) 0 0/28px 28px,linear-gradient(90deg,rgba(15,76,74,.10) 1px,transparent 1px) 0 0/28px 28px,#fff}
section.rv{background:repeating-linear-gradient(135deg,rgba(15,76,74,.07) 0 1px,transparent 1px 14px),#E6F2F6}
section.faq{background:linear-gradient(90deg,rgba(15,76,74,.07) 50%,transparent 50%) 0 0/36px 36px,linear-gradient(rgba(15,76,74,.07) 50%,transparent 50%) 0 0/36px 36px,#F8FBFC}
section.stain,section.rep,section.access{color:#F2F9FB}
/* 罫線・影・角丸を統一 */
.pl li,.cmp article,.svg3 article,.cres,.hx .calc,.faq details,.rv-box,.line-box,.cal,.cb,.tabs button,.cch button{border-width:1px!important;border-color:#CFE3EA}
.pl li{border-radius:var(--rad);background:#fff;box-shadow:none}
.cmp article,.svg3 article,.hx .calc,.rv-box,.line-box,.cal{border-radius:var(--rad);box-shadow:var(--shd)}
.cmp article.up{border-color:var(--g);background:linear-gradient(160deg,#0F4C4A,#165A57)}
.cmp li{line-height:1.9}
.cres{border-radius:var(--rad);background:#fff;border:1px solid #CFE3EA}
.faq details{border-radius:var(--rad);box-shadow:none;background:#fff}
.faq summary{line-height:1.7;font-weight:500}
.faq summary::after{color:var(--g2);font-weight:400}
.cmp-ph-w,.sv-ph,.sv-ic,.hx .hxph{border-radius:var(--rad)}
.cmp-ph-w{max-height:none;aspect-ratio:3/2;max-height:280px}.cmp-ph,.sv-ph{aspect-ratio:3/2;height:auto;max-height:280px;filter:saturate(.85) contrast(.98) brightness(1.02)}
.sv-ph,.sv-ic{height:auto;aspect-ratio:3/2}
.hx .hxph{box-shadow:var(--shd);aspect-ratio:4/3}.hx .hxph img{filter:saturate(.9) brightness(1.02)}
.hx .calc{border:1px solid #CFE3EA}
.hx .calc h2{font-size:17px;text-align:left}.hx .calc h2::before,.hx .calc h2::after{display:none}
.hx h1 .hl{font-weight:700;letter-spacing:.06em;line-height:1.5;font-size:clamp(27px,7.6vw,46px)}
.hx h1 small{font-family:"BIZ UDPGothic",sans-serif;font-weight:400;letter-spacing:.3em;font-size:13px}
.hx .area{letter-spacing:.14em;font-size:12px}
.hx .cout span{font-weight:700;letter-spacing:.06em}
.tabs button,.hx .cch button,.cb{border-radius:99px;font-weight:400;border:1px solid #BCD9E3;white-space:nowrap}
.cb{border-radius:var(--rad);white-space:normal;font-size:12px}
.tabs button[aria-selected=true],.hx .cch button[aria-checked=true],.cb[aria-selected=true]{background:var(--g);border-color:var(--g);color:#fff}
.pl .pn{font-weight:400}.pl .pv{font-weight:700;letter-spacing:.04em}
.tl::before{width:1px;background:#9CC9D6}.tl .n{width:38px;height:38px;font-weight:500;background:#fff;color:var(--g);border:1px solid var(--g)}
.tl b{font-family:"Shippori Mincho B1",serif;font-weight:700;font-size:17px;letter-spacing:.06em}
.btn,.hx .btn,.lbtn,#rv-go{border-radius:99px;min-height:52px;font-weight:500;letter-spacing:.08em;box-shadow:none}
.hx .btn.acc{background:var(--g);box-shadow:none}.hx .btn.line{border-width:1px;border-color:var(--g)}
@media(hover:hover){.btn,.hx .btn,.tabs button,.cb,.cch button{transition:background .25s,color .25s,border-color .25s}.hx .btn.acc:hover{background:#0B3B39}.tabs button:hover:not([aria-selected=true]),.cb:hover:not([aria-selected=true]){border-color:var(--g)}}
.fixed{box-shadow:0 8px 28px rgba(15,76,74,.18)}
.fixed a{font-weight:500;letter-spacing:.06em}
.rep .score .n,.rep b{font-family:"Shippori Mincho B1",serif}
.rep .points>div{border-color:rgba(255,255,255,.25)!important;box-shadow:none}
footer{letter-spacing:.06em;line-height:1.9}
/* 控えめな表示アニメーション（JSが動いた時だけ隠す） */
.rvj section .wrap>*{opacity:0;transform:translateY(12px);transition:opacity .6s ease,transform .6s ease}
.rvj section .wrap>*.in{opacity:1;transform:none}
@media(prefers-reduced-motion:reduce){.rvj section .wrap>*{opacity:1;transform:none;transition:none}}
@media(max-width:420px){section h2{font-size:22px}.hx h1 .hl{font-size:27px}.faq summary{font-size:15px}}
@media(prefers-reduced-motion:reduce){*{animation:none!important}}
""",
 js="""(function(){var m=window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches;if(m||!("IntersectionObserver" in window))return;
var els=[].slice.call(document.querySelectorAll("section .wrap>*"));document.documentElement.classList.add("rvj");
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add("in");io.unobserve(e.target)}})},{rootMargin:"0px 0px -6%% 0px",threshold:.05});
els.forEach(function(e){io.observe(e)});setTimeout(function(){els.forEach(function(e){e.classList.add("in")})},5000)})();
(function(){
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],W="日月火水木金土";
const c=$("#calc");if(c){const dow=JSON.parse(c.dataset.dow),bs=$$("#calc .cch button");
function run(){const b=bs.find(x=>x.getAttribute("aria-checked")==="true");if(!b)return;const n=+b.dataset.d;
const d=new Date(Date.now()+9*36e5);let k=0,g=0;while(k<n&&g++<60){d.setUTCDate(d.getUTCDate()+1);if(dow[d.getUTCDay()]!=null)k++}
while(dow[d.getUTCDay()]==null&&g++<80)d.setUTCDate(d.getUTCDate()+1);
$("#cd").textContent=`${d.getUTCMonth()+1}月${d.getUTCDate()}日（${W[d.getUTCDay()]}）`;$("#ct").textContent=`の${dow[d.getUTCDay()]}時から受け取れます（今日出した場合）`}
bs.forEach(b=>b.onclick=()=>{bs.forEach(x=>x.setAttribute("aria-checked",x===b));run()});run()}
const tb=$$(".tabs button"),pl=$$(".pl");tb.forEach((b,i)=>b.onclick=()=>{tb.forEach(x=>x.setAttribute("aria-selected",x===b));pl.forEach((p,j)=>p.hidden=i!==j)});
const CM=%s,cb=$$(".cb");cb.forEach((b,i)=>b.onclick=()=>{cb.forEach(x=>x.setAttribute("aria-selected",x===b));$("#cm").textContent=CM[i][0];$("#ch").textContent=CM[i][1]});
const sr=$("#sr");if(sr)sr.oninput=()=>{document.querySelector(".cloth").style.setProperty("--o",(1-sr.value/100).toFixed(2))};
})();""" % json.dumps([[m, h] for n, s, m, h in CARE], ensure_ascii=False),
)
