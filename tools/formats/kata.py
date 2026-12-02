"""人気店サイトから学んだ「型」の部品（2026-12-02、提案ドキュメント「人気店サイトから学ぶ デモの型 提案」より）。

ジャンル（またはお店）の設定 G に  G["kata"] = dict(...)  を書くと、build 時にページの決まった位置へ差し込む。
書いた型だけが出る（何も書かなければ何も足さない＝既存の実店舗デモは変わらない）。

共通の型（全ジャンル）
  anshin   来店前の安心タグ        {"title","lead","tags":[…],"rows":[(項目,内容)],"notes":[お願い文…]}
  updates  更新している感の3枚     {"title","lead","items":[(日付,種類,見出し,写真URL,alt)×3],"more":"Instagramで続きを見る"}
  people   人の実績を数字で        {"title","lead","items":[{"ini","role","name","stats":[(数字,単位,説明)],"quals":[…],"msg"}]}
ジャンル別の型
  kanban   名物3品の看板／得意施術の看板  {"title","lead","items":[(名前,価格 or "",説明,写真URL,alt)×3],"more":("#menu","メニューをすべて見る")}
  story    看板の一皿ストーリー      {"title","lead","src","alt","steps":[(ラベル,本文)]}
  campaign 期間限定の定額・キャンペーン枠 {"title","period","lead","items":[(名前,価格,説明,写真URL,alt)],"btn":("#reserve","このメニューで予約")}
  slider   仕上がりスライダー        {"title","lead","items":[(写真URL,alt,キャプション)]}
  staff_btn True  スタッフ紹介（.stf）の各カードに「この人で予約」ボタン
  fee      追加料金表と予約のお願い文 {"title","lead","rows":[(項目,価格)],"notes":[…]}
  arrivals 新着入荷カード          {"title","lead","items":[(ブランド,商品名,価格,写真URL,alt)],"btn":"取り置きを相談する"}
  brands   取扱ブランド早見＋コンセプト {"title","lead","brands":[…],"concept":[段落…],"origin":"店名の由来"}
  aki      直近の空き状況ミニ表      {"title","lead","times":["10:00",…]}
  first    初回価格と安心バッジ      {"title","lead","rows":[(メニュー,通常価格,初回価格)],"badges":[…]}

写真は商用利用OKの配布元（Pexels/Unsplash）のURLだけ。出典は place.json の images に入るもの（同じジャンルの写真）を使う。
人物の顔写真は使わない（people はイニシャルの丸で見せる）。
"""
import re
from html import escape as E
from engine import sec, h2, photo, PCAP, _jp_wrap

NOTE_SAMPLE = '<p class="cap">表示例です。内容はご契約時にお店に確認して書き換えます。</p>'
KARI = '<p class="kari">名前・数字・資格は仮です。ご契約時に、ご本人の写真と経歴に差し替えます。</p>'

CHECK = '<svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="9" fill="currentColor" opacity=".14"/><path d="M5.6 10.4l2.9 2.8 5.9-6.2" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def _items(v):
    return v or []


# ---------------------------------------------------------------- 共通の型
def anshin(d):
    tags = "".join(f'<li>{CHECK}<span>{t}</span></li>' for t in _items(d.get("tags")))
    rows = "".join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in _items(d.get("rows")))
    notes = "".join(f"<li>{n}</li>" for n in _items(d.get("notes")))
    body = (f'<ul class="k-tags">{tags}</ul>' if tags else "") + \
           (f'<dl class="k-data">{rows}</dl>' if rows else "") + \
           (f'<div class="k-onegai"><b>ご予約の前に、お願い</b><ul>{notes}</ul></div>' if notes else "")
    return sec("k-sec k-anshin", "k-anshin", h2(d.get("title", "ご来店の前に"), d.get("lead")) + f'<div class="k-box">{body}</div>' + NOTE_SAMPLE)


