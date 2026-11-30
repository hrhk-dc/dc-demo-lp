"""実店舗デモ：demo-lp/2026-11-30/toda-ramen-base-nagomi-k7m2（お手本 genres/ramen.py から作成）
文章はすべてお店に合わせて書き換えること。お手本の架空店舗の内容を残さない。
トップ画像：Geminiで作った画像を OUT/img/hero-wide.webp（16:9）・hero-tall.webp（縦長）に置くと自動で使う。
ほかの写真：photo("https://images.unsplash.com/…", "説明") を svg の代わりに渡す（出典は place.json の images）。
SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""
from engine import *

SLUG, LABEL, GROUP, ORDER = "food-ramen", "ラーメン・中華そば", "飲食店", 30
RESEARCH = ["一蘭（オーダー用紙）", "一風堂（期間限定・替玉）", "中華そば 勝本", "中華そば You Lee", "ほっこり中華そば もつけ", "中華そば らんまん",
            "中華そば 一星", "幸ちゃんラーメン", "七八（社内参考画像）", "麺屋時茂（DCデモ）"]

import json, pathlib
OUT = "demo-lp/2026-11-30/toda-ramen-base-nagomi-k7m2"
TEMPLATE = "ramen"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))

rai = "".join(f'<path d="M{x} 0h10v10h-6v-4h-2v8h12v-14" />' for x in range(0, 1, 1))
defs = ('<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="2"/></filter>'
 '<radialGradient id="gSoup" cx=".45" cy=".4" r=".7"><stop offset="0" stop-color="#C98A44"/><stop offset="1" stop-color="#7A4219"/></radialGradient>'
 '<linearGradient id="gBowlW" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#d9d0bf"/><stop offset=".45" stop-color="#fffaf0"/><stop offset="1" stop-color="#cbbfa9"/></linearGradient>'
 '<radialGradient id="gChashu" cx=".45" cy=".4" r=".7"><stop offset="0" stop-color="#E9B98C"/><stop offset=".7" stop-color="#B9754A"/><stop offset="1" stop-color="#7C3E1E"/></radialGradient>'
 '<radialGradient id="gYolk" cx=".45" cy=".45"><stop offset="0" stop-color="#F7A62A"/><stop offset="1" stop-color="#D9781A"/></radialGradient>'
 '<linearGradient id="gPot" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8f979c"/><stop offset=".4" stop-color="#e9edef"/><stop offset="1" stop-color="#7b8287"/></linearGradient>'
 '<pattern id="raimon" width="24" height="16" patternUnits="userSpaceOnUse"><path d="M2 14V2h12v8H8V6h2" fill="none" stroke="#C8322B" stroke-width="2"/><path d="M14 14h8V2" fill="none" stroke="#C8322B" stroke-width="2"/></pattern>'
 # 丼（外側・雷紋の帯）
 '<symbol id="don" viewBox="0 0 300 200"><ellipse cx="150" cy="186" rx="86" ry="10" fill="#000" opacity=".18"/><path d="M10 70c0 70 60 116 140 116s140-46 140-116z" fill="url(#gBowlW)" stroke="#161413" stroke-width="3"/>'
 '<path d="M24 104c20 38 66 62 126 62s106-24 126-62" fill="none" stroke="url(#raimon)" stroke-width="16"/><path d="M110 186h80v8h-80z" fill="#d6ccb9" stroke="#161413" stroke-width="2"/>'
 '<ellipse cx="150" cy="70" rx="140" ry="44" fill="#fffaf0" stroke="#161413" stroke-width="3"/><ellipse cx="150" cy="72" rx="126" ry="36" fill="url(#gSoup)"/></symbol>'
 '<symbol id="men" viewBox="0 0 300 200">' + "".join(f'<path d="M{70+i*14} {60+(i%2)*4}q7 8 0 16t0 16" fill="none" stroke="#F2D27A" stroke-width="5" stroke-linecap="round"/>' for i in range(11)) + '</symbol>'
 '<symbol id="abura" viewBox="0 0 300 200">' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.6}" fill="#F6D27A" opacity=".55"/>' for x, y, r in [(70,64,5),(96,90,4),(230,60,6),(214,94,4),(120,52,3),(190,100,3),(250,80,4),(60,84,3)]) + '</symbol>'
 f'<symbol id="chashu" viewBox="0 0 300 200"><path d="{blob(196,64,34,22,10,.08,3)}" fill="url(#gChashu)" stroke="#7C3E1E" stroke-width="1.5"/><path d="M174 60q20 10 44 0" stroke="#fff" stroke-opacity=".45" stroke-width="3" fill="none"/><path d="{blob(222,84,30,18,10,.08,4)}" fill="url(#gChashu)" stroke="#7C3E1E" stroke-width="1.5"/></symbol>'
 '<symbol id="nori" viewBox="0 0 300 200"><path d="M70 30l40-6 6 54-40 6z" fill="#1d2a1d" stroke="#0f160f"/><path d="M80 36l24-3" stroke="#3b5236" stroke-width="2"/></symbol>'
 '<symbol id="naruto" viewBox="0 0 300 200"><ellipse cx="128" cy="96" rx="16" ry="11" fill="#fff" stroke="#ddd"/><path d="M118 96q4-6 10-3t2 7-8 1" fill="none" stroke="#E5536A" stroke-width="2.4"/></symbol>'
 '<symbol id="menma" viewBox="0 0 300 200">' + "".join(f'<rect x="{x}" y="{y}" width="22" height="7" rx="2" fill="#C69A55" transform="rotate({a} {x} {y})"/>' for x, y, a in [(150,40,-10),(160,50,8),(146,54,-4)]) + '</symbol>'
 '<symbol id="tama" viewBox="0 0 300 200"><ellipse cx="100" cy="74" rx="18" ry="13" fill="#fff8ec" stroke="#d8cbb0"/><ellipse cx="100" cy="74" rx="10" ry="8" fill="url(#gYolk)"/><ellipse cx="82" cy="90" rx="17" ry="12" fill="#fff8ec" stroke="#d8cbb0"/><ellipse cx="82" cy="90" rx="9" ry="7" fill="url(#gYolk)"/></symbol>'
 '<symbol id="negi" viewBox="0 0 300 200">' + "".join(f'<rect x="{x}" y="{y}" width="7" height="5" rx="1.5" fill="{c}"/>' for x, y, c in [(150,74,"#5E9A3A"),(160,80,"#8EC062"),(142,84,"#5E9A3A"),(168,72,"#8EC062"),(154,90,"#5E9A3A"),(136,76,"#8EC062"),(172,88,"#5E9A3A"),(146,96,"#8EC062")]) + '</symbol>'
 '<symbol id="pot" viewBox="0 0 120 130"><rect x="10" y="20" width="100" height="100" rx="6" fill="url(#gPot)" stroke="#3b4044" stroke-width="2"/><ellipse cx="60" cy="20" rx="50" ry="10" fill="#5e3a1c" stroke="#3b4044" stroke-width="2"/><rect x="0" y="40" width="12" height="8" rx="3" fill="#3b4044"/><rect x="108" y="40" width="12" height="8" rx="3" fill="#3b4044"/></symbol>'
 '<symbol id="kenbaiki" viewBox="0 0 160 200"><rect x="6" y="6" width="148" height="188" rx="8" fill="#E6E2D8" stroke="#161413" stroke-width="3"/><rect x="18" y="18" width="124" height="22" fill="#161413"/><text x="80" y="34" text-anchor="middle" font-size="12" fill="#F2C230" font-family="sans-serif">食券</text>'
 + "".join(f'<rect x="{18+c*42}" y="{50+r*26}" width="38" height="20" rx="3" fill="{"#C8322B" if (r, c) == (0, 0) else "#fff"}" stroke="#161413" stroke-width="1.5"/>' for r in range(4) for c in range(3)) +
 '<rect x="40" y="160" width="80" height="16" rx="3" fill="#161413"/><rect x="60" y="172" width="40" height="4" fill="#F2C230"/></symbol>'
)

def bowl(label, parts, extra="", cls=""):
    u = "".join(f'<use href="#{p}" id="b-{p}"/>' if cls else f'<use href="#{p}"/>' for p in parts)
    return f'<svg viewBox="0 0 300 200" role="img" aria-label="{label}のイメージイラスト"{cls}><g filter="url(#rough)"><use href="#don"/>{u}</g>{extra}</svg>'

steam = '<g class="steam" fill="none" stroke="#fff" stroke-opacity=".6" stroke-width="3"><path d="M120 30q-8-12 0-24t0-24"/><path d="M160 26q-8-12 0-24t0-24"/><path d="M200 30q-8-12 0-24t0-24"/></g>'
hero = ('<svg class="hero-ill" viewBox="0 0 360 280" role="img" aria-label="黄色い丸の前に置かれた、ラーメンの丼のイメージイラスト"><circle cx="180" cy="130" r="120" fill="#F2C230"/>'
        '<circle cx="180" cy="130" r="120" fill="none" stroke="#161413" stroke-width="3"/><g transform="translate(20 70)"><g filter="url(#rough)"><use href="#don" width="320" height="213"/>'
        + "".join(f'<use href="#{p}" width="320" height="213"/>' for p in ["men", "abura", "chashu", "menma", "naruto", "tama", "negi", "nori"]) +
        '</g></g><g transform="translate(20 40)">' + steam + '</g><text x="336" y="24" font-family="Dela Gothic One,sans-serif" font-size="22" fill="#C8322B" writing-mode="vertical-rl" style="writing-mode:vertical-rl">ラーメン</text></svg>')


C = dict(main="#161413", main2="#2A2420", paper="#F7E9C4", wood="#F0D88A", acc="#D1342B", ink="#161413", gold="#F2C230", line="#dccb9c", on="#F4EEDF", sub="#5f5440")

def bowl_card(label, parts):
    return bowl(label, parts)

menu_note = "お店に確認して記入します"
G = dict(
 place=place, title_genre="ラーメン", description="戸田市上戸田の「戸田ラーメンベース 和み食堂」のデモページ（サンプル）。出前館でも注文できます。",
 fonts_href="https://fonts.googleapis.com/css2?family=Dela+Gothic+One&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap",
 font_head='"Dela Gothic One",sans-serif', font_body='"Zen Kaku Gothic New",sans-serif', font_name='"Dela Gothic One",sans-serif', name_weight=400, colors=C,
 tex=dict(paper=noise(.4,.33,.2,.10,".9",7), wood=noise(.3,.2,0,.12,".9",9), main=dots("#F2C230", .07, 14, 1.2), alt=grid("#161413", .05, 22)),
 defs=defs, ticker=["日曜は11:00〜15:00の営業です", "出前館でも注文できます"],
 area_line="戸田市・上戸田　ラーメン", name_small="戸田ラーメンベース", name_big="和み食堂",
 catch="戸田・上戸田の、<br>ラーメン屋です。<br>出前館でも、どうぞ。", hero=hero, btn2=("#menu", "品書きを見る"), fixed2=("#menu", "品書き"),
 nav=[("#menu", "品書き", "menu"), ("#order", "ご注文", "bag"), ("#reserve", "ご予約", "seat"), ("#access", "営業時間", "pin")],
 share_title="戸田ラーメンベース 和み食堂（戸田市のラーメン）", schema="Restaurant",
 sections=[
  scene("今日は、<br>どうしますか。", "お店で食べるときも、おうちで食べるときも。", [("お店で", "品書きを<br>見る", "#menu"), ("おうちで", "出前館で<br>注文", "#order"), ("行く前に", "営業時間を<br>見る", "#access"), ("電話で", "お店に<br>問い合わせ", "#access")], style="tile"),
  menu_cards("品書き（表示例）", "メニュー名・価格は、お店に確認して記入します。下の内容は、並び方のイメージを見ていただくための表示例です。", [
    ("ラーメン（表示例）", "価格はお店に確認して記入します", "表示例", "メニュー名と説明は、お店に確認して記入します", bowl("ラーメン", ["men", "abura", "chashu", "menma", "naruto", "negi", "nori"])),
    ("トッピング付き（表示例）", "価格はお店に確認して記入します", "表示例", "トッピングの内容は、お店に確認して記入します", bowl("トッピング付きのラーメン", ["men", "abura", "chashu", "menma", "tama", "negi", "nori"])),
    ("サイドメニュー（表示例）", "価格はお店に確認して記入します", "表示例", "ご飯もの・一品などは、お店に確認して記入します", bowl("サイドメニュー", ["men", "negi"]))],
    None, note="これは表示例です。実際のメニュー・価格は、お店に確認して書き換えます。"),
  sec("order", "order", h2("出前館で、<br>ご注文できます。", "おうちや職場でも、お店のラーメンを。") +
      '<p class="note">出前館で注文できることを確認しています。配達エリア・配達時間・注文できるメニューは、お店に確認して記入します。</p>'
      '<p class="note">Instagramのアカウントもあります。リンクは、お店に確認してから載せます。</p>'),
  reserve("お席のご予約", "日にち・人数・時間を選ぶだけのイメージです。実際のご予約方法は、お店のご方針に合わせます。", line_text="臨時休業や営業時間の変更をお知らせ。"),
  faq([("営業時間を教えてください", "日曜は11:00〜15:00です。ほかの曜日は、お店に確認して記入します。"), ("定休日はいつですか？", None), ("出前館で注文できますか？", "出前館で注文できることを確認しています。配達エリアなどは、お店に確認して記入します。"),
       ("駐車場はありますか？", None), ("お持ち帰りはできますか？", None), ("支払い方法は？", None), ("席数を教えてください", None)]),
  access(place, "最寄り駅からのご案内は、お店に確認して記入します", "%E5%9F%BC%E7%8E%89%E7%9C%8C%E6%88%B8%E7%94%B0%E5%B8%82%E4%B8%8A%E6%88%B8%E7%94%B0%EF%BC%91%E4%B8%81%E7%9B%AE%EF%BC%91%EF%BC%99%E2%88%92%EF%BC%91%EF%BC%96"),
 ],
 css="""
