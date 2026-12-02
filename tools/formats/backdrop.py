#!/usr/bin/env python3
"""ジャンルごとの背景デザイン（質感・模様・光）をつける。

各 genres/<名前>.py に
    BACKDROP = dict(tex="washi", pat="seigaiha", alt="wood", dark="velvet", glow="#fff4dc")
のように書くと、build.py が最後に <style id="backdrop"> を足す。
- tex  : 明るい項目の紙・布などの質感（全体にうっすら）
- pat  : 明るい項目の模様（奇数番目の項目）
- alt  : 偶数番目の項目の模様（項目ごとに切り替えて単調にしない）
- dark : 暗い項目（アクセス・フッターなど）の質感
- glow : 角に差す光の色（なければ白）
- ink  : 模様の色（なければアクセント色）
模様はどれも薄く（文字の読みやすさを落とさない）、SVGを小さく繰り返すだけなので軽い。
"""
import re
import urllib.parse


def _uri(svg):
    return 'url("data:image/svg+xml,' + urllib.parse.quote(svg, safe=" =:/;,'") + '")'


def _noise(freq, oct_, alpha, seed=3, tone=(0, 0, 0), size=260, stretch=None):
    r, g, b = [c / 255 for c in tone]
    bf = f"{freq} {stretch}" if stretch else f"{freq}"
    return (_uri(f"<svg xmlns='http://www.w3.org/2000/svg' width='{size}' height='{size}'>"
                 f"<filter id='n'><feTurbulence type='fractalNoise' baseFrequency='{bf}' numOctaves='{oct_}' seed='{seed}' stitchTiles='stitch'/>"
                 f"<feColorMatrix values='0 0 0 0 {r:.3f} 0 0 0 0 {g:.3f} 0 0 0 0 {b:.3f} 0 0 0 {alpha} 0'/></filter>"
                 f"<rect width='100%' height='100%' filter='url(#n)'/></svg>"), f"{size}px {size}px")


def _hex(c):
    c = (c or "").strip().lstrip("#")
    if len(c) == 3:
        c = "".join(x * 2 for x in c)
    try:
        return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))
    except ValueError:
        return (40, 30, 20)


# ---- 質感（tex / dark） -------------------------------------------------
def TEX(name, ink):
    t = _hex(ink)
    return {
        "washi":   _noise(".9", 2, ".09", 3, t),                       # 和紙
        "fiber":   _noise(".012 .6", 3, ".07", 8, t, 320),             # 和紙の繊維
        "kraft":   _noise(".75", 3, ".11", 5, t),                      # クラフト紙
        "paper":   _noise("1.1", 2, ".06", 2, t),                      # 上質紙
        "linen":   _noise(".9 .02", 2, ".07", 4, t, 220),               # 麻・リネン
        "canvas":  _noise(".02 .9", 2, ".06", 6, t, 220),
        "wood":    _noise(".006 .14", 4, ".08", 11, t, 420),           # 木目
        "concrete": _noise(".55", 4, ".10", 9, t, 300),                # コンクリート
        "leather": _noise("1.6", 3, ".09", 12, t, 200),                # 革
        "velvet":  _noise(".7", 3, ".22", 7, (0, 0, 0), 260),          # 暗い上質な質感
        "soft":    _noise(".8", 1, ".035", 1, t),                      # ほぼ無地の柔らかい粒
    }[name]


# ---- 模様（pat / alt） -----------------------------------------------------
def _svg(w, h, body, col, op, sw=1):
    return (_uri(f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}'>"
                 f"<g fill='none' stroke='{col}' stroke-opacity='{op}' stroke-width='{sw}'>{body}</g></svg>"), f"{w}px {h}px")