def updates(d):
    cards = ""
    for dt, cat, ttl, src, alt in _items(d.get("items"))[:3]:
        cards += (f'<article class="k-up">{photo(src, alt, 600, 600, "ph k-up-ph")}<div class="k-up-t"><p class="k-up-m"><time>{dt}</time><span>{cat}</span></p>'
                  f'<h3>{ttl}</h3></div></article>')
    more = d.get("more", "Instagramで続きを見る")
    return sec("k-sec k-updates", "k-updates", h2(d.get("title", "最近のこと"), d.get("lead")) +
               f'<div class="k-ups">{cards}</div>{PCAP}'
               f'<p class="k-more"><span class="k-btn k-insta" aria-disabled="true">{more}<small>（連携イメージ）</small></span></p>'
               '<p class="cap">表示例です。ご契約後はお店のInstagramの新しい投稿が、ここに自動で並びます。</p>')


def people(d):
    cards = ""
    for p in _items(d.get("items")):
        st = "".join(f'<div class="k-st"><b>{n}<small>{u}</small></b><span>{l}</span></div>' for n, u, l in _items(p.get("stats")))
        q = "".join(f"<li>{x}</li>" for x in _items(p.get("quals")))
        msg = f'<p class="k-msg">{p["msg"]}</p>' if p.get("msg") else ""
        cards += (f'<article class="k-pp"><div class="k-pp-h"><span class="k-ini" aria-hidden="true">{p.get("ini", "")}</span><div><small>{p.get("role", "")}</small><b>{p.get("name", "")}</b></div></div>'
                  f'<div class="k-sts">{st}</div>{f"<ul class=k-quals>{q}</ul>" if q else ""}{msg}</article>')
    return sec("k-sec k-people", "k-people", h2(d.get("title", "担当するのは、この人です"), d.get("lead")) + f'<div class="k-pps">{cards}</div>' + KARI)


# ---------------------------------------------------------------- ジャンル別の型
def kanban(d):
    cards = ""
    for i, (nm, pr, desc, src, alt) in enumerate(_items(d.get("items"))[:3], 1):
        p = f'<span class="k-kb-pr">{pr}</span>' if pr else ""
        cards += (f'<article class="k-kb{" k-kb-1" if i == 1 else ""}"><div class="k-kb-ph">{photo(src, alt, 900, 900)}<span class="k-kb-no">0{i}</span></div>'
                  f'<div class="k-kb-t"><h3>{nm}</h3>{p}<p>{desc}</p></div></article>')
    mh, ml = d.get("more", ("#menu", "メニューをすべて見る"))
    return sec("k-sec k-kanban", "k-kanban", h2(d.get("title", "まずは、この3つ。"), d.get("lead"), d.get("tag")) +
               f'<div class="k-kbs">{cards}</div>{PCAP}<p class="k-more"><a class="k-btn" href="{mh}">{ml}</a></p>')


def story(d):
    st = "".join(f'<li><b>{a}</b><p>{b}</p></li>' for a, b in _items(d.get("steps")))
    ph = photo(d["src"], d.get("alt", "イメージ写真"), 900, 1100, "ph k-story-ph") if d.get("src") else ""
    return sec("k-sec k-story", "k-story", h2(d.get("title", "看板の一皿の話"), d.get("lead")) +
               f'<div class="k-story-g"><div>{ph}{PCAP if ph else ""}</div><ol class="k-steps">{st}</ol></div>')


def campaign(d):
    cards = ""
    for nm, pr, note, src, alt in _items(d.get("items")):
        cards += (f'<article class="k-cp">{photo(src, alt, 600, 600, "ph k-cp-ph")}<div><h3>{nm}</h3><p class="k-cp-pr">{pr}</p><p>{note}</p></div></article>')
    bh, bl = d.get("btn", ("#reserve", "このメニューで予約する"))
    return sec("k-sec k-campaign", "k-campaign", h2(d.get("title", "今月の定額メニュー"), d.get("lead"), "期間限定") +
               f'<div class="k-cp-box"><p class="k-period">{d.get("period", "")}</p><div class="k-cps">{cards}</div>'
               f'<p class="k-more"><a class="k-btn k-btn-acc" href="{bh}">{bl}</a></p></div>{PCAP}'
               '<p class="cap">表示例です。期間・内容・価格はお店が決めます。</p>')


