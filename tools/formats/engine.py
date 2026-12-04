#!/usr/bin/env python3
"""DCデモサイト フォーマットv2 の共通エンジン。

ジャンルごとの設定（genres/<ジャンル>.py の G）を受け取って、1ファイル完結の index.html を作る。
  python3 tools/formats/build.py <ジャンル名|all>   → templates/<ジャンル>/index.html と place.json

共通で入るもの（format v2）：ファーストビュー／ページ内ナビ／使い方で選ぶ／お品書き（ジャンル独自）／
シグネチャー（ジャンル独自）／仕事・こだわり／店主のあいさつ／席・空間／評判／流れ（出前・初めての方へ等）／
予約（5万円）＋LINE（3万円）／お知らせ＋店休日カレンダー／よくある質問／営業時間・アクセス／固定ボタン／フッター
"""
import re, json, math, random, urllib.parse
from html import escape as E

# ---------------------------------------------------------------- 部品
def blob(cx, cy, rx, ry, n=9, jit=.13, seed=1, rot=0, spiky=0):
    r = random.Random(seed); pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        k = 1 + r.uniform(-jit, jit) + (spiky if i % 2 else -spiky)
        x = rx * k * math.cos(a); y = ry * k * math.sin(a)
        ca, sa = math.cos(rot), math.sin(rot)
        pts.append((cx + x * ca - y * sa, cy + x * sa + y * ca))
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f"C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}"
    return d + "Z"

def uri(svg):
    return 'url("data:image/svg+xml,' + urllib.parse.quote(svg, safe=" =:/;,'") + '")'

def noise(r, g, b, a=.09, freq=".85", seed=3):
    return uri(f"<svg xmlns='http://www.w3.org/2000/svg' width='260' height='260'><filter id='a'><feTurbulence type='fractalNoise' baseFrequency='{freq}' numOctaves='2' seed='{seed}'/><feColorMatrix values='0 0 0 0 {r} 0 0 0 0 {g} 0 0 0 0 {b} 0 0 0 {a} 0'/></filter><rect width='260' height='260' filter='url(#a)'/></svg>")

def fibers(r, g, b, a=.5):
    return uri(f"<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='b'><feTurbulence type='fractalNoise' baseFrequency='.012 .09' numOctaves='3' seed='8'/><feColorMatrix values='0 0 0 0 {r} 0 0 0 0 {g} 0 0 0 0 {b} 0 0 0 {a} -.18'/></filter><rect width='300' height='300' filter='url(#b)'/></svg>")

def grain_wood(r=.55, g=.40, b=.22, a=.55):
    return uri(f"<svg xmlns='http://www.w3.org/2000/svg' width='600' height='300'><filter id='w'><feTurbulence type='fractalNoise' baseFrequency='.003 .12' numOctaves='4' seed='21'/><feColorMatrix values='0 0 0 0 {r} 0 0 0 0 {g} 0 0 0 0 {b} 0 0 0 {a} -.12'/></filter><rect width='600' height='300' filter='url(#w)'/></svg>")

def seigaiha(col="#fff", op=.10):
    s = f"<svg xmlns='http://www.w3.org/2000/svg' width='80' height='40'><g fill='none' stroke='{col}' stroke-opacity='{op}' stroke-width='1.2'>"
    for cx, cy in [(0, 40), (80, 40), (40, 20), (40, 60), (0, 0), (80, 0)]:
        for rr in (38, 30, 22, 14, 6): s += f"<circle cx='{cx}' cy='{cy}' r='{rr}'/>"
    return uri(s + "</g></svg>")

def dots(col="#000", op=.06, step=18, r=1.4):
    return uri(f"<svg xmlns='http://www.w3.org/2000/svg' width='{step}' height='{step}'><circle cx='{step/2}' cy='{step/2}' r='{r}' fill='{col}' fill-opacity='{op}'/></svg>")

def grid(col="#000", op=.06, step=24):
    return uri(f"<svg xmlns='http://www.w3.org/2000/svg' width='{step}' height='{step}'><path d='M{step} 0V{step}H0' fill='none' stroke='{col}' stroke-opacity='{op}'/></svg>")

def stripes(col="#000", op=.05, w=10):
    return uri(f"<svg xmlns='http://www.w3.org/2000/svg' width='{w*2}' height='{w*2}'><path d='M0 {w*2}L{w*2} 0' stroke='{col}' stroke-opacity='{op}' stroke-width='{w*.6}'/></svg>")

def asanoha(col="#C9933A", op=.13):
    a = f"<svg xmlns='http://www.w3.org/2000/svg' width='60' height='104'><g stroke='{col}' stroke-opacity='{op}' stroke-width='1' fill='none'>"
    for (x1, y1, x2, y2) in [(0,0,30,52),(60,0,30,52),(0,104,30,52),(60,104,30,52),(30,0,30,104),(0,0,0,104),(60,0,60,104),(0,52,60,52),(0,0,30,17),(60,0,30,17),(0,104,30,87),(60,104,30,87),(0,52,30,35),(60,52,30,35),(0,52,30,69),(60,52,30,69)]:
        a += f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}'/>"
    return uri(a + "</g></svg>")

CAP = '<p class="cap">※イラストはイメージです。ご契約後、お店の写真に差し替えます。</p>'
PCAP = '<p class="cap">※写真はイメージです。ご契約後、お店の写真に差し替えます。</p>'

def capfor(x):
    """中身に写真(<img>)があれば写真の注記、SVGだけならイラストの注記"""
    return PCAP if "<img" in (x or "") else CAP

def photo(src, alt, w=900, h=600, cls="ph", lazy=True):
    """写真1枚。src は img/ 以下の自前ファイルか、商用利用OKの配布元（Unsplash/Pexels/Pixabay）のURL。
    出典は place.json の images に残す。"""
    lz = ' loading="lazy" decoding="async"' if lazy else ""
    return f'<img class="{cls}" src="{E(src)}" alt="{E(alt)}" width="{w}" height="{h}"{lz}>'

# simple-icons (CC0) のロゴ。形・比率は変えない
SNS = {"Instagram": ["FF0069", "M7.0301.084c-1.2768.0602-2.1487.264-2.911.5634-.7888.3075-1.4575.72-2.1228 1.3877-.6652.6677-1.075 1.3368-1.3802 2.127-.2954.7638-.4956 1.6365-.552 2.914-.0564 1.2775-.0689 1.6882-.0626 4.947.0062 3.2586.0206 3.6671.0825 4.9473.061 1.2765.264 2.1482.5635 2.9107.308.7889.72 1.4573 1.388 2.1228.6679.6655 1.3365 1.0743 2.1285 1.38.7632.295 1.6361.4961 2.9134.552 1.2773.056 1.6884.069 4.9462.0627 3.2578-.0062 3.668-.0207 4.9478-.0814 1.28-.0607 2.147-.2652 2.9098-.5633.7889-.3086 1.4578-.72 2.1228-1.3881.665-.6682 1.0745-1.3378 1.3795-2.1284.2957-.7632.4966-1.636.552-2.9124.056-1.2809.0692-1.6898.063-4.948-.0063-3.2583-.021-3.6668-.0817-4.9465-.0607-1.2797-.264-2.1487-.5633-2.9117-.3084-.7889-.72-1.4568-1.3876-2.1228C21.2982 1.33 20.628.9208 19.8378.6165 19.074.321 18.2017.1197 16.9244.0645 15.6471.0093 15.236-.005 11.977.0014 8.718.0076 8.31.0215 7.0301.0839m.1402 21.6932c-1.17-.0509-1.8053-.2453-2.2287-.408-.5606-.216-.96-.4771-1.3819-.895-.422-.4178-.6811-.8186-.9-1.378-.1644-.4234-.3624-1.058-.4171-2.228-.0595-1.2645-.072-1.6442-.079-4.848-.007-3.2037.0053-3.583.0607-4.848.05-1.169.2456-1.805.408-2.2282.216-.5613.4762-.96.895-1.3816.4188-.4217.8184-.6814 1.3783-.9003.423-.1651 1.0575-.3614 2.227-.4171 1.2655-.06 1.6447-.072 4.848-.079 3.2033-.007 3.5835.005 4.8495.0608 1.169.0508 1.8053.2445 2.228.408.5608.216.96.4754 1.3816.895.4217.4194.6816.8176.9005 1.3787.1653.4217.3617 1.056.4169 2.2263.0602 1.2655.0739 1.645.0796 4.848.0058 3.203-.0055 3.5834-.061 4.848-.051 1.17-.245 1.8055-.408 2.2294-.216.5604-.4763.96-.8954 1.3814-.419.4215-.8181.6811-1.3783.9-.4224.1649-1.0577.3617-2.2262.4174-1.2656.0595-1.6448.072-4.8493.079-3.2045.007-3.5825-.006-4.848-.0608M16.953 5.5864A1.44 1.44 0 1 0 18.39 4.144a1.44 1.44 0 0 0-1.437 1.4424M5.8385 12.012c.0067 3.4032 2.7706 6.1557 6.173 6.1493 3.4026-.0065 6.157-2.7701 6.1506-6.1733-.0065-3.4032-2.771-6.1565-6.174-6.1498-3.403.0067-6.156 2.771-6.1496 6.1738M8 12.0077a4 4 0 1 1 4.008 3.9921A3.9996 3.9996 0 0 1 8 12.0077"], "LINE": ["00C300", "M19.365 9.863c.349 0 .63.285.63.631 0 .345-.281.63-.63.63H17.61v1.125h1.755c.349 0 .63.283.63.63 0 .344-.281.629-.63.629h-2.386c-.345 0-.627-.285-.627-.629V8.108c0-.345.282-.63.63-.63h2.386c.346 0 .627.285.627.63 0 .349-.281.63-.63.63H17.61v1.125h1.755zm-3.855 3.016c0 .27-.174.51-.432.596-.064.021-.133.031-.199.031-.211 0-.391-.09-.51-.25l-2.443-3.317v2.94c0 .344-.279.629-.631.629-.346 0-.626-.285-.626-.629V8.108c0-.27.173-.51.43-.595.06-.023.136-.033.194-.033.195 0 .375.104.495.254l2.462 3.33V8.108c0-.345.282-.63.63-.63.345 0 .63.285.63.63v4.771zm-5.741 0c0 .344-.282.629-.631.629-.345 0-.627-.285-.627-.629V8.108c0-.345.282-.63.63-.63.346 0 .628.285.628.63v4.771zm-2.466.629H4.917c-.345 0-.63-.285-.63-.629V8.108c0-.345.285-.63.63-.63.348 0 .63.285.63.63v4.141h1.756c.348 0 .629.283.629.63 0 .344-.282.629-.629.629M24 10.314C24 4.943 18.615.572 12 .572S0 4.943 0 10.314c0 4.811 4.27 8.842 10.035 9.608.391.082.923.258 1.058.59.12.301.079.766.038 1.08l-.164 1.02c-.045.301-.24 1.186 1.049.645 1.291-.539 6.916-4.078 9.436-6.975C23.176 14.393 24 12.458 24 10.314"], "X": ["000000", "M14.234 10.162 22.977 0h-2.072l-7.591 8.824L7.251 0H.258l9.168 13.343L.258 24H2.33l8.016-9.318L16.749 24h6.993zm-2.837 3.299-.929-1.329L3.076 1.56h3.182l5.965 8.532.929 1.329 7.754 11.09h-3.182z"], "Facebook": ["0866FF", "M9.101 23.691v-7.98H6.627v-3.667h2.474v-1.58c0-4.085 1.848-5.978 5.858-5.978.401 0 .955.042 1.468.103a8.68 8.68 0 0 1 1.141.195v3.325a8.623 8.623 0 0 0-.653-.036 26.805 26.805 0 0 0-.733-.009c-.707 0-1.259.096-1.675.309a1.686 1.686 0 0 0-.679.622c-.258.42-.374.995-.374 1.752v1.297h3.919l-.386 2.103-.287 1.564h-3.246v8.245C19.396 23.238 24 18.179 24 12.044c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.628 3.874 10.35 9.101 11.647Z"], "TikTok": ["000000", "M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z"], "YouTube": ["FF0000", "M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z"], "Googleマップ": ["4285F4", "M19.527 4.799c1.212 2.608.937 5.678-.405 8.173-1.101 2.047-2.744 3.74-4.098 5.614-.619.858-1.244 1.75-1.669 2.727-.141.325-.263.658-.383.992-.121.333-.224.673-.34 1.008-.109.314-.236.684-.627.687h-.007c-.466-.001-.579-.53-.695-.887-.284-.874-.581-1.713-1.019-2.525-.51-.944-1.145-1.817-1.79-2.671L19.527 4.799zM8.545 7.705l-3.959 4.707c.724 1.54 1.821 2.863 2.871 4.18.247.31.494.622.737.936l4.984-5.925-.029.01c-1.741.601-3.691-.291-4.392-1.987a3.377 3.377 0 0 1-.209-.716c-.063-.437-.077-.761-.004-1.198l.001-.007zM5.492 3.149l-.003.004c-1.947 2.466-2.281 5.88-1.117 8.77l4.785-5.689-.058-.05-3.607-3.035zM14.661.436l-3.838 4.563a.295.295 0 0 1 .027-.01c1.6-.551 3.403.15 4.22 1.626.176.319.323.683.377 1.045.068.446.085.773.012 1.22l-.003.016 3.836-4.561A8.382 8.382 0 0 0 14.67.439l-.009-.003zM9.466 5.868L14.162.285l-.047-.012A8.31 8.31 0 0 0 11.986 0a8.439 8.439 0 0 0-6.169 2.766l-.016.018 3.665 3.084z"]}