def PAT(name, col, op=".10"):
    if name == "seigaiha":  # 青海波
        b = "".join(f"<circle cx='{x}' cy='{y}' r='{r}'/>" for x, y in [(0, 40), (80, 40), (40, 20), (40, 60), (0, 0), (80, 0)] for r in (38, 29, 20, 11))
        return _svg(80, 40, b, col, op)
    if name == "asanoha":   # 麻の葉
        L = [(0, 0, 30, 52), (60, 0, 30, 52), (0, 104, 30, 52), (60, 104, 30, 52), (30, 0, 30, 104), (0, 52, 60, 52),
             (0, 0, 30, 17), (60, 0, 30, 17), (0, 104, 30, 87), (60, 104, 30, 87), (0, 52, 30, 35), (60, 52, 30, 35), (0, 52, 30, 69), (60, 52, 30, 69)]
        return _svg(60, 104, "".join(f"<line x1='{a}' y1='{b}' x2='{c}' y2='{d}'/>" for a, b, c, d in L), col, op)
    if name == "kikko":     # 亀甲
        return _svg(56, 97, "<path d='M28 0 L56 16 L56 48 L28 64 L0 48 L0 16 Z M28 64 L28 97 M0 48 L0 97 M56 48 L56 97'/>", col, op)
    if name == "ichimatsu":  # 市松
        return (_uri(f"<svg xmlns='http://www.w3.org/2000/svg' width='48' height='48'><g fill='{col}' fill-opacity='{float(op) * .55:.3f}'>"
                     "<rect width='24' height='24'/><rect x='24' y='24' width='24' height='24'/></g></svg>"), "48px 48px")
    if name == "fret":      # 雷文
        return _svg(40, 40, "<path d='M4 36 V4 H36 V30 H12 V12 H28 V22 H20'/>", col, op, 1.4)
    if name == "waves":     # 波
        return _svg(120, 30, "<path d='M0 15 Q15 3 30 15 T60 15 T90 15 T120 15'/>", col, op, 1.2)
    if name == "dots":
        return (_uri(f"<svg xmlns='http://www.w3.org/2000/svg' width='22' height='22'><circle cx='11' cy='11' r='1.4' fill='{col}' fill-opacity='{op}'/></svg>"), "22px 22px")
    if name == "sparkle":   # きらめき
        return (_uri(f"<svg xmlns='http://www.w3.org/2000/svg' width='140' height='140'><g fill='{col}' fill-opacity='{op}'>"
                     "<path d='M30 18 l2 8 8 2 -8 2 -2 8 -2 -8 -8 -2 8 -2z'/><circle cx='100' cy='40' r='1.6'/><circle cx='70' cy='110' r='1.2'/>"
                     "<path d='M112 96 l1.4 5 5 1.4 -5 1.4 -1.4 5 -1.4 -5 -5 -1.4 5 -1.4z'/></g></svg>"), "140px 140px")
    if name == "grid":      # 方眼（設計図・ノート）
        return _svg(24, 24, "<path d='M24 0 V24 M0 24 H24'/>", col, op, .8)
    if name == "blueprint":
        return (_uri(f"<svg xmlns='http://www.w3.org/2000/svg' width='120' height='120'><g fill='none' stroke='{col}'>"
                     f"<path stroke-opacity='{op}' stroke-width='1' d='M120 0 V120 M0 120 H120'/>"
                     f"<path stroke-opacity='{float(op) * .5:.3f}' stroke-width='.6' d='M24 0V120M48 0V120M72 0V120M96 0V120M0 24H120M0 48H120M0 72H120M0 96H120'/></g></svg>"), "120px 120px")
    if name == "pinstripe":
        return _svg(18, 18, "<path d='M9 0 V18'/>", col, op, .7)
    if name == "twill":     # デニムの綾
        return _svg(12, 12, "<path d='M0 12 L12 0 M-3 3 L3 -3 M9 15 L15 9'/>", col, op, .8)
    if name == "diag":      # 斜めストライプ（理容）
        return _svg(28, 28, "<path d='M0 28 L28 0 M-7 7 L7 -7 M21 35 L35 21'/>", col, op, 2.4)
    if name == "gingham":   # ギンガム
        return (_uri(f"<svg xmlns='http://www.w3.org/2000/svg' width='36' height='36'><g fill='{col}' fill-opacity='{float(op) * .45:.3f}'>"
                     "<rect width='12' height='36'/><rect width='36' height='12'/></g></svg>"), "36px 36px")
    if name == "leaves":
        return _svg(110, 110, "<path d='M20 40 q14 -20 30 -6 q-16 18 -30 6z M20 40 l30 -6'/><path d='M70 92 q14 -20 30 -6 q-16 18 -30 6z M70 92 l30 -6'/>", col, op, 1)
    if name == "ripple":    # 水紋（鍼灸・リラク）
        return _svg(160, 160, "<circle cx='80' cy='80' r='20'/><circle cx='80' cy='80' r='42'/><circle cx='80' cy='80' r='66'/>", col, op, .8)
    if name == "deco":      # アールデコの扇（バー）
        b = "".join(f"<path d='M{40 - r} 40 A{r} {r} 0 0 1 {40 + r} 40'/><path d='M{80 - r} 20 A{r} {r} 0 0 1 {80 + r} 20'/><path d='M{-r} 20 A{r} {r} 0 0 1 {r} 20'/>" for r in (36, 26, 16, 6))
        return _svg(80, 40, b, col, op, 1)
    if name == "brush":     # 刷毛目（塗装）
        return _svg(200, 60, "<path d='M0 10 C50 6 150 14 200 10 M0 30 C60 26 140 34 200 30 M0 50 C40 47 160 53 200 50'/>", col, op, 3)
    if name == "terrazzo":
        return (_uri(f"<svg xmlns='http://www.w3.org/2000/svg' width='160' height='160'><g fill='{col}' fill-opacity='{op}'>"
                     "<path d='M20 30l8-3 3 7-9 2z'/><path d='M90 20l6 2-2 6-6-1z'/><path d='M130 80l9-2 1 8-8 1z'/><path d='M50 110l5-4 4 5-6 3z'/>"
                     "<circle cx='110' cy='130' r='2.5'/><circle cx='70' cy='60' r='2'/><circle cx='30' cy='140' r='1.6'/></g></svg>"), "160px 160px")
    if name == "steam":     # 湯気（ラーメン・そば）
        return _svg(120, 120, "<path d='M30 100 c-10 -16 10 -24 0 -40 c-10 -16 10 -24 0 -40'/><path d='M90 110 c-8 -12 8 -18 0 -30 c-8 -12 8 -18 0 -30'/>", col, op, 1.2)
    if name == "wheat":     # 麦の穂（パン）
        return _svg(120, 120, "<path d='M30 100 V40'/><path d='M30 50 q-8 -6 -8 -14 q8 2 8 14 q8 -6 8 -14 q-8 2 -8 14 M30 66 q-8 -6 -8 -14 q8 2 8 14 q8 -6 8 -14 q-8 2 -8 14'/>"
                    "<path d='M92 30 v40 M92 40 q-6 -4 -6 -10 q6 2 6 10 q6 -4 6 -10 q-6 2 -6 10'/>", col, op, 1)
    if name == "none":
        return ("none", "auto")
    raise KeyError(name)


