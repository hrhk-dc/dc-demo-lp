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
    return sec("menu", "menu", h2(title, lead) + f'<div class="tiers">{t}</div>{CAP}{ex}<p class="cap">{note}</p>', dark=dark)

def menu_cards(title, lead, items, extra_list=None, note="価格はすべて税込です。", dark=True, cols=3):
    """items: [(品名, 価格, バッジ, 説明, svg)]  看板メニューを皿・器のイラストつきで並べる"""
    t = "".join(f'<div class="mcard"><div class="mill">{svg}</div><div class="row"><span class="nm">{nm}{f"<span class=badge>{bd}</span>" if bd else ""}</span><span class="pr">{pr}</span></div><p>{d}</p></div>'
                for nm, pr, bd, d, svg in items)
    ex = ""
    if extra_list:
        ex = '<ul class="ala">' + "".join(f"<li><span>{n}</span><span></span><span>{p}</span></li>" for n, p in extra_list) + "</ul>"
    return sec("menu", "menu", h2(title, lead) + f'<div class="mcards c{cols}">{t}</div>{CAP}{ex}<p class="cap">{note}</p>', dark=dark)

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
    return sec("work", id_, h2(title) + f'<div class="grid"><div>{svg}{CAP}</div><div class="jobs">{j}</div></div>{n}')

def greeting(title, lines, role, name, inkan=None, vertical=True, kari="仮の文章です。ご契約時に、オーナー様のお言葉で書き直します。"):
    body = "<br>".join(lines)
    ink = f'<span class="inkan">{inkan}</span>' if inkan else ""
    cls = "tate" if vertical else "yoko"
    return sec("aisatsu", "aisatsu", f'<h2>{title}</h2><div class="box {cls}-box"><p class="{cls}">{body}</p><p class="sign"><span>{role}　<b>{name}</b></span>{ink}</p></div><p class="kari">{kari}</p>', dark=True)

def space(title, svg, items, id_="seats", lead=None):
    li = "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in items)
    return sec("seats", id_, h2(title, lead) + f'<div class="grid"><div>{svg}{CAP}</div><ul class="seatlist">{li}</ul></div>')

def review(place, heads):
    if not place.get("rating") or (place.get("review_count") or 0) < 10: return ""
    r = place["rating"]
    pts = "".join(f"<div><b>{h}</b>{p}。</div>" for h, p in zip(heads, place.get("review_points", [])))
    return sec("rep", "review", h2("評判のポイント") +
               f'<div class="score"><span class="n">{r}</span><div><div class="stars" aria-label="5点中{r}点">★★★★★<i style="width:{r/5*100:.0f}%">★★★★★</i></div><small>Googleの口コミ {place["review_count"]}件</small></div></div>'
               f'<div class="points">{pts}</div><p class="cap">口コミの傾向を要約したものです。</p>', dark=True)

def flow(id_, title, lead, svg, extra, steps):
    st = "".join(f"<li><div><b>{a}</b><br>{b}</div></li>" for a, b in steps)
    left = f"<div>{svg or ''}{CAP if svg else ''}{extra}</div>" if (svg or extra) else ""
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
               f'<div class="grid"><div><table class="hours">{rows}</table></div><div class="info"><p>{place["address"]}</p><p>{station}</p>'
               f'<p><a class="tel" href="tel:{place["phone_digits"]}">{place["phone"]}</a></p>'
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
  if(!(HOURS[dd]||[]).length){b.disabled=true;b.title="定休日"}
  b.onclick=()=>{selDay=dd;days.querySelectorAll("button").forEach(x=>x.setAttribute("aria-pressed","false"));b.setAttribute("aria-pressed","true");build()};
  b.setAttribute("aria-pressed","false");days.appendChild(b)}
 function build(){times.innerHTML="";selTime=null;for(const[s,e]of HOURS[selDay]||[]){for(let t=toMin(s);t<=toMin(e)-60;t+=30){const b=document.createElement("button");b.type="button";const l=`${Math.floor(t/60)}:${String(t%60).padStart(2,"0")}`;b.textContent=l;b.setAttribute("aria-pressed","false");b.onclick=()=>{selTime=l;times.querySelectorAll("button").forEach(x=>x.setAttribute("aria-pressed","false"));b.setAttribute("aria-pressed","true")};times.appendChild(b)}}}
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