def slider(d):
    figs = "".join(f'<figure class="k-sl-f">{photo(src, alt, 800, 1000, "ph")}<figcaption>{cap}</figcaption></figure>' for src, alt, cap in _items(d.get("items")))
    n = len(_items(d.get("items")))
    dots = "".join(f'<i{" class=on" if i == 0 else ""}></i>' for i in range(n))
    return sec("k-sec k-slider", "k-slider", h2(d.get("title", "仕上がり"), d.get("lead"), d.get("tag")) +
               f'<div class="k-sl"><div class="k-sl-row" tabindex="0" aria-label="仕上がりの写真（横にスクロール）">{figs}</div>'
               f'<div class="k-sl-nav"><button type="button" class="k-sl-b" data-d="-1" aria-label="前の写真">‹</button><span class="k-sl-dots" aria-hidden="true">{dots}</span>'
               f'<button type="button" class="k-sl-b" data-d="1" aria-label="次の写真">›</button></div></div>{PCAP}')


def fee(d):
    rows = "".join(f"<tr><th>{a}</th><td>{b}</td></tr>" for a, b in _items(d.get("rows")))
    notes = "".join(f"<li>{n}</li>" for n in _items(d.get("notes")))
    return sec("k-sec k-fee", "k-fee", h2(d.get("title", "追加料金とお願い"), d.get("lead")) +
               (f'<table class="k-fee-t">{rows}</table>' if rows else "") +
               (f'<div class="k-onegai"><b>ご予約の前に、お願い</b><ul>{notes}</ul></div>' if notes else "") +
               '<p class="cap">価格はすべて税込の表示例です。実際の金額はお店が決めます。</p>')


def arrivals(d):
    cards = ""
    for br, nm, pr, src, alt in _items(d.get("items")):
        cards += (f'<article class="k-ar"><div class="k-ar-ph">{photo(src, alt, 600, 750)}<span class="k-new">NEW</span></div>'
                  f'<p class="k-ar-br">{br}</p><h3>{nm}</h3><p class="k-ar-pr">{pr}</p></article>')
    btn = d.get("btn", "取り置きを相談する")
    return sec("k-sec k-arrivals", "k-arrivals", h2(d.get("title", "今週の入荷"), d.get("lead")) +
               f'<div class="k-ars">{cards}</div>{PCAP}<p class="k-more"><a class="k-btn k-btn-acc" href="#reserve">{btn}</a></p>'
               '<p class="cap">表示例です。ブランド名・商品・価格（税込）はお店の入荷に合わせて書き換えます。</p>')


def brands(d):
    bl = "".join(f"<li>{b}</li>" for b in _items(d.get("brands")))
    cc = "".join(f"<p>{x}</p>" for x in _items(d.get("concept")))
    org = f'<div class="k-origin"><b>店名の由来</b><p>{d["origin"]}</p></div>' if d.get("origin") else ""
    return sec("k-sec k-brands", "k-brands", h2(d.get("title", "取り扱いブランド"), d.get("lead")) +
               f'<div class="k-br-g"><ul class="k-brl">{bl}</ul><div class="k-concept">{cc}{org}</div></div>'
               '<p class="cap">ブランド名は表示例です。ご契約時にお店の取り扱いに書き換えます。</p>')


def aki(d):
    times = _items(d.get("times")) or ["10:00", "13:00", "16:00", "19:00"]
    th = "".join(f"<th>{t}</th>" for t in times)
    return sec("k-sec k-aki", "k-aki", h2(d.get("title", "直近の空き状況"), d.get("lead", "○ 空きあり　△ 残りわずか　× 満席")) +
               f'<div class="k-aki-w"><table class="k-aki-t" data-times="{E(",".join(times))}"><thead><tr><th></th>{th}</tr></thead><tbody></tbody></table></div>'
               '<p class="k-more"><a class="k-btn k-btn-acc" href="#reserve">空いている時間で予約する</a></p>'
               '<p class="cap">表示例です（実際の空きではありません）。予約システムとつなぐと、本当の空き状況を自動で表示できます。</p>')


def first(d):
    rows = ""
    for m, normal, fst in _items(d.get("rows")):
        rows += f'<div class="k-fp"><b>{m}</b><p><s>通常 {normal}</s><span class="k-fp-arrow" aria-hidden="true">→</span><strong>初回 {fst}</strong></p></div>'
    bd = "".join(f"<li>{CHECK}<span>{b}</span></li>" for b in _items(d.get("badges")))
    return sec("k-sec k-firstp", "k-firstp", h2(d.get("title", "はじめての方の料金"), d.get("lead"), "初回限定") +
               f'<div class="k-box"><div class="k-fps">{rows}</div>{f"<ul class=k-tags>{bd}</ul>" if bd else ""}</div>'
               '<p class="cap">価格はすべて税込の表示例です。実際の金額・条件はお店が決めます。</p>')