def css(spec, C):
    acc = spec.get("ink") or C.get("acc", "#8a6a4a")
    ink = C.get("ink", "#222")
    glow = spec.get("glow", "#ffffff")
    op = spec.get("op", ".10")
    tx, txs = TEX(spec.get("tex", "paper"), ink)
    p1, p1s = PAT(spec.get("pat", "none"), acc, op)
    p2, p2s = PAT(spec.get("alt", spec.get("pat", "none")), acc, op)
    dk, dks = TEX(spec.get("dark", "velvet"), "#000000")
    dp, dps = PAT(spec.get("darkpat", "none"), spec.get("darkink", C.get("gold", "#c9a65a")), spec.get("darkop", ".08"))
    g1 = f"radial-gradient(120% 70% at 0% 0%,color-mix(in srgb,{glow} 55%,transparent),transparent 60%)"
    g2 = f"radial-gradient(110% 70% at 100% 100%,color-mix(in srgb,{glow} 50%,transparent),transparent 62%)"
    light = "section:not(.dark):not(.bd-dk),section.menu:not(.bd-dk)"
    out = [
        # 明るい項目：質感＋模様＋角の光（奇数・偶数で模様と光の位置を切り替える）
        f"{light}{{background-image:{g1},{p1},{tx}!important;background-size:auto,{p1s},{txs}!important;background-repeat:no-repeat,repeat,repeat!important;background-attachment:scroll!important}}",
        f"section:not(.dark):not(.bd-dk):nth-of-type(even){{background-image:{g2},{p2},{tx}!important;background-size:auto,{p2s},{txs}!important}}",
        # 暗い項目・フッター：上質な暗い質感
        f"section.dark:not(.menu),section.bd-dk,footer{{background-image:radial-gradient(90% 60% at 50% 0%,rgba(255,255,255,.07),transparent 70%),{dp},{dk}!important;"
        f"background-size:auto,{dps},{dks}!important;background-repeat:no-repeat,repeat,repeat!important}}",
        # 暗い項目の説明文は明るく（暗い地に暗い字で読めなくなるのを防ぐ）
        "section.bd-dk .lead,section.dark:not(.menu) .lead{color:rgba(255,255,255,.82)!important}",
        # 本文の下地：項目の間に見える body にも質感
        f"body{{background-image:{tx};background-size:{txs}}}",
        # 項目のつなぎ目に細い飾り線
        f"section:not(.dark):not(.bd-dk)+section:not(.dark):not(.bd-dk)::before{{content:'';position:absolute;left:50%;top:0;width:min(220px,46%);height:1px;transform:translateX(-50%);"
        f"background:linear-gradient(90deg,transparent,color-mix(in srgb,{acc} 45%,transparent),transparent);pointer-events:none}}",
    ]
    return "".join(out)