def page(G):
    P = G["place"]; C = G["colors"]; X = G["tex"]
    ticker = ""
    if G.get("ticker"):
        t = "".join(f"<span>{x}</span>" for x in G["ticker"]) * 2
        ticker = f'<div class="ticker" aria-label="お知らせ"><div class="tk">{t}</div></div>'
    nav = "".join(f'<li><a href="{h}"><svg viewBox="0 0 26 26" aria-hidden="true">{ICONS[i]}</svg>{l}</a></li>' for h, l, i in G["nav"])
    est = f'<span class="est">{G["est"]}</span>' if G.get("est") else ""
    ld = {"@context": "https://schema.org", "@type": G.get("schema", "LocalBusiness"), "name": P["name"], "telephone": P["phone"], "address": P["address"]}
    if P.get("price_level"): ld["priceRange"] = P["price_level"]
    btn2 = G.get("btn2", ("#reserve", "予約する"))
    fixed2 = G.get("fixed2", ("#reserve", "予約"))
    name_html = G.get("name_html") or f'<small>{G.get("name_small","")}</small><span class="nm">{G["name_big"]}</span>'
    kana = f'<p class="kana">{P.get("name_kana","")}</p>' if P.get("name_kana") else ""
    css = BASE_CSS.format(**C, paper_bg=X["paper"], wood_bg=X["wood"], main_bg=X["main"], alt_bg=X.get("alt", X["paper"]),
                          head=G["font_head"], body=G["font_body"], namefont=G.get("font_name", G["font_head"]),
                          nameweight=G.get("name_weight", 800), radius=G.get("radius", "4px"))
    return f'''<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>{P["name"]}｜{G["title_genre"]}｜{P["area"]}</title>
<meta name="description" content="{E(G["description"])}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{G["fonts_href"]}" rel="stylesheet">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{css}{G.get("css","")}</style>
</head>
<body class="{G.get("body_class","")}">
<svg class="defs" aria-hidden="true" focusable="false"><defs>{G["defs"]}</defs></svg>
{ticker}
<header class="fv" id="top">
 {G.get("topper","")}
 <div class="wrap">
  <p class="area">{G["area_line"]}</p>
  <h1>{name_html}</h1>
  {kana}
  <p class="catch">{G["catch"]}</p>
  <p class="status" id="status" role="status"><span class="dot"></span><span id="status-text">営業時間を確認しています</span></p>
  <div class="btns"><a class="btn acc" href="tel:{P["phone_digits"]}">電話する　{P["phone"]}</a><a class="btn line" href="{btn2[0]}">{btn2[1]}</a></div>
  <div class="hero-box">{est}{G["hero"]}{CAP}</div>
 </div>
</header>
<nav class="pnav" aria-label="ページ内リンク"><ul>{nav}</ul></nav>
{"".join(G["sections"])}
<footer><b>{P["name"]}</b>{P["address"]}<br><br>このページはMISERU+（株式会社DC）が制作したサンプルです。</footer>
<nav class="fixed" aria-label="すぐに連絡"><a class="tel" href="tel:{P["phone_digits"]}">電話する</a><a href="{fixed2[0]}">{fixed2[1]}</a><a href="{P["google_maps_url"]}" target="_blank" rel="noopener">ルート</a></nav>
<script>
const HOURS={hours_js(P)};
{"window.RV_UNIT='menu';" if G.get("rv_menu") else ""}
{STATUS_JS}
document.getElementById("share").onclick=()=>{{const u=location.href,t={json.dumps(G["share_title"], ensure_ascii=False)};if(navigator.share){{navigator.share({{title:t,url:u}}).catch(()=>{{}})}}else{{window.open("https://social-plugins.line.me/lineit/share?url="+encodeURIComponent(u),"_blank","noopener")}}}};
{G.get("js","")}
</script>
</body>
</html>'''

