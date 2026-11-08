#!/usr/bin/env python3
"""ジャンル別お手本デモを作る。
  python3 tools/formats/build.py sushi        → templates/<slug>/index.html, place.json
  python3 tools/formats/build.py all
各ジャンルは genres/<名前>.py に G（設定）と SLUG・LABEL・GROUP・ORDER を持つ。
"""
import sys, json, importlib, pathlib
HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
import engine

def build(name):
    m = importlib.import_module(f"genres.{name}")
    html = engine.page(m.G)
    out = ROOT / "templates" / m.SLUG
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(html, encoding="utf-8")
    meta = dict(m.G["place"]); meta["template"] = {"genre": m.LABEL, "group": m.GROUP, "order": m.ORDER, "research": getattr(m, "RESEARCH", [])}
    (out / "place.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"built {m.SLUG} ({len(html)//1024}KB)")
    return out

if __name__ == "__main__":
    names = sys.argv[1:]
    if names == ["all"]:
        names = sorted(p.stem for p in (HERE / "genres").glob("*.py") if not p.stem.startswith("_"))
    for n in names: build(n)
