"""参考デモ（Cafe Sora）のデザイン言語を、engine.page() の出力に重ねるテーマ層。

使い方（shopファイル側）:
    SORA = dict(eyebrow="IKKOKU — YAKITORI & SAKE", tate="串の香りと、一杯。",
                marquee=["…", "…"], wm={"scene": "Tonight", "menu": "Yakitori"})
make_shop.py build が、SORA があれば engine.page() の後に apply() を呼ぶ。

足すもの:
  ・トップ：金の二重枠／舞う光の粒／英字アイブロウ＋細線／縦書きコピー
  ・ティッカー帯（◆区切り）をヒーロー直下に
  ・見出し：「01 ─── SCENE」＋大きな斜体の透かし英単語＋短いアクセント線
  ・メニュー：生成り色の額縁に入れて、◆と点線リーダーの品書き風に
  ・固定バー：暗い丸ピル＋オレンジの電話ボタン
  ・右上のハンバーガーメニュー／「SAMPLE DEMO」タグ／ギンガム帯
色は shop の G["colors"]（C）を使う。写真・文章・機能（営業中バッジ・予約・FAQ等）は変えない。
"""
import re
import html as _h

LABELS = {"scene": "SCENE", "menu": "MENU", "toki": "MENU", "higawari": "DAY & NIGHT", "pair": "PAIRING", "parts": "PARTS MAP",
          "work": "CRAFT", "seats": "SEATS", "aisatsu": "MESSAGE", "reserve": "RESERVE", "takeout": "TAKEOUT",
          "news": "NEWS", "hs": "HIGHLIGHTS", "strengths": "STRENGTHS", "neta": "TODAY'S NETA", "parts": "PARTS MAP", "konomi": "YOUR BOWL", "enkai": "BANQUET", "demae": "TAKEOUT", "kinen": "ANNIVERSARY", "flow": "FLOW", "buy": "HOW TO BUY", "qa": "FIRST TIME", "first": "FIRST VISIT", "kanji": "FOR ORGANIZERS", "faq": "Q & A", "access": "ACCESS", "review": "VOICE", "sig": "SPECIAL",
          "k-anshin": "BEFORE YOU VISIT", "k-updates": "LATEST", "k-people": "PEOPLE", "k-kanban": "SIGNATURE", "k-story": "STORY", "k-campaign": "LIMITED",
          "k-slider": "GALLERY", "k-fee": "PRICE NOTE", "k-arrivals": "NEW ARRIVALS", "k-brands": "BRANDS", "k-aki": "AVAILABILITY", "k-firstp": "FIRST PRICE"}