.fv{border-bottom:10px solid transparent;border-image:repeating-linear-gradient(90deg,#C8322B 0 12px,#161413 12px 24px) 10}
.fv h1 .nm{font-size:clamp(70px,22vw,150px);letter-spacing:0;color:#F2C230;line-height:1}
.fv h1 small{font-size:22px}
h2{font-weight:400;letter-spacing:.04em}
.pnav{color:#161413}
.tile a{border:2px solid #161413;box-shadow:4px 4px 0 #161413;border-radius:0}
.tile b{font-family:"Dela Gothic One",sans-serif;font-weight:400}
.menu.dark{background:#C8322B!important}
.mcard{background:#F4EEDF!important;color:#161413;border:2px solid #161413;border-radius:0}
.mcard .badge{background:#161413}
.order{background:#FBF0D2}
.note{font-size:14px;color:var(--sub);margin-top:12px}
""",
 js="",
)

SORA = dict(eyebrow="TODA RAMEN BASE — NAGOMI SHOKUDO", tate="戸田の、ラーメン屋。", wm={"scene": "Ramen", "menu": "Menu", "order": "Delivery", "access": "Welcome"}, dark="#161413", card="#FFF8E4")
SORA["css"] = 'body{background:#F7E9C4}.scene{background:#FBF0D2}.rv{background:#F5DE8E}'
SORA["dark_sections"] = []
G["css"] += '.fv h1 .nm{line-height:1.25;margin-bottom:.12em}.fv .kana{margin-top:.4em}'
G["css"] += '.fv-photo::after{background:linear-gradient(180deg,rgba(20,24,30,.55) 0%,rgba(20,24,30,.62) 45%,rgba(20,24,30,.88) 100%)}'
G["mq"] = ["戸田市上戸田のラーメン店", "湯気の立つ一杯を、どうぞ", "出前館でもご注文いただけます", "日曜は11:00〜15:00の営業", "電話 048-278-8112", "麺・スープ・トッピングは、お店に確認して記入します（表示例）"]
G["mq_style"] = {"bg": "#D1342B", "fg": "#FFF4D6", "sep": "◆", "sepc": "#F2C230", "font": "bold", "border": "border-bottom:3px solid #161413"}
G["gallery"] = {"title": "ラーメンのイメージ", "items": [{"src": "img/g1.webp", "cap": "麺を持ち上げる一杯（イメージ）", "w": 800, "h": 600}, {"src": "img/g2.webp", "cap": "具だくさんのラーメン（イメージ）", "w": 800, "h": 600}, {"src": "img/g3.webp", "cap": "チャーシューと味玉の一杯（イメージ）", "w": 800, "h": 600}, {"src": "img/g4.webp", "cap": "麺とスープ（イメージ）", "w": 800, "h": 600}]}