# ---------------------------------------------------------------- 差し込み
def _span(html, id_):
    m = re.search(r'<section class="[^"]*" id="' + re.escape(id_) + r'"', html)
    if not m: return None
    e = html.find("</section>", m.start())
    return (m.start(), e + len("</section>"))


def _put(html, block, rules):
    """rules: [("after"|"before", id), …] 最初に見つかった場所へ。どこも無ければフッターの前"""
    for how, id_ in rules:
        sp = _span(html, id_)
        if sp:
            at = sp[1] if how == "after" else sp[0]
            return html[:at] + block + html[at:]
    i = html.find("<footer")
    return html[:i] + block + html[i:]


def _wrap(s):
    return _jp_wrap("<body>" + s)[len("<body>"):]


TOP = [("after", "scene"), ("before", "menu"), ("before", "work")]
# (キー, 部品, 置き場所)  同じ場所に置くものは、この順に並ぶ
PLAN = [
    ("campaign", campaign, TOP),
    ("kanban", kanban, TOP),
    ("slider", slider, TOP),
    ("arrivals", arrivals, TOP),
    ("aki", aki, TOP),
    ("fee", fee, [("after", "menu"), ("before", "work")]),
    ("story", story, [("before", "work"), ("after", "menu")]),
    ("brands", brands, [("after", "work"), ("before", "seats")]),
    ("people", people, [("after", "strengths"), ("before", "seats"), ("before", "reserve")]),
    ("updates", updates, [("after", "strengths"), ("before", "seats"), ("before", "reserve")]),
    ("first", first, [("before", "reserve"), ("before", "faq")]),
    ("anshin", anshin, [("before", "reserve"), ("before", "faq")]),
]


def inject(html, G):
    K = G.get("kata")
    if not K: return html
    # 同じ置き場所のものは書いた順に並べたいので、後ろに積む（直前に置いた型の後ろへ）
    last = {}
    for key, fn, rules in PLAN:
        if not K.get(key): continue
        block = _wrap(fn(K[key]))
        r = tuple(rules)
        if r in last and _span(html, last[r]):
            html = _put(html, block, [("after", last[r])])
        else:
            html = _put(html, block, rules)
        last[r] = "k-" + {"first": "firstp"}.get(key, key)
    if K.get("staff_btn"):
        html = re.sub(r'(<div class="stf">.*?</p>)(</div></div>)', r'\1<a class="k-nomi" href="#reserve">この人で予約</a>\2', html, flags=re.S)
    html = html.replace("</head>", f'<style id="kata">{CSS}</style></head>', 1)
    html = html.replace("<footer", f"<script>{JS}</script><footer", 1)
    return html