def sns_row(links=None):
    """フッターのSNS連携イメージ。links に {"Instagram": "https://…"} があれば実リンク、無ければ無効"""
    links = links or {}
    out = ""
    for n, (hexc, path) in SNS.items():
        ic = f'<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#{hexc}" d="{path}"/></svg>'
        if links.get(n):
            out += f'<a class="sns-i" href="{E(links[n])}" target="_blank" rel="noopener" aria-label="{n}">{ic}</a>'
        else:
            out += f'<span class="sns-i" role="img" aria-label="{n}（連携イメージ）" aria-disabled="true">{ic}</span>'
    return (f'<div class="sns"><p class="sns-t">SNSとの連携イメージ<span class="tag">3万円プランの機能イメージ</span></p><div class="sns-row">{out}</div>'
            '<p class="sns-n">ご契約後、お店のアカウントとつなげます（リンクはサンプルのため無効）</p></div>')
DNUM = {"日": 0, "月": 1, "火": 2, "水": 3, "木": 4, "金": 5, "土": 6}

def hours_js(place):
    """place.json の hours から {0:[["11:00","15:00"]],…} を作る"""
    out = {}
    for h in place.get("hours", []):
        d = DNUM[h["day"]]; t = h["text"]
        if "定休" in t or "休" == t.strip(): out[d] = []; continue
        if "〜" not in t.replace("～", "〜"): out[d] = None; continue  # 営業時間が不明の曜日（「要確認」など）は null
        sl = []
        for part in t.split(","):
            part = re.sub(r"[（(][^）)]*[）)]", "", part)  # 「（最終受付17:00）」などの括弧書きは判定に使わない
            a, b = [x.strip() for x in part.replace("～", "〜").split("〜")]
            sl.append([a, b])
        out[d] = sl
    return "{" + ",".join(f"{k}:{json.dumps(v)}" for k, v in sorted(out.items())) + "}"

# ---------------------------------------------------------------- セクション部品
def sec(cls, id_, inner, dark=False, extra=""):
    return f'<section class="{cls}{" dark" if dark else ""}" id="{id_}"{extra}><div class="wrap">{inner}</div></section>'

def h2(t, lead=None, tag=None):
    s = (f'<span class="tag">{tag}</span>' if tag else "") + f"<h2>{t}</h2>"
    return s + (f'<p class="lead">{lead}</p>' if lead else "")

def scene(title, lead, cards, style="fuda"):
    """cards: [(ラベル, 説明(改行は<br>), href, icon_svg_inner or None)]"""
    if style == "fuda":
        items = "".join(f'<a href="{h}"><b>{l}</b><small>{s}</small></a>' for l, s, h, *_ in cards)
    else:
        items = ""
        for c in cards:
            ic = f'<svg viewBox="0 0 26 26" aria-hidden="true">{c[3]}</svg>' if len(c) > 3 and c[3] else ""
            items += f'<a href="{c[2]}">{ic}<b>{c[0]}</b><small>{c[1]}</small></a>'
    return sec("scene", "scene", h2(title, lead) + f'<div class="cards {style}">{items}</div>')

def menu_tiers(title, lead, tiers, extra_list=None, note="価格はすべて税込です。", dark=True):
    """tiers: [(ランク表示, 品名, 価格, 単位, バッジ, 説明, svg, top?)]"""
    t = ""
    for rank, nm, pr, unit, badge, desc, svg, top in tiers:
        b = f'<span class="badge">{badge}</span>' if badge else ""
        t += (f'<div class="tier{" top" if top else ""}"><div class="head"><span class="rank">{rank}</span><div class="row"><span class="nm">{nm}{b}</span>'
              f'<span class="pr">{pr}<small>{unit}</small></span></div></div><div><p>{desc}</p>{svg}</div></div>')
    ex = ""
    if extra_list:
        ex = '<ul class="ala">' + "".join(f"<li><span>{n}</span><span></span><span>{p}</span></li>" for n, p in extra_list) + "</ul>"
    return sec("menu", "menu", h2(title, lead) + f'<div class="tiers">{t}</div>{capfor(t)}{ex}<p class="cap">{note}</p>', dark=dark)

def menu_cards(title, lead, items, extra_list=None, note="価格はすべて税込です。", dark=True, cols=3):
    """items: [(品名, 価格, バッジ, 説明, svg)]  看板メニューを皿・器のイラストつきで並べる"""
    t = "".join(f'<div class="mcard"><div class="mill">{svg}</div><div class="row"><span class="nm">{nm}{f"<span class=badge>{bd}</span>" if bd else ""}</span><span class="pr">{pr}</span></div><p>{d}</p></div>'
                for nm, pr, bd, d, svg in items)
    ex = ""
    if extra_list:
        ex = '<ul class="ala">' + "".join(f"<li><span>{n}</span><span></span><span>{p}</span></li>" for n, p in extra_list) + "</ul>"
    return sec("menu", "menu", h2(title, lead) + f'<div class="mcards c{cols}">{t}</div>{capfor(t)}{ex}<p class="cap">{note}</p>', dark=dark)

def price_table(title, lead, groups, note="価格はすべて税込です。", dark=False, tag=None):
    """groups: [(グループ名, [(メニュー, 所要時間 or '', 価格)])]  美容室・整体などの早見表"""
    t = ""
    for g, rows in groups:
        t += f'<div class="pgroup"><h3>{g}</h3><table class="ptable">' + "".join(
            f'<tr><th>{m}</th><td class="tm">{tm}</td><td class="pp">{p}</td></tr>' for m, tm, p in rows) + "</table></div>"
    return sec("menu", "menu", h2(title, lead, tag) + f'<div class="pgroups">{t}</div><p class="cap">{note}</p>', dark=dark)

def work(title, svg, jobs, note=None, id_="work"):
    j = "".join(f'<div class="job"><b>{a}</b><p>{b}</p></div>' for a, b in jobs)
    n = f'<p class="cap">{note}</p>' if note else ""
    return sec("work", id_, h2(title) + f'<div class="grid"><div>{svg}{capfor(svg)}</div><div class="jobs">{j}</div></div>{n}')

def greeting(title, lines, role, name, inkan=None, vertical=True, kari="仮の文章です。ご契約時に、オーナー様のお言葉で書き直します。"):
    body = "<br>".join(lines)
    ink = f'<span class="inkan">{inkan}</span>' if inkan else ""
    cls = "tate" if vertical else "yoko"
    return sec("aisatsu", "aisatsu", f'<h2>{title}</h2><div class="box {cls}-box"><p class="{cls}">{body}</p><p class="sign"><span>{role}　<b>{name}</b></span>{ink}</p></div><p class="kari">{kari}</p>', dark=True)

def space(title, svg, items, id_="seats", lead=None):
    li = "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in items)
    return sec("seats", id_, h2(title, lead) + f'<div class="grid"><div>{svg}{capfor(svg)}</div><ul class="seatlist">{li}</ul></div>')

def review(place, heads):
    if not place.get("rating") or (place.get("review_count") or 0) < 10: return ""
    r = place["rating"]
    pts = "".join(f"<div><b>{h}</b>{p}。</div>" for h, p in zip(heads, place.get("review_points", [])))
    return sec("rep", "review", h2("評判のポイント") +
               f'<div class="score"><span class="n">{r}</span><div><div class="stars" aria-label="5点中{r}点">★★★★★<i style="width:{r/5*100:.0f}%">★★★★★</i></div><small>Googleの口コミ {place["review_count"]}件</small></div></div>'
               f'<div class="points">{pts}</div><p class="cap">口コミの傾向を要約したものです。</p>', dark=True)

def flow(id_, title, lead, svg, extra, steps):
    st = "".join(f"<li><div><b>{a}</b><br>{b}</div></li>" for a, b in steps)
    left = f"<div>{svg or ''}{capfor(svg) if svg else ''}{extra}</div>" if (svg or extra) else ""
    return sec("demae", id_, h2(title, lead) + f'<div class="grid">{left}<ol class="flow">{st}</ol></div>')

def reserve(title="ご予約", lead="日にち・人数・時間を選ぶだけ。定休日は選べないようになっています。", mode="people", menus=None, line_text="新メニューや臨時休業をお知らせ。"):
    if mode == "people":
        mid = '<label>人数</label><div class="cnt"><button type="button" id="rv-minus" aria-label="1人減らす">−</button><output id="rv-n">2人</output><button type="button" id="rv-plus" aria-label="1人増やす">＋</button></div>'
    else:
        mid = '<label>メニュー</label><div class="chips" id="rv-menu">' + "".join(f'<button type="button" aria-pressed="{"true" if i==0 else "false"}">{m}</button>' for i, m in enumerate(menus or [])) + "</div>"
    form = (f'<form class="rv-box" onsubmit="return false"><label>日にち</label><div class="chips" id="rv-days"></div>{mid}'
            '<label>時間</label><div class="chips" id="rv-times"></div><button type="submit" id="rv-go">この内容で予約する</button><p id="rv-msg" role="status"></p></form>')
    line = (f'<div class="line-box"><div class="qr" aria-hidden="true"></div><div><span class="tag">3万円プランの機能イメージ</span>'
            f'<p><b>LINEで友だち追加</b><br>{line_text}</p><span class="lbtn" aria-disabled="true">友だち追加</span></div></div>')
    if mode == "none":  # 予約のない業態：LINEの案内だけ出す
        return sec("rv", "reserve", h2(title, lead, "3万円プランの機能イメージ") + line, extra=' data-noreserve="1"')
    return sec("rv", "reserve", h2(title, lead, "5万円プランの機能イメージ") + form + line)