_DARKVAR = ("var(--main)", "var(--main2)", "var(--s-dark)", "var(--ink)")


def _is_dark(v):
    v = v.strip().lower()
    if any(v.startswith(d) for d in _DARKVAR):
        return True
    m = re.match(r"#([0-9a-f]{3}|[0-9a-f]{6})\b", v)
    if not m:
        return False
    r, g, b = _hex(m.group(1))
    return (r * 299 + g * 587 + b * 114) / 1000 < 90


def mark_dark(html):
    """ジャンルのCSSで暗い背景にしている項目（.dark が付いていないもの）に bd-dk を付ける"""
    css = "".join(re.findall(r"<style[^>]*>(.*?)</style>", html, re.S))
    def sub(m):
        cls, id_ = m.group(1), m.group(2)
        if "dark" in cls.split():
            return m.group(0)
        sels = [re.escape("." + cls.split()[0]), re.escape("#" + id_)] if cls else [re.escape("#" + id_)]
        for sel in sels:
            for r in re.finditer(r"(?:^|[},])\s*(?:section)?" + sel + r"\s*\{([^}]*)\}", css):
                for v in re.findall(r"background(?:-color)?\s*:\s*([^;!}]+)", r.group(1)):
                    if _is_dark(v):
                        return f'<section class="{cls} bd-dk" id="{id_}"'
        return m.group(0)
    return re.sub(r'<section class="([^"]*)" id="([^"]*)"', sub, html)


def hero_name(html):
    """写真のトップで、店名の色が暗いと写真に沈む。色味を残したまま明るくする"""
    if "fv-photo" not in html:
        return ""
    cols = re.findall(r"\.fv h1 \.nm\{[^}]*?[;{]color:(#[0-9A-Fa-f]{3,6})", html)
    if not cols:
        return ""
    r, g, b = _hex(cols[-1])
    if (r * 299 + g * 587 + b * 114) / 1000 >= 150:
        return ""
    lt = "#%02X%02X%02X" % tuple(int(c + (w - c) * .9) for c, w in zip((r, g, b), (252, 246, 234)))
    return (f".fv-photo h1 .nm,.fv-photo h1 .nm2{{color:{lt}!important;"
            "text-shadow:0 2px 6px rgba(0,0,0,.35),0 4px 26px rgba(0,0,0,.45)!important}")


def apply(html, spec, G):
    if not spec:
        return html
    html = mark_dark(html)
    return html.replace("</head>", f'<style id="backdrop">{css(spec, G.get("colors", {}))}{hero_name(html)}</style></head>', 1)
