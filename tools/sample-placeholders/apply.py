#!/usr/bin/env python3
"""content.json を template.html に流し込んで index.html を生成する。

使い方:
  python3 apply.py <型名> <content.json> [-o 出力先]
  例: python3 apply.py sekai content.json
      python3 apply.py sekai content.json -o out/index.html

  型名の代わりに template.html のパスも渡せる:
      python3 apply.py sekai/template.html content.json

チェック (1つでも当てはまるとエラーで終了し、出力しない):
  - content.json に無いキー (未置換プレースホルダ)
  - template.html に無いキー (未知キー。綴り間違いの検出)
  - 値が文字列でないキー
  - 生成結果に {{...}} が残っている (値の中にプレースホルダを書いた場合など)

値はHTMLにそのまま挿入される。URL中の & は &amp; と書き、改行したい所は <br> と書く。
空文字 "" は許可する (1文字分割表示の余りなどを消す用)。
"""
import argparse
import json
import re
import sys
from pathlib import Path

PLACEHOLDER_RE = re.compile(r"\{\{([a-zA-Z0-9_]+)\}\}")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("type_or_template", help="型名 (sekai/corp/lp/wa/pop) または template.html のパス")
    ap.add_argument("content", help="content.json のパス")
    ap.add_argument("-o", "--output", default="index.html", help="出力先 (既定: index.html)")
    args = ap.parse_args()

    here = Path(__file__).resolve().parent
    cand = Path(args.type_or_template)
    if cand.is_file():
        template_path = cand
    else:
        template_path = here / args.type_or_template / "template.html"
    if not template_path.is_file():
        sys.exit(f"エラー: template.html が見つかりません: {template_path}")

    content_path = Path(args.content)
    if not content_path.is_file():
        sys.exit(f"エラー: content.json が見つかりません: {content_path}")
    try:
        content = json.loads(content_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        sys.exit(f"エラー: content.json がJSONとして読めません: {e}")
    if not isinstance(content, dict):
        sys.exit("エラー: content.json は {キー: 値} のオブジェクトにしてください")

    template = template_path.read_text(encoding="utf-8")
    needed = []
    for m in PLACEHOLDER_RE.finditer(template):
        if m.group(1) not in needed:
            needed.append(m.group(1))

    errors = []
    missing = [k for k in needed if k not in content]
    if missing:
        errors.append("未置換プレースホルダ (content.jsonに無いキー): " + ", ".join(missing))
    unknown = [k for k in content if k not in needed]
    if unknown:
        errors.append("未知キー (template.htmlに無いキー): " + ", ".join(unknown))
    non_string = [k for k, v in content.items() if not isinstance(v, str)]
    if non_string:
        errors.append("値が文字列でないキー: " + ", ".join(non_string))
    if errors:
        for e in errors:
            print(e, file=sys.stderr)
        sys.exit(1)

    html = PLACEHOLDER_RE.sub(lambda m: content[m.group(1)], template)
    leftover = sorted(set(PLACEHOLDER_RE.findall(html)))
    if leftover:
        sys.exit("エラー: 生成結果にプレースホルダが残っています: " + ", ".join(leftover))

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print(f"生成完了: {out} (フィールド {len(needed)} 件を置換)")


if __name__ == "__main__":
    main()