def news(items, closed_label):
    li = "".join(f"<li><time>{d}</time><span>{t}</span></li>" for d, t in items)
    return sec("news", "news", h2("お知らせ") + f'<div class="grid"><div><ul>{li}</ul><p class="cap">表示例です。LINEで送っていただければ更新します（保守・管理に含まれます）。</p></div>'
               '<div class="cal"><h3 id="cal-t">今月の店休日</h3><table><thead><tr><th>日</th><th>月</th><th>火</th><th>水</th><th>木</th><th>金</th><th>土</th></tr></thead><tbody id="cal-b"></tbody></table>'
               f'<p class="legend"><span></span>{closed_label}　臨時のお休みもここに表示できます</p></div></div>')

def faq(qas):
    ask = '<span class="fusen">お店に確認して記入します</span>'
    d = "".join(f"<details><summary>{q}</summary><p>{a if a else ask}</p></details>" for q, a in qas)
    return sec("faq", "faq", h2("よくあるご質問") + d + '<p class="cap">確認する項目は、オーナー様に伺って公開前に埋めます。</p>')

def access(place, station, maps_q, title="営業時間・アクセス"):
    rows = "".join(f'<tr data-d="{DNUM[h["day"]]}"><th>{h["day"]}曜</th><td>{h["text"].replace(", ", ",<br>")}</td></tr>' for h in place["hours"])
    return sec("access", "access", h2(title) +
               f'<div class="grid"><div><table class="hours">{rows}</table></div><div class="info"><p>{place.get("address") or "住所は、お店に確認して記入します"}</p><p>{station}</p>'
               + (f'<p><a class="tel" href="tel:{place["phone_digits"]}">{place["phone"]}</a></p>' if place.get("phone") else '') +
               f'<iframe class="map" loading="lazy" title="地図" src="https://www.google.com/maps?q={maps_q}&z=16&output=embed"></iframe>'
               f'<div class="alinks"><a href="{place["google_maps_url"]}" target="_blank" rel="noopener">Googleマップで開く</a><button type="button" id="share">このお店を友だちに送る</button></div></div></div>', dark=True)

# ---------------------------------------------------------------- ページ
ICONS = {
    "menu": '<rect x="5" y="3" width="16" height="20" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M9 8h8M9 12h8M9 16h5" stroke="currentColor" stroke-width="1.6"/>',
    "cal": '<rect x="3" y="5" width="20" height="17" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M3 10h20M8 3v4M18 3v4" stroke="currentColor" stroke-width="1.6"/>',
    "pin": '<path d="M13 23s-7-7-7-12a7 7 0 0 1 14 0c0 5-7 12-7 12z" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="13" cy="11" r="2.4" fill="currentColor"/>',
    "oke": '<ellipse cx="13" cy="15" rx="10" ry="5" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M3 15v3q10 6 20 0v-3" fill="none" stroke="currentColor" stroke-width="1.6"/>',
    "seat": '<path d="M6 4v10h14M6 14v8M20 14v8M10 9h10" fill="none" stroke="currentColor" stroke-width="1.6"/>',
    "first": '<circle cx="13" cy="13" r="10" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M13 7v7l4 3" fill="none" stroke="currentColor" stroke-width="1.6"/>',
    "bag": '<path d="M5 9h16l-1 13H6zM9 9V7a4 4 0 0 1 8 0v2" fill="none" stroke="currentColor" stroke-width="1.6"/>',
    "house": '<path d="M3 12 13 4l10 8M6 10v12h14V10" fill="none" stroke="currentColor" stroke-width="1.6"/>',
    "talk": '<path d="M4 5h18v12H11l-5 4v-4H4z" fill="none" stroke="currentColor" stroke-width="1.6"/>',
}

STATUS_JS = r"""
const WD=["日","月","火","水","木","金","土"];
const toMin=s=>{const[h,m]=s.split(":").map(Number);return h*60+m};
function nowJST(){const p=new Intl.DateTimeFormat("en-US",{timeZone:"Asia/Tokyo",weekday:"short",hour:"2-digit",minute:"2-digit",hour12:false}).formatToParts(new Date());const g=t=>p.find(x=>x.type===t).value;return{d:["Sun","Mon","Tue","Wed","Thu","Fri","Sat"].indexOf(g("weekday")),m:(+g("hour")%24)*60+ +g("minute")}}
function nextOpen(d,m){for(let i=0;i<8;i++){const dd=(d+i)%7;for(const[s]of HOURS[dd]||[]){if(i>0||toMin(s)>m)return i===0?`本日 ${s}から`:i===1?`明日 ${s}から`:`${WD[dd]}曜 ${s}から`}}return""}
function renderStatus(){const {d,m}=nowJST(),el=document.getElementById("status"),tx=document.getElementById("status-text");if(!el)return;
 if(HOURS[d]===null){el.classList.remove("open","closed");tx.innerHTML="<b>営業時間</b>　お店にご確認ください";document.querySelectorAll("tr[data-d]").forEach(r=>r.classList.toggle("today",+r.dataset.d===d));return}
 const slots=HOURS[d]||[];const cur=slots.find(([s,e])=>m>=toMin(s)&&m<toMin(e));el.classList.remove("open","closed");
 if(cur){el.classList.add("open");tx.innerHTML=`<b>営業中</b>　${cur[1]}まで`}
 else if(!slots.length){el.classList.add("closed");tx.innerHTML=`<b>本日定休日</b>　${nextOpen(d,m)}`}
 else{el.classList.add("closed");tx.innerHTML=`<b>準備中</b>　${nextOpen(d,m)}`}
 document.querySelectorAll("tr[data-d]").forEach(r=>r.classList.toggle("today",+r.dataset.d===d));}
renderStatus();setInterval(renderStatus,60000);
(function(){const days=document.getElementById("rv-days"),times=document.getElementById("rv-times");if(!days)return;
 let n=2,selTime=null,selDay=null;const {d}=nowJST();const unit=window.RV_UNIT||"人";
 for(let i=0;i<10;i++){const dd=(d+i)%7,dt=new Date(Date.now()+i*864e5);const b=document.createElement("button");b.type="button";
  b.innerHTML=`${i===0?"今日":i===1?"明日":(dt.getMonth()+1)+"/"+dt.getDate()}<small>${WD[dd]}</small>`;
  if(HOURS[dd]!==null&&!(HOURS[dd]||[]).length){b.disabled=true;b.title="定休日"}
  b.onclick=()=>{selDay=dd;days.querySelectorAll("button").forEach(x=>x.setAttribute("aria-pressed","false"));b.setAttribute("aria-pressed","true");build()};
  b.setAttribute("aria-pressed","false");days.appendChild(b)}
 function build(){times.innerHTML="";selTime=null;for(const[s,e]of (HOURS[selDay]===null?[["10:00","18:00"]]:(HOURS[selDay]||[]))){for(let t=toMin(s);t<=toMin(e)-60;t+=30){const b=document.createElement("button");b.type="button";const l=`${Math.floor(t/60)}:${String(t%60).padStart(2,"0")}`;b.textContent=l;b.setAttribute("aria-pressed","false");b.onclick=()=>{selTime=l;times.querySelectorAll("button").forEach(x=>x.setAttribute("aria-pressed","false"));b.setAttribute("aria-pressed","true")};times.appendChild(b)}}}
 const first=[...days.querySelectorAll("button")].find(b=>!b.disabled);first&&first.click();
 const out=document.getElementById("rv-n");let menu="";
 if(out){document.getElementById("rv-minus").onclick=()=>{n=Math.max(1,n-1);out.textContent=n+"人"};document.getElementById("rv-plus").onclick=()=>{n=Math.min(12,n+1);out.textContent=n+"人"}}
 const mm=document.getElementById("rv-menu");if(mm){menu=mm.querySelector("button").textContent;mm.onclick=e=>{const b=e.target.closest("button");if(!b)return;mm.querySelectorAll("button").forEach(x=>x.setAttribute("aria-pressed","false"));b.setAttribute("aria-pressed","true");menu=b.textContent}}
 document.getElementById("rv-go").onclick=()=>{document.getElementById("rv-msg").textContent=selTime?`${out?n+"人":menu}・${selTime}で受け付けるイメージです（サンプルのため予約は送信されません）`:"時間を選んでください"};})();
(function(){const b=document.getElementById("cal-b");if(!b)return;const p=new Intl.DateTimeFormat("en-US",{timeZone:"Asia/Tokyo",year:"numeric",month:"numeric",day:"numeric"}).formatToParts(new Date());const g=t=>+p.find(x=>x.type===t).value;
 const y=g("year"),m=g("month"),today=g("day");document.getElementById("cal-t").textContent=m+"月の店休日";
 const first=new Date(y,m-1,1).getDay(),last=new Date(y,m,0).getDate();let h="<tr>";for(let i=0;i<first;i++)h+="<td></td>";
 for(let dd=1;dd<=last;dd++){const w=(first+dd-1)%7;const off=HOURS[w]!==null&&!(HOURS[w]||[]).length;h+=`<td class="${off?"off":""}${dd===today?" td":""}">${dd}</td>`;if(w===6&&dd<last)h+="</tr><tr>"}
 b.innerHTML=h+"</tr>";})();
"""

def drop_daily(html):
    """毎日・直近で更新しないと古くなる項目は作らない（2026-12-04）：空き状況（今日・明日／直近の空き）・日替わり・ブログ・日付入りの新着／イベント告知。お店側で毎日直せないため。make_shop の最終段でも呼ぶ"""
    html = re.sub(r'<section class="news[^"]*" id="news"[^>]*>.*?</section>\s*', "", html, flags=re.S)  # カレンダー形式の項目
    K = r"(?:k-aki|k-updates|k-blog|k-event|higawari|blog)"
    html = re.sub(r'<section class="[^"]*\b' + K + r'\b[^"]*" id="[^"]*"[^>]*>.*?</section>\s*', "", html, flags=re.S)
    html = re.sub(r'<li><a href="#' + K + r'">.*?</a></li>', "", html, flags=re.S)
    html = re.sub(r'<a href="#' + K + r'"[^>]*>.*?</a>', "", html, flags=re.S)
    return html


