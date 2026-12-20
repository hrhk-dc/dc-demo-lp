#!/usr/bin/env python3
"""生成デモと型（サンプル）の差分がコンテンツ部分だけか機械確認する。

使い方:
  python3 tools/sekai-demo/diff_check.py <生成index.html> [店JSON]

確認内容:
  1. <style> ブロックが型と完全一致（デザイン・色・レイアウト不変）
  2. <script> ブロックが、プレースホルダ置換分を除き型と一致（動き不変）
  3. HTML構造（タグ列）が型と一致（セクション構成不変）
  4. 店JSONを渡した場合は再生成結果と完全一致（手作業の混入なし）
  5. 禁止文字列（旧プラン料金・サンプル店名・ダミー連絡先等）の残存なし
"""
import json, re, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
FORBIDDEN = ['ひだまり', 'NAILS ON', '0120-000', '03-1234-5678',
             '10万円プラン', '5万円プラン', '1万円プラン', 'MISERU+サンプル']

def block(html, tag):
    m = re.search(rf'<{tag}.*?</{tag}>', html, re.S)
    return m.group(0) if m else ''

def tags(html):
    html = re.sub(r'data:image/[^"\')]+', 'DATAURI', html)
    return re.findall(r'</?([a-zA-Z][a-zA-Z0-9]*)', html)

def main():
    out = Path(sys.argv[1]).read_text(encoding='utf-8')
    tpl = (HERE / 'template.html').read_text(encoding='utf-8')
    ok = True
    def check(name, cond, detail=''):
        nonlocal ok
        print(('OK  ' if cond else 'NG  ') + name + (f'  {detail}' if detail else ''))
        ok = ok and cond
    check('style完全一致', block(out, 'style') == block(tpl, 'style'))
    # scriptはプレースホルダをワイルドカード化して照合
    pat = re.escape(block(tpl, 'script'))
    pat = re.sub(r'\\\{\\\{[^}]+\\\}\\\}', '.*?', pat, flags=re.S)
    check('script一致（置換分除く）', re.fullmatch(pat, block(out, 'script'), re.S) is not None)
    # タグ列: 型側のtags用プレースホルダ（ul/liを生成）分を許容するため、
    # 生成側からul.tagsブロックを除いて比較する
    def norm(html):
        html = re.sub(r'<ul class="tags">.*?</ul>', '', html, flags=re.S)
        # 文言側の改行制御span（nb）はコンテンツ側の調整なので数えない
        return [t for t in tags(html) if t not in ('span', 'br')]
    check('タグ構造一致（tags・nb span除く）', norm(out) == norm(tpl),
          f"生成{len(norm(out))} / 型{len(norm(tpl))}")
    if len(sys.argv) > 2:
        with tempfile.TemporaryDirectory() as td:
            subprocess.run([sys.executable, str(HERE / 'build.py'), sys.argv[2], td],
                           check=True, capture_output=True)
            regen = (Path(td) / 'index.html').read_text(encoding='utf-8')
        check('店JSONからの再生成と完全一致', regen == out)
    bad = [w for w in FORBIDDEN if w in out]
    check('禁止文字列の残存なし', not bad, ', '.join(bad))
    check('未置換プレースホルダなし', '{{' not in out)
    print('RESULT', 'ALL OK' if ok else 'NGあり')
    sys.exit(0 if ok else 1)

if __name__ == '__main__':
    main()
