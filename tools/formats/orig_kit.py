"""業種に合うお手本が無い店（汎用・その他）用の「オリジナル構成」ビルダー。
other-hanyou のセクション枠（id）だけを使い、文章・料金・写真・仕掛けはすべて spec（orig_specs.py）の業種用の内容にする。
お手本（クリーニング）の語は一切使わない。実データが無い項目は『表示例』。"""
import json, pathlib
from engine import *
from sora_conf import add, apply_sora, PX

DEFS = '<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="47"/><feDisplacementMap in="SourceGraphic" scale="1"/></filter>'

def box_svg(label, c, w=340, h=200):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}のイメージイラスト"><rect width="{w}" height="{h}" fill="{c["wood"]}"/>'
            f'<g filter="url(#rough)"><rect x="24" y="24" width="{w-48}" height="{h-48}" rx="14" fill="#fff" stroke="{c["main"]}" stroke-width="2.5"/></g>'
            f'<text x="{w//2}" y="{h//2+6}" text-anchor="middle" font-size="16" fill="{c["main"]}" font-family="BIZ UDPGothic,sans-serif">{label}</text></svg>')

def plan_svg(labels, c):
    a, b, d = labels
    return (f'<svg viewBox="0 0 340 200" role="img" aria-label="お店の見取り図のイメージイラスト" class="plan"><g fill="none" stroke="{c["main"]}" stroke-width="2"><rect x="8" y="8" width="324" height="170" rx="12"/>'
            f'<rect x="24" y="100" width="200" height="34" rx="6" fill="{c["wood"]}"/><path d="M24 40h290" stroke-width="6"/><rect x="250" y="80" width="64" height="80" rx="6"/><path d="M80 178v-12h60v12" stroke="{c["acc"]}"/></g>'
            f'<g font-family="BIZ UDPGothic,sans-serif" font-size="12" fill="{c["ink"]}"><text x="124" y="122" text-anchor="middle">{a}</text><text x="170" y="62" text-anchor="middle">{b}</text><text x="282" y="124" text-anchor="middle">{d}</text><text x="110" y="158" fill="{c["acc"]}" text-anchor="middle">入口</text></g></svg>')