def page(G):
    P = G["place"]; C = G["colors"]; X = G["tex"]
    ticker = ""
    if G.get("ticker"):
        t = "".join(f"<span>{x}</span>" for x in G["ticker"]) * 2
        ticker = f'<div class="ticker" aria-label="お知らせ"><div class="tk">{t}</div></div>'
    nav = "".join(f'<li><a href="{h}"><svg viewBox="0 0 26 26" aria-hidden="true">{ICONS[i]}</svg>{l}</a></li>' for h, l, i in G["nav"])
    est = f'<span class="est">{G["est"]}</span>' if G.get("est") else ""
    ld = {"@context": "https://schema.org", "@type": G.get("schema", "LocalBusiness"), "name": P["name"], "telephone": P.get("phone"), "address": P.get("address")}
    if P.get("price_level"): ld["priceRange"] = P["price_level"]
    btn2 = G.get("btn2", ("#reserve", "予約する"))
    fixed2 = G.get("fixed2", ("#reserve", "予約"))
    name_html = G.get("name_html") or f'<small>{G.get("name_small","")}</small><span class="nm">{G["name_big"]}</span>'
    def _fit_nm(m):
        seg = re.sub(r"<[^>]+>", "", m.group(2))
        w = max((sum(0.55 if ord(c) < 0x250 else 1 for c in re.sub(r"&\w+;", "x", p)) for p in re.split(r"<br\s*/?>", m.group(2))), default=4)
        w = max(w, 2)
        return f'<span class="nm"{m.group(1)} style="--n:{w:.2f}">{m.group(2)}</span>'
    name_html = re.sub(r'<span class="nm"([^>]*)>(.*?)</span>', _fit_nm, name_html, flags=re.S)
    hi = G.get("hero_img")  # {"wide": "img/hero-wide.webp", "tall": "img/hero-tall.webp", "alt": "…"}  Geminiで作ったトップ画像
    if hi:
        hero_html = (f'<picture class="fv-bg"><source media="(max-width:700px)" srcset="{hi.get("tall") or hi["wide"]}">'
                     f'<img src="{hi["wide"]}" alt="{E(hi["alt"])}" width="1600" height="900" fetchpriority="high" decoding="async"></picture>')
        hero_box = f'<div class="hero-box">{est}{('<p class="cap">'+G["hero_cap"]+"</p>") if G.get("hero_cap") else (CAP if G.get("hero_illust") else PCAP)}</div>'
    else:
        hero_html = ""
        hero_box = f'<div class="hero-box">{est}{G["hero"]}{capfor(G["hero"])}</div>'
    ogimg = f'<meta property="og:image" content="{hi["wide"]}">' if hi else ""
    kana = f'<p class="kana">{P.get("name_kana","")}</p>' if P.get("name_kana") else ""
    SERIF = '"Shippori Mincho","Noto Serif JP",serif'
    extra_css = G.get("css", "")
    for _f in ("Zen Old Mincho","Oswald","Cormorant Garamond","Shippori Mincho B1","Klee One","Dela Gothic One","Bebas Neue","Zen Antique Soft","Yusei Magic","Kiwi Maru","M PLUS Rounded 1c","Hachi Maru Pop","Yuji Syuku","Mochiy Pop One","Zen Antique","Yuji Boku","Kaisei Decol","Zen Maru Gothic"):
        extra_css = extra_css.replace(_f, "Shippori Mincho")
    css = BASE_CSS.format(main="#2A1D12", main2="#3A2A1A", paper="#F7F2E8", wood="#EFE7D6", acc="#B85A1E",
                          ink="#2B211A", gold="#C08552", line="#E3D9C6", on="#F7F2E8", sub="#6E5F4E",
                          paper_bg="", wood_bg="", main_bg="", alt_bg="",
                          head=SERIF, body='"Noto Serif JP",serif', namefont=SERIF,
                          nameweight=700, radius="20px")
    return f'''<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>{P["name"]}｜{G["title_genre"]}｜{P["area"]}</title>
<meta name="description" content="{E(G["description"])}">
<meta property="og:type" content="website"><meta property="og:title" content="{E(P["name"])}｜{G["title_genre"]}"><meta property="og:description" content="{E(G["description"])}">{ogimg}
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Serif+JP:wght@400;500;600;700&family=Shippori+Mincho:wght@600;700;800&display=swap" rel="stylesheet">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{css}{extra_css}</style>
</head>
<body class="{G.get("body_class","")}">
<svg class="defs" aria-hidden="true" focusable="false"><defs>{G["defs"]}</defs></svg>
{ticker}
<header class="fv{" fv-photo" if hi else ""}" id="top">
 {hero_html}
 {G.get("topper","")}
 <div class="wrap">
  <p class="area">{G["area_line"]}</p>
  <h1>{name_html}</h1>
  {kana}
  <p class="catch">{G["catch"]}</p>
  <p class="status" id="status" role="status"><span class="dot"></span><span id="status-text">営業時間を確認しています</span></p>
  <div class="btns">{(f'<a class="btn acc" href="tel:{P["phone_digits"]}">電話する　{P["phone"]}</a>' if P.get("phone") else '')}<a class="btn line" href="{btn2[0]}">{btn2[1]}</a></div>
  {hero_box}
 </div>
</header>
<nav class="pnav" aria-label="ページ内リンク"><ul>{nav}</ul></nav>
{"".join(G["sections"])}
<footer><b>{P["name"]}</b>{P.get("address") or ""}{sns_row(G.get("sns"))}このページは株式会社DCが制作したサンプルです。</footer>
<nav class="fixed" aria-label="すぐに連絡">{(f'<a class="tel" href="tel:{P["phone_digits"]}">電話する</a>' if P.get("phone") else '')}<a href="{fixed2[0]}">{fixed2[1]}</a><a href="{P["google_maps_url"]}" target="_blank" rel="noopener">ルート</a></nav>
<script>
const HOURS={hours_js(P)};
{"window.RV_UNIT='menu';" if G.get("rv_menu") else ""}
{STATUS_JS}
document.getElementById("share").onclick=()=>{{const u=location.href,t={json.dumps(G["share_title"], ensure_ascii=False)};if(navigator.share){{navigator.share({{title:t,url:u}}).catch(()=>{{}})}}else{{window.open("https://social-plugins.line.me/lineit/share?url="+encodeURIComponent(u),"_blank","noopener")}}}};
{G.get("js","")}
(function(){{const fit=()=>document.querySelectorAll(".fv h1 .nm,.fv h1 .nm2").forEach(e=>{{e.style.fontSize="";const box=e.parentElement.clientWidth;let f=parseFloat(getComputedStyle(e).fontSize),n=0;e.style.display="inline-block";let w=e.scrollWidth;e.style.display="";while(w>box&&f>14&&n++<40){{f=f*Math.max(.8,box/w*.98);e.style.fontSize=f+"px";e.style.display="inline-block";w=e.scrollWidth;e.style.display=""}}}});fit();addEventListener("resize",fit);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(fit)}})();
(function(){{const SEL="p,h2,h3,summary,dd,th,td,span,div,.lead,.catch,.cap";const cnt=e=>{{const m={{}},sg={{}};let seg=0;const w=document.createTreeWalker(e,NodeFilter.SHOW_ALL);let n;while(n=w.nextNode()){{if(n.nodeType===1){{if(n.tagName==="WBR"||n.tagName==="BR")seg++;continue}}const t=n.nodeValue;for(let i=0;i<t.length;i++){{if(!t[i].trim())continue;const r=document.createRange();r.setStart(n,i);r.setEnd(n,i+1);const q=r.getClientRects()[0];if(!q)continue;const k=Math.round(q.top/4);m[k]=(m[k]||0)+1;(sg[seg]=sg[seg]||new Set()).add(k)}}}}const ks=Object.keys(m).map(Number).sort((a,b)=>a-b);const L=ks.map(k=>m[k]);L.split=Object.values(sg).some(x=>x.size>1);return L}};const bad=A=>A.split||(A.length>1&&A.some(n=>n<=2));const run=()=>{{const els=[...document.querySelectorAll(SEL)].filter(e=>!e.closest("h1,.nm"));els.forEach(e=>{{e.style.maxWidth="";e.style.fontSize=""}});els.forEach(e=>{{const cs=getComputedStyle(e);if(cs.writingMode!=="horizontal-tb"||e.closest(".ticker,svg,[hidden]")||!e.offsetParent)return;if(e.textContent.trim().length>140||e.querySelector("p,div,h2,h3,ul,ol,li,table,section,img,svg,button"))return;const L=cnt(e);if(!bad(L))return;const f0=parseFloat(cs.fontSize);e.style.fontSize="";const w=e.getBoundingClientRect().width;const ctr=cs.textAlign==="center";for(let i=1;i<=12;i++){{e.style.maxWidth=(w-i*4)+"px";if(ctr){{e.style.marginLeft="auto";e.style.marginRight="auto"}}if(!bad(cnt(e)))return}}e.style.maxWidth="";if(ctr){{e.style.marginLeft="";e.style.marginRight=""}}}})}};let tm;const go=()=>{{clearTimeout(tm);tm=setTimeout(run,120)}};addEventListener("resize",go);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(go);else addEventListener("load",go)}})();
</script>
</body>
</html>'''