CSS = """
.k-sec{background:var(--paper)}
.k-updates,.k-aki,.k-arrivals,.k-fee{background:color-mix(in srgb,var(--wood) 70%,var(--paper))}
.k-box{margin:28px auto 0;max-width:720px;background:var(--s-card,var(--card,#fff));border:1px solid var(--line);border-radius:18px;padding:22px 20px;box-shadow:0 18px 40px -30px rgba(30,20,10,.45)}
.k-tags{list-style:none;display:flex;flex-wrap:wrap;gap:8px;justify-content:center}
.k-tags li{display:inline-flex;align-items:center;gap:6px;padding:7px 14px 7px 10px;border-radius:999px;background:color-mix(in srgb,var(--acc) 9%,#fff);color:var(--ink);font-size:14px;font-weight:700;line-height:1.3;border:1px solid color-mix(in srgb,var(--acc) 22%,transparent)}
.k-tags svg{width:18px;height:18px;flex:none;color:var(--acc)}
.k-data{display:grid;margin-top:18px;border-top:1px solid var(--line)}
.k-data div{display:grid;grid-template-columns:7.5em minmax(0,1fr);gap:12px;padding:12px 2px;border-bottom:1px solid var(--line);text-align:left}
.k-data dt{font-weight:700;color:var(--sub);font-size:14px}
.k-data dd{font-size:15px}
.k-onegai{margin:20px auto 0;max-width:720px;text-align:left;background:color-mix(in srgb,var(--acc) 6%,var(--paper));border-left:3px solid var(--acc);padding:14px 16px;border-radius:4px 12px 12px 4px}
.k-onegai b{display:block;font-size:14px;letter-spacing:.1em;color:var(--acc);margin-bottom:4px}
.k-onegai ul{padding-left:1.2em;font-size:14px;line-height:1.9}
.k-more{text-align:center;margin-top:22px}
.k-btn{display:inline-flex;align-items:center;justify-content:center;gap:6px;min-height:52px;padding:0 28px;border-radius:999px;border:1.5px solid var(--ink);color:var(--ink);font-weight:700;text-decoration:none;letter-spacing:.06em;transition:transform .2s,background .2s,color .2s}
.k-btn:hover{background:var(--ink);color:var(--paper)}
.k-btn-acc{background:var(--acc);border-color:var(--acc);color:#fff}
.k-btn-acc:hover{background:color-mix(in srgb,var(--acc) 85%,#000);color:#fff}
.k-btn small{font-size:11px;font-weight:500;opacity:.8}
.k-insta{cursor:not-allowed;opacity:.85}
.dark .k-btn{border-color:var(--on);color:var(--on)}
/* 3枚 */
.k-ups{display:grid;gap:14px;margin-top:28px}
.k-up{display:grid;grid-template-columns:112px minmax(0,1fr);gap:14px;align-items:center;background:var(--s-card,var(--card,#fff));border:1px solid var(--line);border-radius:16px;padding:10px;text-align:left}
.k-up img.k-up-ph{aspect-ratio:1/1;border-radius:10px}
.k-up-m{display:flex;gap:10px;align-items:center;font-size:12px;letter-spacing:.08em}
.k-up-m time{font-weight:700;color:var(--acc);font-family:"Playfair Display",serif;font-style:italic;font-size:15px}
.k-up-m span{border:1px solid var(--line);padding:1px 8px;border-radius:999px;color:var(--sub)}
.k-up h3{font-size:16px;line-height:1.6;margin-top:4px}
@media(min-width:760px){.k-ups{grid-template-columns:repeat(3,minmax(0,1fr))}.k-up{grid-template-columns:1fr;padding:0;overflow:hidden}.k-up img.k-up-ph{border-radius:0;aspect-ratio:4/3}.k-up-t{padding:4px 16px 18px}}
/* 人 */
.k-pps{display:grid;gap:16px;margin-top:28px}
.k-pp{background:var(--s-card,var(--card,#fff));border:1px solid var(--line);border-radius:20px;padding:22px 20px;text-align:left;box-shadow:0 18px 40px -32px rgba(30,20,10,.5)}
.k-pp-h{display:flex;gap:14px;align-items:center}
.k-ini{flex:none;width:68px;height:68px;border-radius:50%;display:grid;place-items:center;background:var(--main);color:var(--paper);font-family:"Playfair Display","Shippori Mincho",serif;font-style:italic;font-size:30px;box-shadow:0 0 0 4px var(--paper),0 0 0 5px var(--line)}
.k-pp-h small{display:block;font-size:12px;letter-spacing:.14em;color:var(--acc);font-weight:700}
.k-pp-h b{font-family:"Shippori Mincho",serif;font-size:22px;letter-spacing:.08em}
.k-sts{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin-top:18px}
.k-st{text-align:center;padding:12px 4px;border-radius:12px;background:color-mix(in srgb,var(--acc) 7%,var(--paper))}
.k-st b{display:block;font-family:"Shippori Mincho",serif;font-size:30px;line-height:1.1;color:var(--ink)}
.k-st b small{font-size:13px;margin-left:2px}
.k-st span{display:block;font-size:12px;color:var(--sub);margin-top:4px;line-height:1.4}
.k-quals{list-style:none;display:flex;flex-wrap:wrap;gap:6px;margin-top:14px}
.k-quals li{font-size:12px;border:1px solid var(--line);padding:3px 10px;border-radius:999px}
.k-msg{margin-top:14px;font-size:15px;line-height:2;color:var(--sub)}
@media(min-width:760px){.k-pps{grid-template-columns:repeat(auto-fit,minmax(300px,1fr))}}
/* 看板 */
.k-kbs{display:grid;gap:16px;margin-top:28px}
.k-kb{position:relative;background:var(--s-card,var(--card,#fff));border:1px solid var(--line);border-radius:20px;overflow:hidden;text-align:left;box-shadow:0 20px 44px -32px rgba(30,20,10,.55)}
.k-kb-ph{position:relative}
.k-kb-ph img{display:block;width:100%;height:auto;aspect-ratio:4/3;object-fit:cover;border-radius:0}
.k-kb-1 .k-kb-ph img{aspect-ratio:5/4}
.k-kb-no{position:absolute;left:14px;top:12px;font-family:"Playfair Display",serif;font-style:italic;font-size:34px;line-height:1;color:#fff;text-shadow:0 2px 12px rgba(0,0,0,.5)}
.k-kb-t{padding:16px 18px 20px}
.k-kb-t h3{font-family:"Shippori Mincho",serif;font-size:22px;line-height:1.5}
.k-kb-pr{display:inline-block;margin-top:4px;font-weight:700;color:var(--acc);font-size:17px}
.k-kb-t p{font-size:14px;line-height:1.9;color:var(--sub);margin-top:6px}
@media(min-width:760px){.k-kbs{grid-template-columns:1.25fr 1fr 1fr;align-items:start}}
/* ストーリー */
.k-story-g{display:grid;gap:22px;margin-top:28px;text-align:left}
.k-story-ph{aspect-ratio:4/5!important}
.k-steps{list-style:none;display:grid;gap:0;counter-reset:k}
.k-steps li{counter-increment:k;position:relative;padding:4px 0 22px 54px;border-left:1px solid var(--line);margin-left:18px}
.k-steps li:last-child{border-left-color:transparent;padding-bottom:0}
.k-steps li::before{content:counter(k);position:absolute;left:-18px;top:0;width:36px;height:36px;border-radius:50%;background:var(--acc);color:#fff;display:grid;place-items:center;font-family:"Playfair Display",serif;font-style:italic;font-size:18px}
.k-steps b{display:block;font-family:"Shippori Mincho",serif;font-size:19px;letter-spacing:.08em}
.k-steps p{font-size:15px;line-height:2;color:var(--sub);margin-top:4px}
@media(min-width:760px){.k-story-g{grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);align-items:center}}
/* キャンペーン */
.k-cp-box{margin:28px auto 0;max-width:760px;background:var(--s-card,var(--card,#fff));border:1px solid var(--line);border-radius:22px;padding:22px 18px;position:relative;box-shadow:0 22px 46px -32px rgba(30,20,10,.5)}
.k-period{display:table;margin:0 auto 14px;font-weight:700;font-size:14px;letter-spacing:.1em;color:#fff;background:var(--acc);padding:4px 16px;border-radius:999px}
.k-cps{display:grid;gap:12px}
.k-cp{display:grid;grid-template-columns:96px minmax(0,1fr);gap:14px;align-items:center;text-align:left;padding-bottom:12px;border-bottom:1px dashed var(--line)}
.k-cp:last-child{border-bottom:0;padding-bottom:0}
.k-cp img.k-cp-ph{aspect-ratio:1/1;border-radius:14px}
.k-cp h3{font-size:17px;line-height:1.5}
.k-cp-pr{font-family:"Shippori Mincho",serif;font-weight:700;font-size:22px;color:var(--acc);line-height:1.3}
.k-cp p:last-child{font-size:13px;color:var(--sub);line-height:1.7}
@media(min-width:760px){.k-cps{grid-template-columns:repeat(3,minmax(0,1fr))}.k-cp{grid-template-columns:1fr;border-bottom:0}.k-cp img.k-cp-ph{aspect-ratio:4/3}}
/* スライダー */
.k-sl{margin-top:26px}
.k-sl-row{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;-webkit-overflow-scrolling:touch;scrollbar-width:none;padding:4px 2px 8px}
.k-sl-row::-webkit-scrollbar{display:none}
.k-sl-f{flex:0 0 min(74%,300px);scroll-snap-align:center;margin:0;position:relative;border-radius:18px;overflow:hidden;background:#111}
.k-sl-f img{display:block;width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;border-radius:0}
.k-sl-f figcaption{position:absolute;left:0;right:0;bottom:0;padding:30px 14px 12px;color:#fff;font-size:13px;line-height:1.5;text-align:left;background:linear-gradient(transparent,rgba(0,0,0,.72))}
.k-sl-nav{display:flex;align-items:center;justify-content:center;gap:16px;margin-top:10px}
.k-sl-b{width:44px;height:44px;border-radius:50%;border:1px solid var(--line);background:var(--s-card,#fff);color:var(--ink);font-size:24px;line-height:1;cursor:pointer}
.k-sl-dots{display:flex;gap:6px}
.k-sl-dots i{width:7px;height:7px;border-radius:50%;background:var(--line);transition:width .3s,background .3s}
.k-sl-dots i.on{width:22px;border-radius:4px;background:var(--acc)}
/* 追加料金 */
.k-fee-t{width:100%;max-width:640px;margin:26px auto 0;border-collapse:collapse;background:var(--s-card,#fff);border-radius:14px;overflow:hidden;box-shadow:0 0 0 1px var(--line)}
.k-fee-t th,.k-fee-t td{padding:13px 16px;border-bottom:1px solid var(--line);text-align:left;font-weight:500}
.k-fee-t td{text-align:right;font-weight:700;white-space:nowrap}
.k-fee-t tr:last-child th,.k-fee-t tr:last-child td{border-bottom:0}
.k-nomi{display:inline-flex;align-items:center;min-height:40px;margin-top:8px;padding:0 16px;border-radius:999px;background:var(--acc);color:#fff;font-size:13px;font-weight:700;text-decoration:none;letter-spacing:.06em}
/* 入荷 */
.k-ars{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin-top:28px;text-align:left}
.k-ar-ph{position:relative;border-radius:14px;overflow:hidden}
.k-ar-ph img{display:block;width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;border-radius:0}
.k-new{position:absolute;left:8px;top:8px;background:var(--ink);color:var(--paper);font-size:10px;font-weight:700;letter-spacing:.2em;padding:3px 8px;border-radius:2px}
.k-ar-br{font-size:11px;letter-spacing:.18em;color:var(--sub);margin-top:8px;font-family:"Playfair Display",serif}
.k-ar h3{font-size:15px;line-height:1.5}
.k-ar-pr{font-weight:700;font-size:15px}
@media(min-width:760px){.k-ars{grid-template-columns:repeat(4,minmax(0,1fr))}}
/* ブランド */
.k-br-g{display:grid;gap:22px;margin-top:28px}
.k-brl{list-style:none;display:flex;flex-wrap:wrap;justify-content:center;gap:4px 18px;font-family:"Playfair Display","Shippori Mincho",serif;font-style:italic;font-size:22px;letter-spacing:.04em}
.k-brl li{position:relative}
.k-brl li:not(:last-child)::after{content:"/";margin-left:18px;color:var(--line);font-style:normal}
.k-concept{max-width:640px;margin:0 auto;text-align:left;font-size:15px;line-height:2.1}
.k-concept p+p{margin-top:10px}
.k-origin{margin-top:18px;padding:14px 16px;border:1px solid var(--line);border-radius:14px;background:var(--s-card,#fff)}
.k-origin b{font-size:13px;letter-spacing:.14em;color:var(--acc)}
/* 空き状況 */
.k-aki-w{margin:26px auto 0;max-width:640px;overflow-x:auto;background:var(--s-card,#fff);border-radius:16px;box-shadow:0 0 0 1px var(--line),0 18px 40px -30px rgba(30,20,10,.45)}
.k-aki-t{width:100%;border-collapse:collapse;text-align:center;font-size:15px}
.k-aki-t th{font-size:13px;font-weight:700;padding:10px 4px;color:var(--sub);border-bottom:1px solid var(--line)}
.k-aki-t tbody th{text-align:left;padding-left:14px;color:var(--ink);white-space:nowrap}
.k-aki-t tbody th small{display:block;font-size:11px;font-weight:500;color:var(--sub)}
.k-aki-t td{padding:10px 4px;border-bottom:1px solid var(--line);font-size:18px;font-weight:700}
.k-aki-t tr:last-child td,.k-aki-t tr:last-child th{border-bottom:0}
.k-aki-t td.o{color:var(--acc)}.k-aki-t td.s{color:#c08a1e}.k-aki-t td.x,.k-aki-t td.n{color:#b7b0a6;font-weight:500}
.k-aki-t td a{color:inherit;text-decoration:none;display:block}
/* 初回 */
.k-fps{display:grid;gap:12px;margin-bottom:16px}
.k-fp{display:grid;gap:4px;text-align:left;padding-bottom:12px;border-bottom:1px dashed var(--line)}
.k-fp b{font-size:16px}
.k-fp p{display:flex;align-items:baseline;flex-wrap:wrap;gap:8px}
.k-fp s{color:var(--sub);font-size:14px}
.k-fp-arrow{color:var(--acc)}
.k-fp strong{font-family:"Shippori Mincho",serif;font-size:26px;color:var(--acc);line-height:1.2}
"""