CSS = """
:root{--main:%(dark)s;--main2:%(main2)s;--paper:%(paper)s;--wood:%(wood)s;--acc:%(acc)s;--ink:%(ink)s;--gold:%(gold)s;--line:%(line)s;--sub:%(sub)s;--s-card:%(card)s;--s-dark:%(dark)s;--s-acc:%(acc)s;--s-gold:%(gold)s;--s-paper:%(paper)s;--s-ink:%(ink)s;--s-line:%(line)s;--s-sub:%(sub)s}
body{letter-spacing:.04em}
/* ---- ヒーロー ---- */
.fv-photo{min-height:min(96vh,820px)}
.fv-photo::after{background:linear-gradient(180deg,rgba(0,0,0,.55) 0%%,rgba(0,0,0,.36) 30%%,rgba(0,0,0,.62) 60%%,rgba(0,0,0,.9) 100%%),radial-gradient(120%% 80%% at 20%% 100%%,%(dark)s 0%%,transparent 60%%)}
.fv-photo .wrap{padding:0 34px 52px}
.s-frame{position:absolute;inset:14px;border:1px solid rgba(232,200,150,.6);z-index:3;pointer-events:none}
.s-frame::after{content:"";position:absolute;inset:5px;border:1px solid rgba(232,200,150,.22)}
.s-dust{position:absolute;inset:0;z-index:2;pointer-events:none;opacity:.9;
 background-image:radial-gradient(circle,rgba(255,226,170,.9) 0 1.2px,transparent 2.4px),radial-gradient(circle,rgba(255,226,170,.6) 0 1px,transparent 2px),radial-gradient(circle,rgba(255,226,170,.45) 0 2px,transparent 3.6px);
 background-size:230px 310px,170px 240px,340px 420px;background-position:0 0,60px 90px,120px 30px;animation:s-dust 38s linear infinite}
@keyframes s-dust{to{background-position:0 -310px,60px -150px,120px -390px}}
.s-eyebrow{position:absolute;top:50px;left:34px;right:70px;z-index:4;display:flex;align-items:center;gap:14px;font-size:10px;letter-spacing:.22em;white-space:nowrap;overflow:hidden;color:#EBD7B0;text-shadow:none;font-family:"Playfair Display","Shippori Mincho",serif}
@media(max-width:480px){.s-eyebrow{letter-spacing:.1em;right:48px}}
@media(max-width:360px){.s-eyebrow{font-size:9px;letter-spacing:.05em}}
.s-eyebrow i{flex:1;max-width:220px;height:1px;background:linear-gradient(90deg,rgba(235,215,176,.9),transparent)}
.s-tate{position:absolute;right:36px;top:96px;z-index:4;writing-mode:vertical-rl;font-family:"Shippori Mincho",serif;font-size:16px;letter-spacing:.42em;color:#F6EAD0;border-right:1px solid rgba(235,215,176,.55);padding-right:12px;line-height:1.2;max-height:52%%;text-shadow:0 2px 12px rgba(0,0,0,.5)}
/* ---- 強み3つ（写真カード） ---- */
.str3{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:32px;padding:12px;background:#fffdf8;box-shadow:0 0 0 1px var(--s-line),0 22px 40px -30px rgba(40,24,8,.4)}
.str-c{position:relative;min-height:340px;overflow:hidden;box-shadow:0 0 0 1px var(--s-ink)}
.str-c img{position:absolute;inset:0;width:100%%;height:100%%;object-fit:cover;border-radius:0}
.str-c::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,12,6,.15) 0%%,rgba(20,12,6,.55) 45%%,rgba(20,12,6,.9) 100%%)}
.str-t{position:absolute;left:0;right:0;bottom:0;z-index:2;padding:20px 20px 22px;color:#F6EAD0}
.str-n{display:flex;align-items:center;gap:8px;font-size:11px;letter-spacing:.18em;color:var(--s-gold);margin-bottom:10px}
.str-n i{flex:1;height:1px;background:rgba(232,200,150,.5)}
.str-n em{font-style:italic;font-family:"Playfair Display",serif}
.str-t h3{font-family:"Shippori Mincho",serif;font-size:21px;line-height:1.55;color:#fff;margin-bottom:8px}
.str-t p:last-child{font-size:13px;line-height:1.9;color:#eadfc9}
@media(max-width:760px){.str3{grid-template-columns:1fr}.str-c{min-height:300px}}
.lanterns{display:none!important}
.fv .status{background:rgba(0,0,0,.28);border-color:rgba(235,215,176,.5)}
.fv .btn.acc{background:#F6EAD0;color:#2a1d12;border-radius:999px}
.fv .btn.line{border-radius:999px;border-color:rgba(235,215,176,.7)}
/* ---- ティッカー ---- */
.ticker{background:var(--s-dark)!important;color:#F1E3C6!important;border:0!important;font-family:"Shippori Mincho",serif;letter-spacing:.14em;font-weight:600}
.ticker .tk{padding:14px 0!important}
.ticker span{margin-right:0!important}
.ticker span::after{content:"◆";color:var(--s-acc);margin:0 1.6em;font-size:.8em}
/* ---- 見出し ---- */
section{position:relative;overflow:hidden}
section .wrap{position:relative;z-index:1}
.s-sc{display:flex;align-items:center;gap:16px;margin-bottom:26px}
.s-sc .n{border:1px solid var(--s-acc);color:var(--s-acc);padding:7px 13px;font-family:"Shippori Mincho",serif;font-size:21px;letter-spacing:.12em;line-height:1}
.s-sc i{flex:1;height:5px;border-top:1px solid var(--s-gold);border-bottom:1px solid var(--s-gold);opacity:.75;position:relative}
.s-sc i::after{content:"";position:absolute;right:-1px;top:-4px;width:7px;height:7px;border-radius:50%%;background:var(--s-acc)}
.s-sc em{font-style:normal;font-size:11px;letter-spacing:.36em;color:var(--s-sub);padding-left:2px;font-family:"Playfair Display","Shippori Mincho",serif}
.dark .s-sc .n{color:var(--s-gold);border-color:var(--s-gold)}
.dark .s-sc em{color:rgba(255,255,255,.92);font-weight:600}
.s-sc{position:relative;z-index:1}
.dark .s-wm{opacity:.045;top:64px}
.s-wm{position:absolute;right:-.02em;top:30px;z-index:0;font-family:"Playfair Display",serif;font-style:italic;font-weight:500;font-size:clamp(96px,25vw,230px);line-height:1;white-space:nowrap;color:currentColor;opacity:.065;pointer-events:none;user-select:none}
section h2{font-family:"Shippori Mincho",serif;font-size:clamp(30px,7.4vw,48px);line-height:1.55;letter-spacing:.1em;font-weight:700}
section h2::after{content:"";display:block;width:58px;height:3px;background:var(--s-acc);margin-top:22px}
.aisatsu h2::after{background:var(--s-gold)}
section .lead{line-height:2.15;letter-spacing:.08em;color:var(--s-sub)}
.dark .lead{color:rgba(255,255,255,.78)}
/* ---- メニュー（額縁＋品書き） ---- */
.menu,.menu.dark{background:var(--s-paper)!important;color:var(--s-ink)!important}
.menu.dark h2,.menu.dark .lead{color:var(--s-ink)!important}
.menu.dark .lead{color:var(--s-sub)!important}
.menu .mcards,.menu .tiers{margin-top:30px;background:var(--s-card);padding:28px 20px;box-shadow:0 0 0 1px var(--s-ink),inset 0 0 0 7px var(--s-card),inset 0 0 0 8px var(--s-line),0 22px 40px -28px rgba(40,24,8,.45);gap:0!important;display:grid}
.menu .mcard,.menu .tier{background:transparent!important;border:0!important;border-bottom:1px solid var(--s-line)!important;border-radius:0!important;color:var(--s-ink)!important;padding:22px 4px!important;box-shadow:none!important}
.menu .mcard:last-child,.menu .tier:last-child{border-bottom:0!important}
.menu .mcard .row{display:flex;align-items:baseline;gap:10px}
.menu .mcard .row .nm{display:flex;align-items:baseline;gap:8px;flex:1;font-family:"Shippori Mincho",serif;font-size:20px;font-weight:700;letter-spacing:.06em}
.menu .mcard .row .nm::before{content:"◆";color:var(--s-acc);font-size:.62em;transform:translateY(-2px)}
.menu .mcard .row .nm::after{content:"";flex:1;border-bottom:1px dotted #cdbb98;transform:translateY(-4px);min-width:12px}
.menu .mcard .row:has(.pr:empty) .nm::after{display:none}
.menu .mcard .row .pr{font-family:"Shippori Mincho",serif;font-size:19px;font-weight:700;color:var(--s-ink)}
.menu .mcard .badge{order:1;flex:none;white-space:nowrap;background:var(--s-dark);color:#F6EAD0;font-size:11px;padding:2px 8px;border-radius:2px;letter-spacing:.1em;font-weight:700}
.menu .mcard p{color:var(--s-sub);font-size:14px;line-height:1.9;margin-top:6px}
.menu .mill img.ph,.menu .mill img{width:100%%;height:auto;aspect-ratio:3/2;object-fit:cover;border:1px solid var(--s-line);margin-bottom:14px;display:block}
.menu .tier img{width:100%%;height:auto;aspect-ratio:3/2;object-fit:cover;border:1px solid var(--s-line);margin-top:12px;display:block}
.dishes img{width:100%%;height:auto;aspect-ratio:1/1;object-fit:cover;display:block}
.menu .ala{background:var(--s-card);margin-top:0;padding:0 20px 22px;box-shadow:0 0 0 1px var(--s-ink)}
.menu .ala li{color:var(--s-ink)}
.menu .cap{color:var(--s-sub)}
.s-band{height:44px;background:var(--s-paper);background-image:repeating-linear-gradient(90deg,color-mix(in srgb,var(--s-acc) 14%%,transparent) 0 14px,transparent 14px 28px),repeating-linear-gradient(0deg,color-mix(in srgb,var(--s-acc) 14%%,transparent) 0 14px,transparent 14px 28px);border-top:1px solid var(--s-line);border-bottom:1px solid var(--s-line)}
.scene .cards a,.tile a{border-radius:2px}
/* ---- 固定バー ---- */
nav.fixed{left:12px;right:12px;bottom:max(12px,env(safe-area-inset-bottom));width:auto;background:var(--s-dark);border:1px solid rgba(235,215,176,.5);border-radius:48px;padding:6px;gap:6px;box-shadow:0 14px 34px -10px rgba(0,0,0,.6);overflow:hidden;grid-template-columns:2fr 1fr 1fr}
nav.fixed a{min-height:50px;border:1px solid rgba(235,215,176,.35);border-radius:40px;font-family:"Shippori Mincho",serif;letter-spacing:.08em}
nav.fixed a.tel{background:var(--s-acc);border-color:var(--s-acc)}
@media(min-width:760px){nav.fixed{left:auto;right:24px;bottom:24px;width:460px}}
/* ---- ハンバーガー ---- */
.s-demo{position:fixed;top:14px;left:14px;z-index:60;background:var(--s-dark);color:#F1E3C6;font-size:10px;letter-spacing:.3em;padding:8px 14px;font-weight:700}
.s-burger{position:fixed;top:14px;right:14px;z-index:61;width:48px;height:48px;border:1px solid rgba(235,215,176,.7);background:var(--s-dark);color:#F6EAD0;display:grid;place-items:center;cursor:pointer}
.s-burger span,.s-burger span::before,.s-burger span::after{display:block;width:22px;height:2px;background:currentColor;content:"";position:relative}
.s-burger span::before{position:absolute;top:-7px}.s-burger span::after{position:absolute;top:7px}
.s-menu{position:fixed;inset:0;z-index:59;background:color-mix(in srgb,var(--s-dark) 96%%,#000);display:none;padding:96px 34px 40px;overflow:auto}
.s-menu.on{display:block}
.s-menu ul{list-style:none;display:grid;gap:4px}
.s-menu a{display:block;color:#F6EAD0;text-decoration:none;font-family:"Shippori Mincho",serif;font-size:26px;letter-spacing:.14em;padding:16px 0;border-bottom:1px solid rgba(235,215,176,.25)}
.s-menu small{display:block;font-size:11px;letter-spacing:.3em;color:#bfa77a;font-family:"Playfair Display",serif}
@media(max-width:520px){.s-tate{font-size:14px;right:30px}}
@media(prefers-reduced-motion:reduce){.s-dust{animation:none}}
"""