BASE_CSS = """
:root{{--main:#2A1D12;--main2:#3A2A1A;--paper:#F7F2E8;--wood:#EFE7D6;--acc:#B85A1E;--ink:#2B211A;--gold:#C08552;--line:#E3D9C6;--on:#F7F2E8;--sub:#6E5F4E;--r:20px;--card:#FFFEFA;--sh:0 12px 32px -20px rgba(59,42,20,.35)}}
*{{box-sizing:border-box;margin:0;padding:0}}
html{{scroll-behavior:smooth}}
body{{font-family:{body};font-size:16px;line-height:1.9;letter-spacing:.04em;color:var(--ink);background:var(--paper)}}
a{{color:inherit}}
.defs{{position:absolute;width:0;height:0;overflow:hidden}}
.wrap{{max-width:1080px;margin:0 auto;padding:0 20px}}
.cap{{font-size:12px;color:var(--sub);margin-top:6px;letter-spacing:.02em}}
.dark .cap,.fv .cap{{color:color-mix(in srgb,var(--on) 70%,transparent)}}
.tag{{display:inline-block;font-size:12px;font-weight:700;letter-spacing:.22em;color:var(--acc);border:1px solid color-mix(in srgb,var(--acc) 45%,transparent);padding:3px 12px;border-radius:999px;margin-bottom:12px}}
h2{{font-family:{head};font-weight:700;font-size:30px;line-height:1.45;letter-spacing:.06em}}
h3{{font-family:{head}}}
.lead{{margin-top:12px;max-width:34em;color:var(--sub)}}
.dark .lead{{color:color-mix(in srgb,var(--on) 78%,transparent)}}
section{{padding:88px 0;position:relative}}
.dark{{background:var(--main);color:var(--on)}}
.ticker{{background:var(--paper);color:var(--ink);border-bottom:1px solid var(--line);overflow:hidden;white-space:nowrap;font-size:13px;font-weight:700}}
.ticker .tk{{display:inline-block;padding:6px 0;animation:tick 40s linear infinite}}
.ticker span{{margin-right:3em}}
@keyframes tick{{to{{transform:translateX(-50%)}}}}
.fv{{background:var(--main);color:var(--on);overflow:hidden;position:relative}}
.fv .wrap{{display:grid;gap:8px;padding-top:34px}}
.fv .area{{font-size:13px;letter-spacing:.3em;opacity:.85}}
.fv h1{{font-family:{namefont};font-weight:{nameweight};line-height:1.05;letter-spacing:.06em}}
.fv h1 small{{display:block;font-size:20px;letter-spacing:.3em;font-weight:700;margin-bottom:6px}}
.fv h1{{container-type:inline-size}}
.fv h1 .nm{{font-size:min(clamp(64px,19vw,140px),calc(100cqw / (var(--n,6) * 1.1)));display:block;white-space:nowrap}}
.fv h1 .nm2{{white-space:nowrap;max-width:100%}}
h1,.fv h1 small{{text-wrap:balance;word-break:keep-all;overflow-wrap:anywhere;line-break:strict}}
.catch,.area,.kana{{text-wrap-style:balance;word-break:auto-phrase;overflow-wrap:anywhere;line-break:strict}}
footer,footer b,em,dd,dt,label,a,span{{text-wrap-style:balance;word-break:auto-phrase;line-break:strict}}
th,td{{overflow-wrap:break-word}}
h2{{text-wrap-style:balance;word-break:keep-all;overflow-wrap:break-word;line-break:strict}}
h3{{text-wrap-style:balance;word-break:auto-phrase;overflow-wrap:break-word;line-break:strict}}
p,li,td,th,summary,dd,.lead,.cap,.note,.tag,small,button,figcaption{{text-wrap-style:balance;word-break:auto-phrase;line-break:strict;overflow-wrap:anywhere}}
b,.nm{{word-break:auto-phrase;overflow-wrap:break-word;line-break:strict}}
.tag{{white-space:nowrap}}
.fv .kana{{font-size:13px;letter-spacing:.5em;opacity:.75}}
@media(max-width:380px){{.fv .kana{{letter-spacing:.25em}}}}
.fv .catch{{font-family:{head};font-size:19px;margin-top:6px}}
.status{{display:inline-flex;align-items:center;gap:8px;background:rgba(255,255,255,.08);border:1px solid color-mix(in srgb,var(--on) 30%,transparent);padding:6px 14px;border-radius:999px;font-size:14px;width:fit-content;margin-top:8px}}
.status .dot{{width:9px;height:9px;border-radius:50%;background:#999}}
.status.open .dot{{background:#4cc173;animation:blink 1.6s infinite}}
.status.closed .dot{{background:#d9a441}}
@keyframes blink{{50%{{opacity:.3}}}}
.fv .btns{{display:flex;gap:10px;flex-wrap:wrap;margin-top:16px}}
.btn{{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:52px;padding:0 26px;border-radius:999px;font-weight:700;text-decoration:none;font-size:16px}}
.btn.acc{{background:var(--on);color:var(--main)}}
.btn.line{{border:1.5px solid color-mix(in srgb,var(--on) 70%,transparent);color:var(--on)}}
.hero-box{{position:relative;margin-top:18px}}
.hero-ill{{display:block;width:100%;max-width:560px;margin:0 auto}}
.steam path,.anim{{animation:steam 3s ease-in-out infinite}}
@keyframes steam{{0%{{opacity:0;transform:translateY(6px)}}50%{{opacity:1}}100%{{opacity:0;transform:translateY(-10px)}}}}
.fv .cap{{text-align:center;padding-bottom:18px}}
.est{{position:absolute;right:0;top:-6px;z-index:2;writing-mode:vertical-rl;font-family:{head};font-size:13px;letter-spacing:.3em;border:1px solid var(--gold);color:var(--gold);padding:10px 5px;background:color-mix(in srgb,var(--main) 70%,transparent)}}
.pnav{{background:var(--card);border-bottom:1px solid var(--line)}}
.pnav ul{{list-style:none;display:grid;grid-auto-flow:column;grid-auto-columns:1fr}}
.pnav a{{display:flex;flex-direction:column;align-items:center;gap:4px;padding:12px 4px;text-decoration:none;font-size:13px;font-weight:700;text-align:center;line-height:1.3}}
.pnav svg{{width:26px;height:26px;color:var(--acc)}}
.scene{{background:var(--paper)}}
.cards{{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:30px}}
.cards a{{position:relative;display:flex;flex-direction:column;align-items:center;text-decoration:none;transition:transform .2s}}
.cards a:active{{transform:translateY(2px)}}
.fuda a{{padding:30px 6px 18px;background:var(--card);border:1px solid var(--line);border-radius:20px;box-shadow:var(--sh)}}
.fuda a::before{{content:"";position:absolute;top:12px;width:8px;height:8px;border-radius:50%;background:var(--acc)}}
.fuda b{{writing-mode:vertical-rl;font-family:{head};font-size:20px;font-weight:700;letter-spacing:.18em;min-height:8.2em}}
.fuda small{{font-size:12px;line-height:1.5;text-align:center;margin-top:10px;opacity:.8}}
.tile a{{padding:20px 10px 18px;background:var(--card);border:1px solid var(--line);border-radius:var(--r);text-align:center;box-shadow:var(--sh)}}
.tile svg{{width:40px;height:40px;color:var(--acc);margin-bottom:6px}}
.tile b{{font-family:{head};font-size:17px;line-height:1.4}}
.tile small{{font-size:12px;line-height:1.5;margin-top:6px;color:var(--sub)}}
.menu.dark h2,.menu.dark .lead{{color:var(--on)}}
.tiers{{display:grid;grid-template-columns:minmax(0,1fr);gap:18px;margin-top:30px}}
.tier{{background:rgba(255,255,255,.045);border:1px solid color-mix(in srgb,var(--on) 22%,transparent);padding:20px;border-radius:var(--r)}}
.tier .head{{display:flex;gap:14px;align-items:center}}
.tier .rank{{flex:0 0 auto;min-width:56px;height:56px;display:grid;place-items:center;padding:0 8px;font-family:{head};font-size:28px;font-weight:700;background:var(--on);color:var(--main);border-radius:14px}}
.tier.top .rank{{background:var(--acc);color:#fff}}
.row{{flex:1;display:flex;flex-wrap:wrap;justify-content:space-between;column-gap:10px;align-items:baseline;border-bottom:1px dotted color-mix(in srgb,currentColor 40%,transparent);padding-bottom:6px}}
.nm{{font-family:{head};font-size:20px;font-weight:700}}
.pr{{font-size:20px;font-weight:700;white-space:nowrap}}
.pr small{{font-size:12px;font-weight:400}}
.tier p,.mcard p{{font-size:14px;opacity:.85;margin-top:6px}}
.tier svg{{width:100%;max-width:340px;margin-top:6px}}
.badge{{display:inline-block;font-size:11px;font-weight:700;background:var(--acc);color:#fff;padding:1px 9px;border-radius:999px;margin-left:6px;vertical-align:3px;font-family:{body}}}
.mcards{{display:grid;grid-template-columns:minmax(0,1fr);gap:18px;margin-top:30px}}
.mcard{{background:rgba(255,255,255,.05);border:1px solid color-mix(in srgb,currentColor 20%,transparent);padding:16px;border-radius:var(--r)}}
.menu:not(.dark) .mcard{{background:var(--card);border-color:var(--line);box-shadow:var(--sh)}}
.mill svg{{width:100%;display:block}}
.ala{{margin-top:30px;display:grid;gap:4px;max-width:560px}}
.ala li{{list-style:none;display:flex;gap:8px;align-items:baseline}}
.ala li span:nth-child(2){{flex:1;border-bottom:1px dotted color-mix(in srgb,currentColor 45%,transparent)}}
.pgroups{{display:grid;grid-template-columns:minmax(0,1fr);gap:22px;margin-top:26px}}
.pgroup h3{{font-size:19px;border-left:4px solid var(--acc);padding-left:10px;margin-bottom:6px}}
.ptable{{width:100%;border-collapse:collapse}}
.ptable th,.ptable td{{padding:12px 4px;border-bottom:1px solid var(--line);text-align:left;font-weight:500;vertical-align:top}}
.ptable .tm{{font-size:13px;color:var(--sub);white-space:nowrap;text-align:right}}
.ptable .pp{{font-weight:700;white-space:nowrap;text-align:right;width:6.5em}}
.dark .ptable .tm{{color:inherit;opacity:.75}}
@media(max-width:640px){{.ptable,.ptable tbody,.ptable tr,.ptable th,.ptable td{{display:block;width:auto;max-width:100%}}.ptable tr{{padding:10px 0;border-bottom:1px solid var(--line)}}.ptable th,.ptable td{{border-bottom:none;padding:2px 0;text-align:left;overflow-wrap:anywhere}}.ptable .tm,.ptable .pp{{white-space:normal;text-align:left;width:auto}}.ptable .pp{{font-size:1.05em}}}}
.work{{background:var(--wood)}}
.work .grid,.seats .grid,.demae .grid,.news .grid,.access .grid{{display:grid;gap:24px;margin-top:26px}}
.jobs{{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}}
.job{{background:var(--card);border:1px solid var(--line);border-radius:18px;box-shadow:var(--sh);padding:16px 12px;display:grid;grid-template-columns:auto 1fr;gap:10px}}
.job b{{writing-mode:vertical-rl;white-space:nowrap;font-family:{head};font-size:22px;font-weight:700;color:var(--acc);letter-spacing:.15em}}
.job p{{font-size:14px;line-height:1.7}}
.aisatsu{{background:var(--main)!important;color:var(--on)}}
.aisatsu .box{{display:grid;justify-items:end;gap:18px;margin-top:22px}}
.aisatsu .yoko-box{{justify-items:start}}
.aisatsu .tate{{writing-mode:vertical-rl;font-family:{head};font-size:17px;line-height:1.95;letter-spacing:.1em}}
.aisatsu .yoko{{font-family:{head};font-size:17px;line-height:2.1;max-width:30em}}
.aisatsu .sign{{justify-self:start;display:flex;align-items:center;gap:12px;font-family:{head};font-size:15px;letter-spacing:.15em}}
.aisatsu .sign b{{font-size:24px}}
.inkan{{display:inline-block;width:46px;height:46px;border:2px solid var(--acc);color:var(--acc);font-family:{head};font-weight:700;font-size:15px;line-height:19px;text-align:center;padding-top:2px;transform:rotate(-4deg)}}
.kari{{display:inline-block;background:#f1dfa0;color:#3b3220;font-size:12px;padding:3px 10px;border-radius:4px;margin-top:18px;transform:rotate(-1deg)}}
.seats{{background:var(--paper)}}
.plan{{width:100%;background:var(--card);border:1px solid var(--line);border-radius:var(--r)}}
.seatlist li{{list-style:none;display:grid;grid-template-columns:max-content 1fr;column-gap:1.2em;border-bottom:1px solid var(--line);padding:10px 0}}
.seatlist b{{font-family:{head}}}
.rep{{background:var(--main2)!important}}
.score{{display:flex;align-items:center;gap:16px;margin-top:18px}}
.score .n{{font-family:{head};font-size:58px;font-weight:700;line-height:1}}
.stars{{position:relative;font-size:22px;letter-spacing:2px;color:rgba(255,255,255,.25)}}
.stars i{{position:absolute;left:0;top:0;overflow:hidden;white-space:nowrap;color:#e6c06a;font-style:normal}}
.points{{display:grid;grid-template-columns:minmax(0,1fr);gap:12px;margin-top:22px}}
.points div{{border-left:3px solid var(--acc);padding:4px 0 4px 14px}}
.points b{{display:block;font-family:{head};font-size:17px}}
.demae{{background:var(--wood)}}
.flow{{list-style:none;display:grid;gap:12px;counter-reset:f}}
.flow li{{counter-increment:f;display:grid;grid-template-columns:44px 1fr;gap:12px;align-items:start;background:var(--card);border:1px solid var(--line);padding:14px;border-radius:18px;box-shadow:var(--sh)}}
.flow li::before{{content:counter(f);font-family:{head};font-style:italic;font-size:22px;font-weight:700;color:#fff;background:var(--acc);width:40px;height:40px;display:grid;place-items:center;border-radius:50%}}
.sizes{{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:12px;text-align:center}}
.sizes div{{border:1px solid var(--line);background:var(--card);padding:10px 4px;font-size:14px;border-radius:16px}}
.sizes b{{display:block;font-family:{head};font-size:18px}}
.rv{{background:var(--wood)}}
.rv-box{{background:var(--card);border:1px solid var(--line);padding:20px;margin-top:20px;max-width:560px;display:grid;gap:14px;border-radius:var(--r);box-shadow:var(--sh)}}
.rv-box label{{font-weight:700;font-size:14px}}
.chips{{display:flex;gap:8px;overflow-x:auto;padding-bottom:4px}}
.chips button{{flex:0 0 auto;min-width:58px;min-height:48px;padding:0 14px;border:1px solid var(--line);background:var(--paper);border-radius:999px;font:inherit;font-size:14px;line-height:1.2;cursor:pointer;color:var(--ink)}}
.chips button small{{display:block;font-size:11px}}
.chips button[aria-pressed="true"]{{background:var(--main);color:#fff;border-color:var(--main)}}
.chips button:disabled{{opacity:.35;text-decoration:line-through}}
.cnt{{display:flex;align-items:center;gap:12px}}
.cnt button{{width:48px;height:48px;border:1px solid var(--line);background:var(--paper);font-size:20px;border-radius:50%}}
.cnt output{{font-size:18px;font-weight:700;min-width:3em;text-align:center}}
#rv-go{{min-height:54px;background:var(--main);color:#fff;border:none;border-radius:999px;font:inherit;font-weight:700;font-size:16px}}
#rv-msg{{font-size:14px;color:var(--acc)}}
.line-box p,.line-box .tag{{overflow-wrap:anywhere}}.line-box .tag{{white-space:normal!important}}
.line-box{{display:grid;grid-template-columns:110px minmax(0,1fr);gap:16px;align-items:center;background:var(--card);border:1px solid var(--line);padding:18px;margin-top:26px;max-width:560px;border-radius:var(--r);box-shadow:var(--sh)}}
.qr{{width:110px;height:110px;background:repeating-conic-gradient(#1e1c1a 0 25%,#fff 0 50%) 0 0/14px 14px;border:6px solid #fff;outline:1px solid #ccc}}
@media(max-width:380px){{.fv .kana{{letter-spacing:.25em}}.line-box{{grid-template-columns:84px 1fr;gap:12px;padding:14px}}.line-box .qr{{width:84px;height:84px}}.line-box .tag{{white-space:normal}}}}
.lbtn{{display:inline-flex;min-height:48px;align-items:center;padding:0 20px;background:#06C755;color:#fff;border-radius:999px;font-weight:700;margin-top:8px;opacity:.9;cursor:not-allowed}}
.news{{background:var(--paper)}}
.news ul{{list-style:none}}
.news li{{display:grid;grid-template-columns:6.2em 1fr;border-bottom:1px solid var(--line);padding:12px 0}}
.news time{{font-weight:700;color:var(--acc)}}
.cal{{background:var(--card);border:1px solid var(--line);padding:16px;border-radius:var(--r);box-shadow:var(--sh)}}
.cal h3{{font-size:18px;margin-bottom:8px}}
.cal table{{width:100%;border-collapse:collapse;text-align:center;font-size:14px}}
.cal th{{font-weight:500;color:var(--sub);padding:4px 0}}
.cal td{{padding:6px 0;border-top:1px solid #eee}}
.cal td.off{{background:color-mix(in srgb,var(--acc) 15%,#fff);color:var(--acc);font-weight:700}}
.cal td.td{{outline:2px solid var(--main);outline-offset:-2px}}
.legend{{font-size:12px;margin-top:8px}}
.legend span{{display:inline-block;width:12px;height:12px;background:color-mix(in srgb,var(--acc) 15%,#fff);vertical-align:-1px;margin-right:4px}}
.faq{{background:var(--paper)}}
.faq details{{background:var(--card);border:1px solid var(--line);margin-top:10px;border-radius:18px}}
.faq summary{{cursor:pointer;padding:16px 44px 16px 16px;font-weight:700;list-style:none;position:relative}}
.faq summary::-webkit-details-marker{{display:none}}
.faq summary::after{{content:"＋";position:absolute;right:16px;top:14px;color:var(--acc)}}
.faq details[open] summary::after{{content:"－"}}
.faq details p{{padding:0 16px 16px}}
.fusen{{display:inline-block;background:#f6e49a;padding:4px 10px;font-size:14px;transform:rotate(-1deg);box-shadow:2px 2px 0 rgba(0,0,0,.08);color:#3b3220}}
.hours{{width:100%;border-collapse:collapse}}
.hours th,.hours td{{padding:10px 8px;border-bottom:1px solid color-mix(in srgb,var(--on) 20%,transparent);text-align:left;vertical-align:top}}
.hours th{{width:4.5em;font-weight:500}}
.hours tr.today{{background:color-mix(in srgb,var(--gold) 25%,transparent)}}
.hours tr.today th::after{{content:"今日";display:block;font-size:11px;color:var(--gold)}}
.info p{{margin-top:6px}}
.info .tel{{font-family:{head};font-size:28px;font-weight:700;text-decoration:none}}
.map{{width:100%;height:300px;border:0;filter:grayscale(.3);margin-top:10px;border-radius:var(--r)}}
.alinks{{display:flex;flex-wrap:wrap;gap:10px;margin-top:12px}}
.alinks a,.alinks button{{min-height:48px;display:inline-flex;align-items:center;padding:0 18px;border:1px solid color-mix(in srgb,var(--on) 70%,transparent);color:var(--on);background:none;border-radius:999px;font:inherit;font-weight:700;text-decoration:none;cursor:pointer}}
.fixed{{position:fixed;left:0;right:0;bottom:0;z-index:20;display:grid;grid-template-columns:minmax(0,2fr) minmax(0,1fr) minmax(0,1fr);background:var(--main);padding-bottom:env(safe-area-inset-bottom);box-shadow:0 -4px 14px rgba(36,26,16,.25)}}
.fixed a{{min-width:0;min-height:60px;display:flex;align-items:center;justify-content:center;gap:6px;color:#fff;text-decoration:none;font-weight:700;font-size:15px;border-left:1px solid rgba(255,255,255,.12)}}
.fixed a.tel{{background:var(--acc);font-size:17px;border:none}}
.fv-photo{{min-height:min(92vh,760px);display:flex;align-items:flex-end;background:#241A10}}
.fv-photo .fv-bg,.fv-photo .fv-bg img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.fv-photo::after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(36,26,16,.12) 0%,rgba(36,26,16,.22) 40%,rgba(36,26,16,.8) 100%);pointer-events:none}}
.fv-photo .wrap{{position:relative;z-index:1;width:100%;color:#fff;text-shadow:0 2px 14px rgba(36,26,16,.45)}}
.fv-photo .cap{{color:rgba(255,255,255,.8)}}
.fv-photo .est{{position:static;writing-mode:horizontal-tb;display:inline-block;padding:4px 10px;margin-bottom:6px}}
.fv-photo .btn.line{{color:#fff;border-color:rgba(255,255,255,.8)}}
img.ph{{display:block;width:100%;height:auto;aspect-ratio:3/2;object-fit:cover;border-radius:var(--r)}}
.mill img.ph{{aspect-ratio:1/1}}
.sns{{margin:22px 0 18px}}
.sns-t{{font-weight:700;letter-spacing:.12em;font-size:13px}}
.sns-row{{display:flex;justify-content:center;flex-wrap:wrap;gap:8px;margin:10px 0 8px}}
.sns-i{{display:grid;place-items:center;width:40px;height:40px;border-radius:50%;background:#fff;border:1px solid var(--line)}}
.sns-i svg{{width:22px;height:22px}}
.sns-n{{font-size:11px;opacity:.75}}
footer{{background:var(--main);color:color-mix(in srgb,var(--on) 82%,transparent);text-align:center;padding:40px 20px calc(96px + env(safe-area-inset-bottom));font-size:13px}}
footer b{{display:block;font-family:{head};font-size:22px;color:var(--on);margin-bottom:8px}}
@media(max-width:430px){{h2{{font-size:min(30px,6.6vw)!important}}}}
@media(max-width:380px){{h2{{font-size:6.8vw!important}}th{{font-size:13px;padding-left:6px;padding-right:6px}}}}
@media(min-width:600px) and (max-width:1100px) and (orientation:portrait){{section .wrap{{max-width:820px;padding-left:32px;padding-right:32px}}}}
@media(min-width:340px) and (max-width:380px){{button,th,.cap,b,em{{overflow-wrap:normal}}button{{padding-left:.7em;padding-right:.7em}}}}
@media(min-width:760px){{
 h2{{font-size:36px}}
 .fv .wrap{{grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);align-items:end}}
 .hero-box{{grid-row:1/8;grid-column:2}}
 .hero-ill{{max-width:none}}
 .tiers,.mcards.c3{{grid-template-columns:repeat(2,minmax(0,1fr))}}
 .mcards.c2,.pgroups{{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}}
 .work .grid,.seats .grid,.demae .grid,.news .grid,.access .grid{{grid-template-columns:minmax(0,1fr) minmax(0,1fr);align-items:start}}
 .jobs{{grid-template-columns:1fr}}
 .points{{grid-template-columns:repeat(3,minmax(0,1fr))}}
 .fixed{{left:auto;right:20px;bottom:20px;width:440px;border-radius:999px;overflow:hidden}}
 footer{{padding-bottom:40px}}
}}
@media(min-width:900px){{.tiers,.mcards.c3{{grid-template-columns:repeat(3,minmax(0,1fr))}}}}
@media(max-width:600px){{.jobs{{grid-template-columns:1fr}}.cards{{grid-template-columns:repeat(2,minmax(0,1fr))}}.cards>:last-child:nth-child(odd){{grid-column:1/-1}}.fuda b{{min-height:6.4em}}}}
@media(prefers-reduced-motion:reduce){{*{{animation:none!important;transition:none!important;scroll-behavior:auto!important}}}}
"""