BASE_CSS = """
:root{{--main:{main};--main2:{main2};--paper:{paper};--wood:{wood};--acc:{acc};--ink:{ink};--gold:{gold};--line:{line};--on:{on};--sub:{sub};--r:{radius}}}
*{{box-sizing:border-box;margin:0;padding:0}}
html{{scroll-behavior:smooth}}
body{{font-family:{body};font-size:16px;line-height:1.85;letter-spacing:.04em;color:var(--ink);background:var(--paper) {paper_bg}}}
a{{color:inherit}}
.defs{{position:absolute;width:0;height:0;overflow:hidden}}
.wrap{{max-width:1040px;margin:0 auto;padding:0 20px}}
.cap{{font-size:12px;color:var(--sub);margin-top:6px;letter-spacing:.02em}}
.dark .cap,.fv .cap{{color:color-mix(in srgb,var(--on) 70%,transparent)}}
.tag{{display:inline-block;font-size:12px;font-weight:700;border:1px solid currentColor;padding:2px 10px;border-radius:2px;margin-bottom:10px}}
h2{{font-family:{head};font-weight:800;font-size:28px;line-height:1.4;letter-spacing:.08em}}
h3{{font-family:{head}}}
.lead{{margin-top:10px;max-width:34em}}
section{{padding:64px 0;position:relative}}
.dark{{background:var(--main) {main_bg};color:var(--on)}}
.ticker{{background:var(--paper);color:var(--main);border-bottom:2px solid var(--main);overflow:hidden;white-space:nowrap;font-size:13px;font-weight:700}}
.ticker .tk{{display:inline-block;padding:6px 0;animation:tick 40s linear infinite}}
.ticker span{{margin-right:3em}}
@keyframes tick{{to{{transform:translateX(-50%)}}}}
.fv{{background:var(--main) {main_bg};color:var(--on);overflow:hidden;position:relative}}
.fv .wrap{{display:grid;gap:8px;padding-top:26px}}
.fv .area{{font-size:14px;letter-spacing:.18em;opacity:.85}}
.fv h1{{font-family:{namefont};font-weight:{nameweight};line-height:1.05;letter-spacing:.06em}}
.fv h1 small{{display:block;font-size:20px;letter-spacing:.3em;font-weight:700;margin-bottom:6px}}
.fv h1 .nm{{font-size:clamp(64px,19vw,140px);display:block}}
.fv .kana{{font-size:13px;letter-spacing:.5em;opacity:.75}}
.fv .catch{{font-family:{head};font-size:19px;margin-top:6px}}
.status{{display:inline-flex;align-items:center;gap:8px;background:rgba(255,255,255,.08);border:1px solid color-mix(in srgb,var(--on) 30%,transparent);padding:6px 14px;border-radius:30px;font-size:14px;width:fit-content;margin-top:8px}}
.status .dot{{width:9px;height:9px;border-radius:50%;background:#999}}
.status.open .dot{{background:#4cc173;animation:blink 1.6s infinite}}
.status.closed .dot{{background:#d9a441}}
@keyframes blink{{50%{{opacity:.3}}}}
.fv .btns{{display:flex;gap:10px;flex-wrap:wrap;margin-top:14px}}
.btn{{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:52px;padding:0 22px;border-radius:var(--r);font-weight:700;text-decoration:none;font-size:16px}}
.btn.acc{{background:var(--acc);color:#fff}}
.btn.line{{border:1.5px solid color-mix(in srgb,var(--on) 70%,transparent);color:var(--on)}}
.hero-box{{position:relative;margin-top:18px}}
.hero-ill{{display:block;width:100%;max-width:560px;margin:0 auto}}
.steam path,.anim{{animation:steam 3s ease-in-out infinite}}
@keyframes steam{{0%{{opacity:0;transform:translateY(6px)}}50%{{opacity:1}}100%{{opacity:0;transform:translateY(-10px)}}}}
.fv .cap{{text-align:center;padding-bottom:18px}}
.est{{position:absolute;right:0;top:-6px;z-index:2;writing-mode:vertical-rl;font-family:{head};font-size:13px;letter-spacing:.3em;border:1px solid var(--gold);color:var(--gold);padding:10px 5px;background:color-mix(in srgb,var(--main) 70%,transparent)}}
.pnav{{background:var(--wood) {wood_bg};border-bottom:1px solid var(--line)}}
.pnav ul{{list-style:none;display:grid;grid-template-columns:repeat(4,1fr)}}
.pnav a{{display:flex;flex-direction:column;align-items:center;gap:4px;padding:12px 4px;text-decoration:none;font-size:13px;font-weight:700;text-align:center;line-height:1.3}}
.pnav svg{{width:26px;height:26px}}
.scene{{background:var(--paper) {paper_bg}}}
.cards{{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:28px}}
.cards a{{position:relative;display:flex;flex-direction:column;align-items:center;text-decoration:none;transition:transform .2s}}
.cards a:active{{transform:translateY(2px)}}
.fuda a{{padding:30px 6px 16px;background:var(--wood) {wood_bg};border:1px solid color-mix(in srgb,var(--wood) 60%,#000);border-radius:2px 2px 30px 30px / 2px 2px 14px 14px;box-shadow:0 6px 10px -6px rgba(60,40,10,.4)}}
.fuda a::before{{content:"";position:absolute;top:10px;width:9px;height:9px;border-radius:50%;background:var(--ink);box-shadow:0 0 0 2px color-mix(in srgb,var(--wood) 70%,#fff)}}
.fuda b{{writing-mode:vertical-rl;font-family:{head};font-size:20px;font-weight:800;letter-spacing:.18em;min-height:8.2em}}
.fuda small{{font-size:12px;line-height:1.5;text-align:center;margin-top:10px;opacity:.8}}
.tile a{{padding:18px 10px 16px;background:#fff;border:1px solid var(--line);border-radius:var(--r);text-align:center}}
.tile svg{{width:40px;height:40px;color:var(--acc);margin-bottom:6px}}
.tile b{{font-family:{head};font-size:17px;line-height:1.4}}
.tile small{{font-size:12px;line-height:1.5;margin-top:6px;color:var(--sub)}}
.menu.dark h2,.menu.dark .lead{{color:var(--on)}}
.tiers{{display:grid;gap:18px;margin-top:28px}}
.tier{{background:rgba(255,255,255,.04);border:1px solid color-mix(in srgb,var(--on) 25%,transparent);padding:16px}}
.tier .head{{display:flex;gap:14px;align-items:center}}
.tier .rank{{flex:0 0 auto;min-width:56px;height:56px;display:grid;place-items:center;padding:0 8px;font-family:{head};font-size:28px;font-weight:800;background:var(--paper);color:var(--main);border-radius:2px}}
.tier.top .rank{{background:var(--acc);color:#fff}}
.row{{flex:1;display:flex;flex-wrap:wrap;justify-content:space-between;column-gap:10px;align-items:baseline;border-bottom:1px dotted color-mix(in srgb,currentColor 40%,transparent);padding-bottom:6px}}
.nm{{font-family:{head};font-size:20px;font-weight:700}}
.pr{{font-size:20px;font-weight:700;white-space:nowrap}}
.pr small{{font-size:12px;font-weight:400}}
.tier p,.mcard p{{font-size:14px;opacity:.85;margin-top:6px}}
.tier svg{{width:100%;max-width:340px;margin-top:6px}}
.badge{{display:inline-block;font-size:11px;font-weight:700;background:var(--acc);color:#fff;padding:1px 8px;border-radius:2px;margin-left:6px;vertical-align:3px;font-family:{body}}}
.mcards{{display:grid;gap:18px;margin-top:28px}}
.mcard{{background:rgba(255,255,255,.05);border:1px solid color-mix(in srgb,currentColor 22%,transparent);padding:14px;border-radius:var(--r)}}
.menu:not(.dark) .mcard{{background:#fff}}
.mill svg{{width:100%;display:block}}
.ala{{margin-top:30px;display:grid;gap:4px;max-width:560px}}
.ala li{{list-style:none;display:flex;gap:8px;align-items:baseline}}
.ala li span:nth-child(2){{flex:1;border-bottom:1px dotted color-mix(in srgb,currentColor 45%,transparent)}}
.pgroups{{display:grid;gap:22px;margin-top:24px}}
.pgroup h3{{font-size:19px;border-left:4px solid var(--acc);padding-left:10px;margin-bottom:6px}}
.ptable{{width:100%;border-collapse:collapse}}
.ptable th,.ptable td{{padding:12px 4px;border-bottom:1px solid var(--line);text-align:left;font-weight:500;vertical-align:top}}
.ptable .tm{{font-size:13px;color:var(--sub);white-space:nowrap;text-align:right}}
.ptable .pp{{font-weight:700;white-space:nowrap;text-align:right;width:6.5em}}
.dark .ptable .tm{{color:inherit;opacity:.75}}
.work{{background:var(--wood) {wood_bg}}}
.work .grid,.seats .grid,.demae .grid,.news .grid,.access .grid{{display:grid;gap:24px;margin-top:24px}}
.jobs{{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}}
.job{{background:var(--paper);border-top:4px solid var(--main);padding:14px 10px;display:grid;grid-template-columns:auto 1fr;gap:10px}}
.job b{{writing-mode:vertical-rl;font-family:{head};font-size:22px;font-weight:800;color:var(--acc);letter-spacing:.15em}}
.job p{{font-size:14px;line-height:1.7}}
.aisatsu{{background:var(--ink)!important;color:var(--paper)}}
.aisatsu .box{{display:grid;justify-items:end;gap:18px;margin-top:22px}}
.aisatsu .yoko-box{{justify-items:start}}
.aisatsu .tate{{writing-mode:vertical-rl;font-family:{head};font-size:17px;line-height:1.95;letter-spacing:.1em}}
.aisatsu .yoko{{font-family:{head};font-size:17px;line-height:2.1;max-width:30em}}
.aisatsu .sign{{justify-self:start;display:flex;align-items:center;gap:12px;font-family:{head};font-size:15px;letter-spacing:.15em}}
.aisatsu .sign b{{font-size:24px}}
.inkan{{display:inline-block;width:46px;height:46px;border:2px solid var(--acc);color:var(--acc);font-family:{head};font-weight:800;font-size:15px;line-height:19px;text-align:center;padding-top:2px;transform:rotate(-4deg)}}
.kari{{display:inline-block;background:#f1dfa0;color:#3b3220;font-size:12px;padding:3px 10px;margin-top:18px;transform:rotate(-1deg)}}
.seats{{background:var(--paper) {paper_bg}}}
.plan{{width:100%;background:#fff;border:1px solid var(--line)}}
.seatlist li{{list-style:none;display:grid;grid-template-columns:7em 1fr;border-bottom:1px solid var(--line);padding:10px 0}}
.seatlist b{{font-family:{head}}}
.rep{{background:var(--main2) {main_bg}!important}}
.score{{display:flex;align-items:center;gap:16px;margin-top:18px}}
.score .n{{font-family:{head};font-size:58px;font-weight:800;line-height:1}}
.stars{{position:relative;font-size:22px;letter-spacing:2px;color:rgba(255,255,255,.25)}}
.stars i{{position:absolute;left:0;top:0;overflow:hidden;white-space:nowrap;color:#e6c06a;font-style:normal}}
.points{{display:grid;gap:12px;margin-top:22px}}
.points div{{border-left:3px solid var(--gold);padding:4px 0 4px 14px}}
.points b{{display:block;font-family:{head};font-size:17px}}
.demae{{background:var(--paper) {alt_bg}}}
.flow{{list-style:none;display:grid;gap:10px;counter-reset:f}}
.flow li{{counter-increment:f;display:grid;grid-template-columns:44px 1fr;gap:12px;align-items:start;background:#fff;border:1px solid var(--line);padding:12px;border-radius:var(--r)}}
.flow li::before{{content:counter(f);font-family:{head};font-size:22px;font-weight:800;color:#fff;background:var(--acc);width:40px;height:40px;display:grid;place-items:center;border-radius:50%}}
.sizes{{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:12px;text-align:center}}
.sizes div{{border:1px solid var(--line);background:#fff;padding:10px 4px;font-size:14px;border-radius:var(--r)}}
.sizes b{{display:block;font-family:{head};font-size:18px}}
.rv{{background:var(--wood) {wood_bg}}}
.rv-box{{background:#fff;border:1px solid var(--line);padding:18px;margin-top:18px;max-width:560px;display:grid;gap:14px;border-radius:var(--r)}}
.rv-box label{{font-weight:700;font-size:14px}}
.chips{{display:flex;gap:8px;overflow-x:auto;padding-bottom:4px}}
.chips button{{flex:0 0 auto;min-width:58px;min-height:48px;padding:0 10px;border:1px solid var(--line);background:var(--paper);border-radius:var(--r);font:inherit;font-size:14px;line-height:1.2;cursor:pointer;color:var(--ink)}}
.chips button small{{display:block;font-size:11px}}
.chips button[aria-pressed="true"]{{background:var(--main);color:#fff;border-color:var(--main)}}
.chips button:disabled{{opacity:.35;text-decoration:line-through}}
.cnt{{display:flex;align-items:center;gap:12px}}
.cnt button{{width:48px;height:48px;border:1px solid var(--line);background:var(--paper);font-size:20px;border-radius:var(--r)}}
.cnt output{{font-size:18px;font-weight:700;min-width:3em;text-align:center}}
#rv-go{{min-height:54px;background:var(--acc);color:#fff;border:none;border-radius:var(--r);font:inherit;font-weight:700;font-size:16px}}
#rv-msg{{font-size:14px;color:var(--acc)}}
.line-box{{display:grid;grid-template-columns:110px 1fr;gap:16px;align-items:center;background:#fff;border:1px solid var(--line);padding:16px;margin-top:26px;max-width:560px;border-radius:var(--r)}}
.qr{{width:110px;height:110px;background:repeating-conic-gradient(#1e1c1a 0 25%,#fff 0 50%) 0 0/14px 14px;border:6px solid #fff;outline:1px solid #ccc}}
.lbtn{{display:inline-flex;min-height:48px;align-items:center;padding:0 18px;background:#06C755;color:#fff;border-radius:4px;font-weight:700;margin-top:8px;opacity:.9;cursor:not-allowed}}
.news{{background:var(--paper) {paper_bg}}}
.news ul{{list-style:none}}
.news li{{display:grid;grid-template-columns:6.2em 1fr;border-bottom:1px solid var(--line);padding:12px 0}}
.news time{{font-weight:700;color:var(--main)}}
.cal{{background:#fff;border:1px solid var(--line);padding:14px;border-radius:var(--r)}}
.cal h3{{font-size:18px;margin-bottom:8px}}
.cal table{{width:100%;border-collapse:collapse;text-align:center;font-size:14px}}
.cal th{{font-weight:500;color:var(--sub);padding:4px 0}}
.cal td{{padding:6px 0;border-top:1px solid #eee}}
.cal td.off{{background:color-mix(in srgb,var(--acc) 18%,#fff);color:var(--acc);font-weight:700}}
.cal td.td{{outline:2px solid var(--main);outline-offset:-2px}}
.legend{{font-size:12px;margin-top:8px}}
.legend span{{display:inline-block;width:12px;height:12px;background:color-mix(in srgb,var(--acc) 18%,#fff);vertical-align:-1px;margin-right:4px}}
.faq{{background:var(--paper) {paper_bg}}}
.faq details{{background:#fff;border:1px solid var(--line);margin-top:10px;border-radius:var(--r)}}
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
.info .tel{{font-family:{head};font-size:28px;font-weight:800;text-decoration:none}}
.map{{width:100%;height:300px;border:0;filter:grayscale(.3);margin-top:10px}}
.alinks{{display:flex;flex-wrap:wrap;gap:10px;margin-top:12px}}
.alinks a,.alinks button{{min-height:48px;display:inline-flex;align-items:center;padding:0 16px;border:1px solid color-mix(in srgb,var(--on) 70%,transparent);color:var(--on);background:none;border-radius:var(--r);font:inherit;font-weight:700;text-decoration:none;cursor:pointer}}
.fixed{{position:fixed;left:0;right:0;bottom:0;z-index:20;display:grid;grid-template-columns:2fr 1fr 1fr;background:var(--ink);padding-bottom:env(safe-area-inset-bottom);box-shadow:0 -4px 14px rgba(0,0,0,.2)}}
.fixed a{{min-height:60px;display:flex;align-items:center;justify-content:center;gap:6px;color:#fff;text-decoration:none;font-weight:700;font-size:15px;border-left:1px solid rgba(255,255,255,.12)}}
.fixed a.tel{{background:var(--acc);font-size:17px;border:none}}
footer{{background:var(--ink);color:color-mix(in srgb,var(--paper) 80%,transparent);text-align:center;padding:36px 20px calc(96px + env(safe-area-inset-bottom));font-size:13px}}
footer b{{display:block;font-family:{head};font-size:22px;color:var(--paper);margin-bottom:8px}}
@media(min-width:760px){{
 h2{{font-size:34px}}
 .fv .wrap{{grid-template-columns:1fr 1.1fr;align-items:end}}
 .hero-box{{grid-row:1/8;grid-column:2}}
 .hero-ill{{max-width:none}}
 .tiers,.mcards.c3{{grid-template-columns:repeat(3,1fr)}}
 .mcards.c2,.pgroups{{grid-template-columns:1fr 1fr}}
 .work .grid,.seats .grid,.demae .grid,.news .grid,.access .grid{{grid-template-columns:1fr 1fr;align-items:start}}
 .jobs{{grid-template-columns:1fr}}
 .points{{grid-template-columns:repeat(3,1fr)}}
 .fixed{{left:auto;right:20px;bottom:20px;width:440px;border-radius:8px;overflow:hidden}}
 footer{{padding-bottom:36px}}
}}
@media(max-width:600px){{.jobs{{grid-template-columns:1fr}}.cards{{grid-template-columns:repeat(2,1fr)}}.fuda b{{min-height:6.4em}}}}
@media(prefers-reduced-motion:reduce){{*{{animation:none!important;transition:none!important;scroll-behavior:auto!important}}}}
"""
