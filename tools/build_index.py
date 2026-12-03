#!/usr/bin/env python3
# demo-lp/<日付>/<slug>/index.html を走査して、トップと日付ごとの一覧ページを作る
import json, io, zipfile, hashlib, base64, html, shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

CSS = """<style>
:root{--ink:#2B211A;--paper:#F7F2E8;--red:#B85A1E;--line:#E3D9C6}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:16px/1.9 "Noto Serif JP",serif;letter-spacing:.03em}
header{background:#2A1D12;color:#F7F2E8;padding:28px 20px 24px}header h1{margin:0;font-size:26px;letter-spacing:.06em}header p{margin:.3em 0 0;font-size:14px;opacity:.85}
main{max-width:760px;margin:0 auto;padding:24px 20px 60px}
h2{font-size:20px;border-left:6px solid var(--red);padding-left:.6em;margin:1.6em 0 .6em}
ul{list-style:none;margin:0;padding:0;border-top:2px solid var(--ink)}
li{border-bottom:1px solid var(--line)}
li a{display:block;padding:14px 4px;text-decoration:none;min-height:56px}
li a b{display:block;font-size:18px}li a span{font-size:14px;color:#6E5F4E}
a:focus-visible{outline:3px solid var(--red)}
.note{font-size:14px;color:#6E5F4E}
.back{display:inline-block;margin:0 0 12px;font-size:14px}
</style>"""

def page(title, sub, body):
    return f"""<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>{html.escape(title)}</title>{CSS}</head><body><header><h1>{html.escape(title)}</h1><p>{html.escape(sub)}</p></header><main>{body}</main></body></html>"""

MANIFEST = []
dates = sorted([d.name for d in (ROOT / "demo-lp").iterdir() if d.is_dir()], reverse=True)
files = {}
top = ""
for d in dates:
    shops = []
    for s in sorted((ROOT / "demo-lp" / d).iterdir()):
        if not (s / "index.html").exists():
            continue
        pj = s / "place.json"
        info = json.loads(pj.read_text(encoding="utf-8")) if pj.exists() else {}
        shops.append((s.name, info.get("name", s.name), info.get("area") or info.get("address") or ""))
        MANIFEST.append({"date": d, "slug": s.name, "name": info.get("name", s.name), "category": info.get("category", ""),
                         "area": info.get("area") or info.get("address") or "", "url": f"https://dc-demo-sites.pages.dev/demo-lp/{d}/{s.name}/",
                         "google_maps_url": info.get("google_maps_url")})
    items = "".join(f'<li><a href="{html.escape(slug)}/"><b>{html.escape(n)}</b><span>{html.escape(a)}</span></a></li>' for slug, n, a in shops)
    files[f"demo-lp/{d}/index.html"] = page(f"デモLP {d}", f"{len(shops)}件", f'<a class="back" href="../../">すべての日付に戻る</a><ul>{items}</ul><p class="note">このページはMISERU+（株式会社DC）の営業用サンプル一覧です。</p>')
    top += f'<h2><a href="demo-lp/{d}/" style="text-decoration:none;color:inherit">{d}</a></h2><ul>' + "".join(
        f'<li><a href="demo-lp/{d}/{slug}/"><b>{html.escape(n)}</b><span>{html.escape(a)}</span></a></li>' for slug, n, a in shops) + "</ul>"
# ジャンル別お手本（templates/）
tp = ROOT / "templates"; groups = {}
if tp.exists():
    for s in sorted(tp.iterdir()):
        pj = s / "place.json"
        if not pj.exists(): continue
        info = json.loads(pj.read_text(encoding="utf-8")); t = info.get("template", {})
        groups.setdefault(t.get("group", "その他"), []).append((t.get("order", 99), s.name, t.get("genre", s.name), info.get("name", ""), len(t.get("research", []))))
GORDER = ["飲食店", "美容院", "アパレル", "整体・整骨院", "不動産", "建築・土木", "教室・スクール", "その他"]
tbody = ""
for g in sorted(groups, key=lambda x: GORDER.index(x) if x in GORDER else 99):
    tbody += f"<h2>{html.escape(g)}</h2><ul>" + "".join(
        f'<li><a href="{html.escape(sl)}/"><b>{html.escape(ge)}</b><span>お手本：{html.escape(nm)}（架空店舗）／参考にしたサイト {n}件</span></a></li>' for _, sl, ge, nm, n in sorted(groups[g])) + "</ul>"
if groups:
    files["templates/index.html"] = page("ジャンル別お手本（フォーマットv2）", "業種・ジャンルごとのデモの型。店名・住所・電話・価格はすべて架空です",
        '<a class="back" href="../">デモLP一覧に戻る</a>' + tbody + '<p class="note">新しいデモは、店のジャンルに合うお手本をもとに作ります。</p>')
tlink = '<p><a href="all/" style="display:block;background:#B85A1E;color:#fff;border-radius:16px;padding:14px 16px;text-decoration:none;font-weight:700;margin-bottom:8px">全件を検索して見る（' + str(len(MANIFEST)) + '件）</a></p><p><a href="templates/" style="display:block;background:#2A1D12;color:#F7F2E8;border-radius:16px;padding:14px 16px;text-decoration:none;font-weight:700">ジャンル別お手本（フォーマット一覧）を見る</a></p>' if groups else ""
files["index.html"] = page("デモLP一覧", "MISERU+（株式会社DC）営業用サンプル（日付のフォルダごと）", tlink + top + '<p class="note">各ページは営業用のサンプルです。検索エンジンには載せない設定にしています。</p>')
_rows = "".join(f'<li data-q="{html.escape((m["name"]+" "+m["category"]+" "+m["area"]+" "+m["date"]).lower())}"><a href="../demo-lp/{m["date"]}/{html.escape(m["slug"])}/"><b>{html.escape(m["name"])}</b><span>{m["date"]}／{html.escape(m["category"])}／{html.escape(m["area"])}</span></a></li>' for m in sorted(MANIFEST, key=lambda x: (x["date"], x["name"]), reverse=True))
_search = ('<p><input id="q" type="search" placeholder="店名・業種・地域・日付で絞り込み" style="width:100%;font:inherit;padding:12px;border:2px solid #1F1B18;background:#fff"></p>'
  f'<p class="note" id="cnt">全{len(MANIFEST)}件</p><ul id="all">{_rows}</ul>'
  '<script>var q=document.getElementById("q"),L=document.querySelectorAll("#all li"),c=document.getElementById("cnt");q.addEventListener("input",function(){var v=q.value.trim().toLowerCase(),n=0;L.forEach(function(li){var ok=!v||li.dataset.q.indexOf(v)>-1;li.style.display=ok?"":"none";if(ok)n++});c.textContent=(v?n+"件 / ":"")+"全"+L.length+"件"})</script>')
files["all/index.html"] = page("デモ全件", f"全{len(MANIFEST)}件（新しい順）", '<a class="back" href="../">日付ごとの一覧に戻る</a>' + _search)
files["demos.json"] = json.dumps({"count": len(MANIFEST), "demos": sorted(MANIFEST, key=lambda x: (x["date"], x["name"]), reverse=True)}, ensure_ascii=False, indent=1)
files["robots.txt"] = "User-agent: *\nDisallow: /\n"
files["_headers"] = "/*\n  X-Robots-Tag: noindex\n"

# 一覧ページを書き出す
for p, c in files.items():
    q = ROOT / p; q.parent.mkdir(parents=True, exist_ok=True); q.write_text(c, encoding="utf-8")
print("一覧を更新:", ", ".join(dates))