JS = r"""(function(){function go(){
var H;try{H=HOURS}catch(e){}
var t=document.querySelector(".k-aki-t");if(t&&H){var tm=t.dataset.times.split(","),b=t.querySelector("tbody"),W=["日","月","火","水","木","金","土"],h="",n=0,
 now=new Date(new Date().toLocaleString("en-US",{timeZone:"Asia/Tokyo"})),cur=now.getHours()*60+now.getMinutes(),toM=function(s){var a=s.split(":");return +a[0]*60+ +a[1]};
 for(var i=0;i<10&&n<5;i++){var d=new Date(now.getTime()+i*864e5),w=d.getDay(),sl=H[w];if(!sl||!sl.length)continue;n++;
  h+="<tr><th>"+(i===0?"今日":i===1?"明日":(d.getMonth()+1)+"/"+d.getDate())+"<small>"+W[w]+"曜</small></th>";
  tm.forEach(function(x,j){var m=toM(x),ok=sl.some(function(s){return m>=toM(s[0])&&m<=toM(s[1])-30});
   if(!ok||(i===0&&m<=cur)){h+='<td class="n">−</td>';return}
   var r=(d.getDate()*7+j*5+w*3)%6,c=r<3?"o":r<5?"s":"x",l=c==="o"?"○":c==="s"?"△":"×";
   h+='<td class="'+c+'">'+(c==="x"?l:'<a href="#reserve" aria-label="'+x+'に予約">'+l+"</a>")+"</td>"});h+="</tr>"}
 b.innerHTML=h}
document.querySelectorAll(".k-sl").forEach(function(s){var r=s.querySelector(".k-sl-row"),f=r.querySelectorAll(".k-sl-f"),d=s.querySelectorAll(".k-sl-dots i");
 function idx(){var c=r.scrollLeft+r.clientWidth/2,k=0;f.forEach(function(e,i){if(e.offsetLeft<=c)k=i});return k}
 r.addEventListener("scroll",function(){var k=idx();d.forEach(function(e,i){e.classList.toggle("on",i===k)})},{passive:true});
 s.querySelectorAll(".k-sl-b").forEach(function(b){b.onclick=function(){var k=Math.max(0,Math.min(f.length-1,idx()+ +b.dataset.d));r.scrollTo({left:f[k].offsetLeft-(r.clientWidth-f[k].clientWidth)/2,behavior:"smooth"})}})});
}if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",go);else go();
})();"""


def credits(G, have=()):
    """G["kata"] で使った写真の出典（place.json の images に足す分）。Pexels と Unsplash だけ"""
    out, seen = [], {(x.get("url") or "").split("?")[0] for x in have}
    for u in re.findall(r"https://images\.(?:pexels|unsplash)\.com/[^'\"\s)]+", repr(G.get("kata") or {})):
        base = u.split("?")[0]
        if base in seen: continue
        seen.add(base)
        m = re.search(r"/photos/(\d+)/", u)
        if m:
            out.append({"use": "型の写真", "url": u, "source": "Pexels", "page": f"https://www.pexels.com/photo/{m.group(1)}/", "license": "Pexels License（商用利用可・クレジット不要）"})
        else:
            out.append({"use": "型の写真", "url": u, "source": "Unsplash", "page": base.replace("images.unsplash.com", "unsplash.com/photos/").replace("photos//photo-", "photos/"), "license": "Unsplash License（商用利用可・クレジット不要）"})
    return out