def setup(g, key, spec, slug, out):
    """g = shop ファイルの globals()。spec = orig_specs.SPECS[...]"""
    S = spec; C = S["colors"]
    g["SLUG"], g["LABEL"], g["GROUP"], g["ORDER"] = f"shop-{slug}", S["label"], "実店舗", 900
    g["RESEARCH"] = []; g["OUT"] = out; g["TEMPLATE"] = "hanyou"; g["SUBS"] = []
    place = json.load(open(pathlib.Path(g["__file__"]).parents[3] / out / "place.json", encoding="utf-8")); g["place"] = place
    name = place["name"]
    calc = S["calc"]
    yoken = sec("hayami", "hayami", h2(calc["h2"], "数は＋と－で変えられます。") +
      '<div class="hy"><ul class="hyl">' + "".join(f'<li data-p="{p}"><span class="hyn">{n}<small>{calc["fmt"](p)}（表示例）</small></span><span class="hyc"><button type="button" aria-label="{n}をへらす">−</button><output>0</output><button type="button" aria-label="{n}をふやす">＋</button></span></li>' for n, p in calc["items"]) + '</ul>'
      f'<div class="hyr" aria-live="polite"><p>{calc["total_label"]}<b id="hyp">0</b></p><p>{calc["side_label"]}<b>{calc["side_val"]}</b></p></div></div>'
      f'<p class="note">{calc["note"]}</p>')
    unit = calc["unit"]
    js = ('(function(){const L=[...document.querySelectorAll(".hyl li")];function u(){let s=0;L.forEach(li=>{s+=+li.querySelector("output").value*+li.dataset.p});'
          f'document.getElementById("hyp").textContent=s.toLocaleString()+"{unit}"}}'
          'L.forEach((li,i)=>{const o=li.querySelector("output");o.value=i===0?1:0;const[b1,b2]=li.querySelectorAll("button");b1.onclick=()=>{o.value=Math.max(0,+o.value-1);u()};b2.onclick=()=>{o.value=+o.value+1;u()}});u();})();')
    sc = S["scenes"]
    sections = [
      scene(sc["h2"], "", [(a, b, h, ICONS[i]) for a, b, h, i in sc["tiles"]], style="tile"),
      yoken,
      price_table(S["price"]["title"], S["price"]["lead"], S["price"]["groups"], note=S["price"]["note"]),
      flow("first", S["first"]["title"], "", None, "", S["first"]["steps"]),
      work(S["work"]["h2"], box_svg(S["work"]["svg"], C), S["work"]["steps"]),
      greeting("ごあいさつ", S["greeting"], "店主" if not S.get("role") else S["role"], "（お名前は表示例）", None, vertical=False),
      space("お店のご案内" if not S.get("space_title") else S["space_title"], plan_svg(S["space"]["labels"], C), S["space"]["items"]),
      review(place, S["review"]),
      reserve(S["reserve"]["title"], S["reserve"]["lead"], mode="menu", menus=S["reserve"]["menus"], line_text=S["reserve"]["line"]),
      news([("お知らせ", "営業日・営業時間のお知らせは、ここに載せます（表示例）。")], "定休日はお店でご確認ください"),
      faq([(q, a or "ご来店の前に、お店へお問い合わせください（表示例）。") for q, a in S["faq"]]),
      access(place, f"所在地：{place['address']}（Googleマップで道順を確認できます）", __import__("urllib.parse").parse.quote(place["address"] + " " + name), title="営業時間・アクセス"),
    ]
    css = ("""
.fv h1 .nm{font-size:clamp(34px,10vw,90px);white-space:normal;line-height:1.15}
.tile a{background:#fff;border:2px solid WOOD}.hayami{background:#fff}
.hy{background:WOOD;border-radius:16px;padding:14px;margin-top:18px}
.hyl{list-style:none;padding:0;margin:0;display:grid;gap:8px}
.hyl li{display:flex;justify-content:space-between;align-items:center;gap:10px;background:#fff;border-radius:12px;padding:8px 10px 8px 14px}
.hyn{font-weight:700;line-height:1.4}.hyn small{display:block;font-weight:400;color:SUB}
.hyc{display:flex;align-items:center;gap:6px}
.hyc button{width:44px;height:44px;border-radius:50%;border:2px solid MAIN;background:#fff;font:700 20px sans-serif;color:MAIN;cursor:pointer}
.hyc output{min-width:24px;text-align:center;font:800 20px sans-serif}
.hyr{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:12px}
.hyr p{margin:0;background:MAIN;color:#fff;border-radius:12px;padding:10px 12px;font-size:13px}
.hyr b{display:block;font:800 22px sans-serif;color:#fff}
.note{font-size:13px;color:var(--sub);margin-top:10px}.menu{background:WOOD}.job{border-top-color:ACC}.job b{color:MAIN}
""").replace("WOOD", C["wood"]).replace("SUB", C["sub"]).replace("MAIN", C["main"]).replace("ACC", C["acc"])
    G = dict(place=place, title_genre=S["genre"], description=f"{place.get('area') or ''}の{S['genre']}「{name}」のご案内（営業用サンプル）。{S['desc']}",
      fonts_href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700;900&family=BIZ+UDPGothic:wght@400;700&display=swap",
      font_head='"Zen Maru Gothic",sans-serif', font_body='"BIZ UDPGothic",sans-serif', name_weight=900, colors=C, radius="12px", rv_menu=False,
      tex=dict(paper="none", wood="none", main="none", alt="none"), defs=DEFS,
      area_line=f"{S['area']}　{S['genre']}", name_small="", name_big=name, catch=S["catch"],
      hero='<svg class="hero-ill" viewBox="0 0 360 260" role="img" aria-label="イメージ"><rect width="360" height="260" rx="24" fill="%s"/></svg>' % C["wood"],
      btn2=("#hayami", S["btn2"]), fixed2=("#hayami", S["btn2"][:4]),
      nav=[("#hayami", S["nav_calc"], "bag"), ("#menu", "サービス", "menu"), ("#first", "はじめて", "first"), ("#access", "アクセス", "pin")],
      share_title=f"{name}（{S['genre']}）", schema=S.get("schema", "LocalBusiness"), sections=sections, css=css, js=js)
    g["G"] = G
    p = S["photos"]
    add(key, hero=p[0], light_name=True, photos=p[1:] + p[1:2], alt=S["alt"], eyebrow=S["eyebrow"], tate="まず、気軽にご相談を。",
        wm={'scene': 'Welcome', 'hayami': 'Guide', 'menu': 'Menu', 'access': 'Welcome'}, str=S["strengths"])
    apply_sora(g, key)
    G["kata"] = dict(
      story=S["story"],
      slider={"title": S["slider_title"], "lead": "写真はイメージです。横にスワイプできます。",
              "items": [(PX(pid, 800, 1000), a, c) for pid, a, c in S["slider"]]},
      anshin=S["anshin"], people=S["people"])
    g["BACKDROP"] = {'tex': 'soft', 'pat': 'dots', 'alt': 'waves', 'dark': 'velvet', 'glow': '#ffffff', 'op': '.10'}
