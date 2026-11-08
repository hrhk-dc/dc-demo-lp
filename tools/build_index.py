#!/usr/bin/env python3
# demo-lp/<日付>/<slug>/index.html を走査して、トップと日付ごとの一覧ページを作る
import json, io, zipfile, hashlib, base64, html, shutil
from pathlib import Path

ROOT = Path("/home/claude/dc-demo-lp")

CSS = """<style>
:root{--ink:#1F1B18;--paper:#F4F1EC;--red:#C0392B;--line:#D8D0C4}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:16px/1.8 "Hiragino Sans","Noto Sans JP",sans-serif;letter-spacing:.03em}
header{background:#1F1B18;color:#F4F1EC;padding:28px 20px 24px}header h1{margin:0;font-size:26px;letter-spacing:.06em}header p{margin:.3em 0 0;font-size:14px;opacity:.85}
main{max-width:760px;margin:0 auto;padding:24px 20px 60px}
h2{font-size:20px;border-left:6px solid var(--red);padding-left:.6em;margin:1.6em 0 .6em}
ul{list-style:none;margin:0;padding:0;border-top:2px solid var(--ink)}
li{border-bottom:1px solid var(--line)}
li a{display:block;padding:14px 4px;text-decoration:none;min-height:56px}
li a b{display:block;font-size:18px}li a span{font-size:14px;color:#5B524A}
a:focus-visible{outline:3px solid var(--red)}
.note{font-size:14px;color:#5B524A}
.back{display:inline-block;margin:0 0 12px;font-size:14px}
</style>"""

def page(title, sub, body):
    return f"""<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>{html.escape(title)}</title>{CSS}</head><body><header><h1>{html.escape(title)}</h1><p>{html.escape(sub)}</p></header><main>{body}</main></body></html>"""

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
    items = "".join(f'<li><a href="{html.escape(slug)}/"><b>{html.escape(n)}</b><span>{html.escape(a)}</span></a></li>' for slug, n, a in shops)
    files[f"demo-lp/{d}/index.html"] = page(f"デモLP {d}", f"{len(shops)}件", f'<a class="back" href="../../">すべての日付に戻る</a><ul>{items}</ul><p class="note">このページは株式会社DCの営業用サンプル一覧です。</p>')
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
GORDER = ["飲食店", "美容院", "アパレル", "整体・整骨院", "不動産", "建築・土木", "その他"]
tbody = ""
for g in sorted(groups, key=lambda x: GORDER.index(x) if x in GORDER else 99):
    tbody += f"<h2>{html.escape(g)}</h2><ul>" + "".join(
        f'<li><a href="{html.escape(sl)}/"><b>{html.escape(ge)}</b><span>お手本：{html.escape(nm)}（架空店舗）／参考にしたサイト {n}件</span></a></li>' for _, sl, ge, nm, n in sorted(groups[g])) + "</ul>"
if groups:
    files["templates/index.html"] = page("ジャンル別お手本（フォーマットv2）", "業種・ジャンルごとのデモの型。店名・住所・電話・価格はすべて架空です",
        '<a class="back" href="../">デモLP一覧に戻る</a>' + tbody + '<p class="note">新しいデモは、店のジャンルに合うお手本をもとに作ります。</p>')
tlink = '<p><a href="templates/" style="display:block;background:#1F1B18;color:#F4F1EC;padding:14px 16px;text-decoration:none;font-weight:700">ジャンル別お手本（フォーマット一覧）を見る</a></p>' if groups else ""
files["index.html"] = page("デモLP一覧", "株式会社DC 営業用サンプル（日付のフォルダごと）", tlink + top + '<p class="note">各ページは営業用のサンプルです。検索エンジンには載せない設定にしています。</p>')
files["robots.txt"] = "User-agent: *\nDisallow: /\n"
files["_headers"] = "/*\n  X-Robots-Tag: noindex\n"

# 一覧ページを書き出す
for p, c in files.items():
    q = ROOT / p; q.parent.mkdir(parents=True, exist_ok=True); q.write_text(c, encoding="utf-8")
print("一覧を更新:", ", ".join(dates))