# ---- 2026-11-30 共通の後処理（全デモに適用）----
# 1) 「ごあいさつ」セクションは作らない  2) 文節の途中で切れる改行を直す（br→自然な位置で折り返す）
_page_raw = page
_CJK = r"぀-ヿ一-鿿"
_PART = "をにでがはもとへの"


def _jp_text(t):
    t = t.replace("（表示例）", '<span class="nw">（表示例）</span>')
    t = re.sub(r"([、。])(?=[" + _CJK + r"])", r"\1<wbr>", t)
    t = re.sub(r"([" + _PART + r"])(?=[ァ-ヿ一-鿿])", r"\1<wbr>", t)
    return t


def _jp_wrap(html):
    i = html.find("<body")
    head, body = html[:i], html[i:]
    # 流れる文字（ティッカー）は折り返さない（<wbr>で折れてしまうため、そのまま戻す）
    keep = re.findall(r'<div class="ticker".*?</div></div>', body, flags=re.S)
    for n, k in enumerate(keep):
        body = body.replace(k, f"@@TICKER{n}@@", 1)
    toks = re.split(r"(<[^>]+>)", body)
    # <br> を、読点・助詞のあとなら「折り返し候補」(<wbr>) に置き換える（。のあと・（の前は残す）
    for k, t in enumerate(toks):
        if re.fullmatch(r"<br\s*/?>", t) and k > 0 and k + 1 < len(toks):
            prev, nxt = toks[k - 1], toks[k + 1]
            if prev and not prev.startswith("<") and nxt and not nxt.startswith("<"):
                if re.search(r"[、" + _PART + r"]$", prev) and re.match(r"[" + _CJK + r"]", nxt) and not nxt.startswith("（"):
                    toks[k] = "<wbr>"
    out, skip = [], 0
    for t in toks:
        if t.startswith("<"):
            m = re.match(r"<(/?)(script|style|svg|title|textarea)\b", t, re.I)
            if m:
                skip += -1 if m.group(1) else 1
            out.append(t)
        else:
            out.append(t if skip > 0 or not t.strip() else _jp_text(t))
    res = head + "".join(out)
    for n, k in enumerate(keep):
        res = res.replace(f"@@TICKER{n}@@", k, 1)
    return res