JS = """(function(){var b=document.querySelector(".s-burger"),m=document.querySelector(".s-menu");if(!b)return;
function t(o){m.classList.toggle("on",o);b.setAttribute("aria-expanded",o?"true":"false");b.setAttribute("aria-label",o?"メニューを閉じる":"メニューを開く")}
b.onclick=function(){t(!m.classList.contains("on"))};m.addEventListener("click",function(e){if(e.target.closest("a"))t(false)});
document.addEventListener("keydown",function(e){if(e.key==="Escape")t(false)})})();"""

LINK = ('<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@1,500&display=swap" rel="stylesheet">')


def apply(html, G, S):
    C = G.get("colors", {})
    pal = dict(dark=S.get("dark") or C.get("main", "#2A1D12"), acc=C.get("acc", "#B85A1E"), gold=C.get("gold", "#C08552"),
               paper=C.get("paper", "#F7F2E8"), ink=C.get("ink", "#2B211A"), line=C.get("line", "#E3D9C6"), sub=C.get("sub", "#6E5F4E"), card=S.get("card", "#FFFDF8"), main2=C.get("main2", "#3A2A1A"), wood=C.get("wood", "#EFE7D6"))
    css = CSS % pal
    html = html.replace("</head>", LINK + f'<style id="sora">{css}</style><style id="sora-theme">{S.get("css","")}</style></head>', 1)

    # ティッカー：既存を外して、ヒーロー直下に◆区切りで置く
    html = re.sub(r'<div class="ticker".*?</div></div>', "", html, count=1, flags=re.S)
    items = S.get("marquee") or G.get("ticker") or []
    if items:
        t = "".join(f"<span>{_h.escape(x)}</span>" for x in items) * 4
        html = html.replace("</header>", f'</header><div class="ticker" aria-label="お知らせ"><div class="tk">{t}</div></div>', 1)

    # ヒーロー飾り
    deco = ('<div class="s-frame" aria-hidden="true"></div><div class="s-dust" aria-hidden="true"></div>'
            f'<p class="s-eyebrow" aria-hidden="true"><span>{_h.escape(S.get("eyebrow", ""))}</span><i></i></p>'
            + (f'<p class="s-tate" aria-hidden="true">{_h.escape(S["tate"])}</p>' if S.get("tate") else ""))
    html = re.sub(r'(<header class="fv[^"]*" id="top">)', r"\1" + deco.replace("\\", "\\\\"), html, count=1)

    # セクション見出し（番号・ラベル・透かし英字）
    n = [0]
    wm = S.get("wm", {})
    labels = {**LABELS, **S.get("labels", {})}

    def head(m):
        cls, id_ = m.group(1), m.group(2)
        n[0] += 1
        lab = labels.get(id_) or labels.get(cls.split()[0]) or id_.upper()
        w = wm.get(id_) or wm.get(cls.split()[0])
        mark = f'<span class="s-wm" aria-hidden="true">{_h.escape(w)}</span>' if w else ""
        if id_ in S.get("dark_sections", []) and "dark" not in cls.split(): cls += " dark"
        return (f'<section class="{cls}" id="{id_}">{mark}<div class="wrap"><div class="s-sc" aria-hidden="true"><span class="n">{n[0]:02d}</span><i></i><em>{lab}</em></div>')
    html = re.sub(r'<section class="([^"]*)" id="([^"]*)"><div class="wrap">', head, html)

    # ギンガム帯はやめた（項目の間に浮いて見えるため）

    # ハンバーガー
    nav = re.findall(r'<li><a href="(#[^"]+)"><svg[^>]*>.*?</svg>([^<]+)</a></li>', html, flags=re.S)
    items = "".join(f'<li><a href="{h}">{_h.escape(t)}</a></li>' for h, t in nav) + '<li><a href="#access">アクセス</a></li>'
    ui = (f'<div class="s-demo">SAMPLE DEMO</div><button class="s-burger" type="button" aria-label="メニューを開く" aria-expanded="false"><span></span></button>'
          f'<div class="s-menu" role="dialog" aria-label="メニュー"><ul>{items}</ul></div>')
    html = html.replace("</footer>", "</footer>" + ui, 1)
    html = html.replace("</script>\n</body>", JS + "</script>\n</body>", 1) if "</script>\n</body>" in html else html.replace("</body>", f"<script>{JS}</script></body>", 1)
    return html