def page(G):
    html = _page_raw(G)
    html = re.sub(r'<section class="aisatsu[^"]*" id="aisatsu"[^>]*>.*?</section>\s*', "", html, flags=re.S)
    # 「お知らせ」は作らない（見出し・投稿部分は削除）。ただし店休日カレンダーだけは単独のセクションとして残す。メニュー・導線の#newsリンクも外す
    def _cal_only(m):
        c = re.search(r'<div class="cal">.*?<p class="legend">.*?</p></div>', m.group(0), re.S)
        return ""  # カレンダー形式（今月の店休日・営業日カレンダー等）は月が替わると古くなるので作らない（2026-12-04）。定休日は文章で書く
    html = re.sub(r'<section class="news[^"]*" id="news"[^>]*>.*?</section>\s*', _cal_only, html, flags=re.S)
    html = drop_daily(html)
    html = re.sub(r'<li><a href="#news">.*?</a></li>', "", html, flags=re.S)
    html = re.sub(r'<a href="#news"[^>]*>.*?</a>', "", html, flags=re.S)
    html = html.replace("</style>", ".nw{white-space:nowrap}.tk span,.ticker span{white-space:nowrap}"
                        "@media(max-width:700px){.s-tate,.s-eyebrow{display:none!important}}"
                        ".mcard .badge{white-space:nowrap}.nmt{min-width:0;overflow-wrap:anywhere}</style>", 1)
    html = _jp_wrap(html)
    html = re.sub(r'<span class="nm">((?:(?!</span><span class="pr">).)*?)(<span class=badge>[^<]*</span>)?</span><span class="pr">',
                  r'<span class="nm"><span class="nmt">\1</span>\2</span><span class="pr">', html, flags=re.S)
    return html


# ---- 2026-11-30 共通UI（全デモに適用）----
# 1) 右上のハンバーガー（固定表示）  2) 下部の固定バーは下スクロールで消え、上スクロールで出る
# 3) 横スクロールできるカード列  4) トップ直下に流れ続けるマーキー（店ごとの特徴）
_UX_CSS = """
.s-demo{position:fixed;top:14px;left:14px;z-index:60;background:var(--s-dark,var(--main));color:#F1E3C6;font-size:10px;letter-spacing:.3em;padding:8px 14px;font-weight:700}
.s-burger{position:fixed;top:14px;right:14px;z-index:61;width:48px;height:48px;border:1px solid rgba(235,215,176,.7);background:var(--s-dark,var(--main));color:#F6EAD0;display:grid;place-items:center;cursor:pointer;padding:0}
.s-burger span,.s-burger span::before,.s-burger span::after{display:block;width:22px;height:2px;background:currentColor;content:"";position:relative}
.s-burger span::before{position:absolute;top:-7px}.s-burger span::after{position:absolute;top:7px}
.s-menu{position:fixed;inset:0;z-index:59;background:color-mix(in srgb,var(--s-dark,var(--main)) 96%,#000);display:none;padding:96px 34px 40px;overflow:auto}
.s-menu.on{display:block}
.s-menu ul{list-style:none;display:grid;gap:4px;padding:0;margin:0}
.s-menu a{display:block;color:#F6EAD0;text-decoration:none;font-size:24px;letter-spacing:.14em;padding:16px 0;border-bottom:1px solid rgba(235,215,176,.25)}
"""
_UX_COMMON_CSS = """
/* ---- 中央揃え：要素は基本的に中央に置き、左右に寄せない ---- */
.fv .wrap{grid-template-columns:minmax(0,1fr)!important;text-align:center;justify-items:center}
.fv .hero-box{grid-column:1!important;grid-row:auto!important}
.fv .wrap>h1,.fv .wrap>.area,.fv .wrap>.kana,.fv .wrap>.catch,.fv .wrap>.hero-box{justify-self:stretch;width:100%}
.fv h1,.fv .area,.fv .kana,.fv .catch,.fv .cap,.fv .est{text-align:center}
.fv .status{margin-inline:auto;justify-self:center}
.fv .btns{justify-content:center}
.fv .catch,.fv .lead{margin-inline:auto}
.s-eyebrow{justify-content:center!important;left:24px!important;right:24px!important}
.s-eyebrow i{display:none!important}
section .wrap>h2,section .wrap>.lead,section .wrap>.cap,section .wrap>.tag,section .wrap>.note,section .wrap>.kari,.hs-hint,.hs .wrap>*{text-align:center}
section .wrap>.lead,.lead{margin-inline:auto}
section h2::after{margin-inline:auto!important}
section .wrap>h2+.tag,section .wrap>.tag{display:table;margin-inline:auto}
.s-sc{justify-content:center!important}
.s-sc i{flex:0 1 140px!important}
.s-wm{left:0!important;right:0!important;text-align:center;display:flex;justify-content:center}
.pgroup>h3,.cal h3,.cal .legend{text-align:center}
.pgroup>h3{display:table;margin-inline:auto;border-left:0!important;padding-left:0!important;border-bottom:2px solid var(--acc);padding-bottom:4px}
.cal,.line-box,.rv-box,.sns{margin-inline:auto}
.cal{max-width:560px}
.rv-box .chips,.rv-box label,.rv-box button,.cal .legend,.sns{justify-content:center;text-align:center}
.hs-row{width:fit-content;max-width:100%;margin-inline:auto;justify-content:safe center}
.mcards,.tiers,.pgroups,.cards,.points,.jobs{justify-content:center}
.btns,.fv .btns{justify-content:center}
.wrap>p.cap,.wrap>p.note{margin-inline:auto}
footer .tag{background:rgba(255,255,255,.92)!important;color:#222!important;border-color:transparent!important}
@media(max-width:600px){.job{grid-template-columns:minmax(0,1fr)!important;gap:6px!important;padding:16px 18px!important}.job b{writing-mode:horizontal-tb!important;font-size:19px!important;letter-spacing:.12em!important;display:flex;align-items:center;gap:10px;white-space:nowrap;word-break:keep-all;overflow-wrap:normal}.job b::after{min-width:12px}.job b::after{content:"";flex:1;height:1px;background:color-mix(in srgb,var(--acc) 45%,transparent)}}
@media(max-width:640px){.ptable tr{display:grid!important;grid-template-columns:minmax(0,1fr) auto;column-gap:14px;align-items:baseline}.ptable th{grid-column:1;grid-row:1}.ptable .pp{grid-column:2;grid-row:1;text-align:right!important;white-space:nowrap!important}.ptable .tm{grid-column:1;grid-row:2;font-size:12px}.ptable .tm:empty{display:none}}
.sns-t .tag{display:table;margin:8px auto 0}
.kari{display:table!important;margin-inline:auto!important;max-width:100%}
.fv-photo .area,.fv-photo .kana,.fv-photo h1 small{text-shadow:0 1px 3px rgba(0,0,0,.65),0 2px 16px rgba(0,0,0,.5)!important}
.fv-photo .cap{color:rgba(255,255,255,.88)!important;text-shadow:0 1px 4px rgba(0,0,0,.7)!important}
.rv-box .chips{justify-content:safe center!important}
html{overflow-x:hidden}/* スクロール演出（右からスライド）で、表示前に横にはみ出さないように */
.mq{overflow:hidden;white-space:nowrap;background:var(--acc);color:#fff;padding:13px 0;font-weight:700;letter-spacing:.12em;font-size:14px;position:relative;z-index:2}
.mq-t{display:inline-block;animation:mqscroll 36s linear infinite;will-change:transform}
.mq-t span{display:inline-block;margin-right:2.2em}
@keyframes mqscroll{to{transform:translateX(-25%)}}
.hs{padding:44px 0 36px}
.hs .wrap{min-width:0}
.hs h2{margin-bottom:8px}
.hs-row{display:flex;gap:14px;overflow-x:auto;overflow-y:hidden;scroll-snap-type:x mandatory;-webkit-overflow-scrolling:touch;overscroll-behavior-x:contain;padding:10px 4px 16px;margin-top:14px;cursor:grab;scrollbar-width:thin}
.hs-row.drag{cursor:grabbing;scroll-snap-type:none}
.hs-c{flex:0 0 min(72%,290px);scroll-snap-align:start;background:var(--card,#fff);color:var(--ink,#222);border:1px solid var(--line,#ddd);border-radius:var(--r,16px);padding:18px;text-decoration:none;display:flex;flex-direction:column;gap:6px;min-height:150px;box-shadow:var(--sh,0 6px 18px rgba(0,0,0,.08));overflow:hidden}
.hs-c b{font-size:18px;line-height:1.5}
.hs-c small{font-size:12px;letter-spacing:.2em;color:var(--acc)}
.hs-c p{font-size:14px;line-height:1.8;opacity:.85;overflow-wrap:anywhere}
.hs-c.hs-photo{padding:0;min-height:220px;position:relative;color:#fff}
.hs-c.hs-photo img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.hs-c.hs-photo span{position:absolute;left:0;right:0;bottom:0;padding:26px 14px 12px;background:linear-gradient(transparent,rgba(0,0,0,.7));font-size:12px}
.hs-hint{font-size:12px;opacity:.7;margin-top:2px}
.mq-t{animation:mqscroll 36s linear infinite!important}
.mq{--sep:currentColor}
.mq-t span i{font-style:normal;color:var(--sep);margin-right:.7em}
.mq.mq-serif{font-family:"Shippori Mincho","Noto Serif JP",serif;letter-spacing:.2em}
.mq.mq-bold{font-weight:900;letter-spacing:.18em;font-size:15px}
.mq.mq-check::before,.mq.mq-check::after{content:"";display:block;height:8px;background:repeating-conic-gradient(#111 0 25%,#fff 0 50%) 0 0/16px 16px}
.mq.mq-check{padding:0}.mq.mq-check .mq-t{padding:9px 0}
.hs-fig{flex:0 0 min(78%,320px);margin:0;scroll-snap-align:start;border-radius:var(--r,14px);overflow:hidden;background:#111;position:relative;box-shadow:var(--sh,0 6px 18px rgba(0,0,0,.18))}
.hs-fig img{display:block;width:100%;height:auto;aspect-ratio:4/3;object-fit:cover}
.hs-fig figcaption{position:absolute;left:0;right:0;bottom:0;padding:28px 14px 11px;color:#fff;font-size:13px;line-height:1.5;background:linear-gradient(transparent,rgba(0,0,0,.72))}
nav.fixed{transition:transform .7s cubic-bezier(.22,.7,.2,1),opacity .6s ease}
nav.fixed.is-hidden{transform:translateY(170%);opacity:0;pointer-events:none}
/* ==== 2026-12 polish：余白・角丸・影・写真・ボタン・動き ==== */
:root{--rd:20px;--rs:14px;--sh2:0 1px 2px rgba(30,20,10,.05),0 22px 44px -28px rgba(30,20,10,.38);--ease:cubic-bezier(.22,.7,.2,1)}
body{line-height:1.95;-webkit-font-smoothing:antialiased;text-rendering:optimizeLegibility}
section{padding:clamp(64px,15vw,108px) 0}
.hs{padding:clamp(48px,11vw,80px) 0 clamp(40px,9vw,64px)}
.wrap{max-width:1040px;padding-left:max(20px,env(safe-area-inset-left));padding-right:max(20px,env(safe-area-inset-right))}
section h2{line-height:1.5;letter-spacing:.09em;text-wrap:balance}
section h2::after{width:44px!important;height:2px!important;border-radius:2px;margin-top:20px!important}
.s-sc{margin-bottom:clamp(20px,5vw,32px)}
.s-sc .n{border-radius:999px;padding:7px 14px}
.s-sc em{letter-spacing:.32em;font-size:11px}
section .lead,.lead{line-height:2.1;font-size:15px;max-width:32em;margin-top:16px}
.tag{border-radius:999px}
/* カード系の角丸・影を統一 */
.scene .cards a,.tile a,.fuda a{border-radius:var(--rd)!important;box-shadow:var(--sh2)}
.job,.flow li,.cal,.rv-box,.line-box,.plan,.mcard,.tier,.hs-c,.faq details{border-radius:var(--rd);box-shadow:var(--sh2)}
.faq details{box-shadow:none;border-radius:var(--rs)}
.sizes div,.k-st,.k-origin,.k-aki-w,.k-fee-t{border-radius:var(--rs)}
.menu .mcards,.menu .tiers,.str3,.menu .ala{border-radius:calc(var(--rd) + 4px)}
.str3{padding:10px;gap:12px}
.str-c{border-radius:var(--rd);box-shadow:none}
.str-c::after{background:linear-gradient(180deg,rgba(20,12,6,.05) 0%,rgba(20,12,6,.5) 50%,rgba(20,12,6,.9) 100%)}
.str-c img,.hs-fig img,.k-kb-ph img,.k-sl-f img,.k-ar-ph img{transition:transform 1.1s var(--ease)}
@media(hover:hover){.str-c:hover img,.hs-fig:hover img,.k-kb:hover .k-kb-ph img,.k-sl-f:hover img,.k-ar:hover .k-ar-ph img{transform:scale(1.045)}}
img.ph,.menu .mill img.ph,.menu .mill img,.menu .tier img,.dishes img{border-radius:var(--rs);border:0!important;box-shadow:0 1px 2px rgba(30,20,10,.06)}
img.ph{aspect-ratio:3/2}
.hs-fig,.k-sl-f,.k-ar-ph,.k-kb,.k-pp,.k-cp-box,.k-box,.k-up{border-radius:var(--rd)}
.k-box,.k-pp,.k-kb,.k-cp-box,.k-up,.k-aki-w{box-shadow:var(--sh2)}
.k-st{background:color-mix(in srgb,var(--acc) 8%,var(--paper))}
.k-new{border-radius:999px;padding:3px 10px}
.k-up img.k-up-ph,.k-cp img.k-cp-ph{border-radius:var(--rs)}
.k-tags li{padding:9px 16px 9px 12px;min-height:40px}
.k-btn,.k-nomi{min-height:52px}
.k-onegai{border-radius:4px var(--rs) var(--rs) 4px}
.s-wm{opacity:.05}
/* ヒーロー：店名が読める暗幕＋ボタン */
.fv-photo::after{background:linear-gradient(180deg,rgba(0,0,0,.5) 0%,rgba(0,0,0,.16) 26%,rgba(0,0,0,.34) 52%,rgba(0,0,0,.84) 100%)!important}
.fv-photo .wrap{padding-bottom:max(56px,9vh)}
.fv h1{text-shadow:0 2px 26px rgba(0,0,0,.45)}
.fv .catch{line-height:1.8;letter-spacing:.12em}
.fv .btns{gap:12px;margin-top:22px}
.fv .btn,.btn{min-height:56px;padding:0 30px;letter-spacing:.1em;box-shadow:0 12px 28px -12px rgba(0,0,0,.55);transition:transform .25s var(--ease),box-shadow .25s,filter .25s}
.fv .btn:active,.btn:active{transform:scale(.97)}
@media(hover:hover){.btn:hover,.k-btn:hover{transform:translateY(-2px)}}
.fv .btn.line{background:rgba(255,255,255,.1);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);box-shadow:none}
.fv .status{-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px)}
.s-frame{border-radius:22px}.s-frame::after{border-radius:18px}
.s-demo{border-radius:999px!important;padding:9px 16px!important}
.s-burger{border-radius:50%!important}
.s-menu{-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px)}
.mq{padding:14px 0}
/* 固定バー：電話を主役に */
nav.fixed{-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);grid-template-columns:minmax(0,2.3fr) minmax(0,1fr) minmax(0,1fr)!important;box-shadow:0 18px 40px -14px rgba(0,0,0,.65)}
nav.fixed a{min-height:52px!important;font-size:14px}
nav.fixed a.tel{font-size:17px!important;letter-spacing:.06em;box-shadow:inset 0 1px 0 rgba(255,255,255,.25)}
.alinks a,.alinks button,.chips button{min-height:48px}
.lbtn,.cnt button{min-height:48px}
footer{padding-top:56px}
/* スクロール表示（JSが html に jx-on を付けた時だけ隠す） */
.jx-on .jx{opacity:0;transform:translateY(24px);transition:opacity .8s var(--ease),transform .8s var(--ease)}
.jx-on .jx.in{opacity:1;transform:none}
@media(prefers-reduced-motion:reduce){.jx-on .jx{opacity:1;transform:none}.str-c img,.hs-fig img,.k-kb-ph img,.k-sl-f img,.k-ar-ph img{transition:none}}
"""
_UX_JS = """(function(){
var f=document.querySelector("nav.fixed"),last=window.pageYOffset||0,tk=false;
if(f){window.addEventListener("scroll",function(){if(tk)return;tk=true;requestAnimationFrame(function(){var y=window.pageYOffset||0,d=y-last;
 if(y<80||d<-6)f.classList.remove("is-hidden");else if(d>6)f.classList.add("is-hidden");if(Math.abs(d)>6)last=y;tk=false})},{passive:true})}
var r=document.querySelector(".hs-row");
if(r){var down=false,sx=0,sl=0,moved=false;
 r.addEventListener("pointerdown",function(e){if(e.pointerType!=="mouse")return;down=true;moved=false;sx=e.clientX;sl=r.scrollLeft});
 window.addEventListener("pointermove",function(e){if(!down)return;var dx=e.clientX-sx;if(Math.abs(dx)>4){moved=true;r.classList.add("drag")}r.scrollLeft=sl-dx});
 window.addEventListener("pointerup",function(){down=false;r.classList.remove("drag")});
 r.addEventListener("click",function(e){if(moved){e.preventDefault();moved=false}},true)}
try{if(!(window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches)&&"IntersectionObserver" in window){
 var els=document.querySelectorAll("section .wrap>*:not(.s-sc):not(.s-wm)");
 document.documentElement.classList.add("jx-on");
 var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add("in");io.unobserve(e.target)}})},{rootMargin:"0px 0px -8% 0px",threshold:.06});
 els.forEach(function(e,i){e.classList.add("jx");io.observe(e)});
 setTimeout(function(){document.querySelectorAll(".jx:not(.in)").forEach(function(e){var r=e.getBoundingClientRect();if(r.top<innerHeight)e.classList.add("in")})},1500);
}}catch(x){document.documentElement.classList.remove("jx-on")}
})();"""


def finalize(html, G):
    P = G["place"]
    css = _UX_COMMON_CSS
    ui = ""
    # 自動スクロールはトップ画像下のマーキー1つだけ（上部の流れる帯は作らない）
    html = re.sub(r'<div class="ticker".*?</div></div>\s*', "", html, flags=re.S)
    nav = re.findall(r'<li><a href="(#[^"]+)"><svg[^>]*>.*?</svg>([^<]+)</a></li>', html, flags=re.S)
    if 'class="s-burger"' not in html:
        css += _UX_CSS
        items = "".join(f'<li><a href="{h}">{E(t)}</a></li>' for h, t in nav) + ("" if any(h == "#access" for h, _ in nav) else '<li><a href="#access">アクセス</a></li>')
        ui = ('<div class="s-demo">SAMPLE DEMO</div><button class="s-burger" type="button" aria-label="メニューを開く" aria-expanded="false"><span></span></button>'
              f'<div class="s-menu" role="dialog" aria-label="メニュー"><ul>{items}</ul></div>')
        js_burger = ('(function(){var b=document.querySelector(".s-burger"),m=document.querySelector(".s-menu");if(!b)return;'
                     'function t(o){m.classList.toggle("on",o);b.setAttribute("aria-expanded",o?"true":"false");b.setAttribute("aria-label",o?"メニューを閉じる":"メニューを開く")}'
                     'b.onclick=function(){t(!m.classList.contains("on"))};m.addEventListener("click",function(e){if(e.target.closest("a"))t(false)});'
                     'document.addEventListener("keydown",function(e){if(e.key==="Escape")t(false)})})();')
    else:
        js_burger = ""
    # マーキー：店ごとの特徴（G["mq"]）と見た目（G["mq_style"]：色・区切り記号・書体・模様）
    cd = P.get("closed_days") or ""
    cd_txt = ("定休日なし" + cd[2:]) if cd.startswith("なし") else (cd if "不定休" in cd else (cd and f'{cd}は定休日'))
    mq = G.get("mq") or [f'{P.get("area", "")}の{P.get("category", "お店")}', cd_txt]
    mq = [x for x in mq if x]
    st = G.get("mq_style") or {}
    sep = E(st.get("sep", "◆"))
    one = "".join(f'<span><i>{sep}</i>{E(x)}</span>' for x in mq)
    cls = "mq" + (f' mq-{st["font"]}' if st.get("font") else "") + (" mq-check" if st.get("check") else "")
    sty = ";".join(x for x in (st.get("bg") and f'background:{st["bg"]}', st.get("fg") and f'color:{st["fg"]}', st.get("sepc") and f'--sep:{st["sepc"]}', st.get("border")) if x)
    html = html.replace("</header>", "</header>" + f'<div class="{cls}" aria-label="お店の特徴" style="{sty}"><div class="mq-t">{one * 4}</div></div>', 1)
    # 横スワイプ：業態に合った画像（G["gallery"]＝{"title":…, "items":[{"src","cap","w","h"}]}）。画像はフリー素材で、出典は place.json
    gal = G.get("gallery")
    if gal:
        figs = "".join(f'<figure class="hs-fig"><img src="{E(g["src"])}" alt="{E(g["cap"])}" width="{g.get("w", 800)}" height="{g.get("h", 600)}" loading="lazy"><figcaption>{E(g["cap"])}</figcaption></figure>' for g in gal["items"])
        hs = (f'<section class="hs" id="hs"><div class="wrap"><h2>{E(gal["title"])}</h2><p class="lead">横にスワイプして見られます。<br>※写真はイメージです。ご契約後、お店の写真に差し替えます。</p>'
              f'<div class="hs-row" tabindex="0" aria-label="{E(gal["title"])}（横にスクロール）">{figs}</div><p class="hs-hint">← 左右にスクロール →</p></div></section>')
        html = re.sub(r'(<nav class="pnav".*?</nav>)', lambda m: m.group(1) + hs, html, count=1, flags=re.S)  # いったんタブの直後に置く（下でタブを消す）
    # マーキーの下にタブ（ページ内ナビ）は置かない：要素ごと削除する。ナビの項目はハンバーガーメニューに入っている
    html = re.sub(r'<nav class="pnav"[^>]*>.*?</nav>\s*', "", html, flags=re.S)
    html = html.replace("</head>", f"<style id=\"ux\">{css}</style></head>", 1)
    html = html.replace("</footer>", "</footer>" + ui, 1)
    html = html.replace("</body>", f"<script>{js_burger}{_UX_JS}</script></body>", 1)
    return html
