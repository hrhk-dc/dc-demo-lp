#!/usr/bin/env python3
"""生成デモとサンプル原本の差分がコンテンツだけか機械確認する。

使い方:
  python3 tools/sekai-demo/diff_check.py <生成index.html> [店JSON]

保証の連鎖:
  1. template.html == make_template(sample-original.html) の再生成結果
     （型が原本からコンテンツ差し替え範囲だけで作られている）
  2. 生成物の <style> が原本と完全一致（配色・レイアウト不変）
  3. 生成物の <script> が原本の動きスクリプト（生成器・AIチャットボット除く19本）と、
     プレースホルダ置換分（ドロワー内の営業時間・電話）を除き一致（動き不変）
  4. タグ構造が原本と一致（除去した標準装備ブロック・Produced byリンク、
     件数が変わるメニュー行・序章の文字span・強み見出し行を除く）
  5. 店JSONからの再生成と完全一致（手作業の混入なし）
  6. 禁止文字列（サンプル店名・ダミー連絡先・DC料金/プラン・AIボット等）の残存なし
  7. 背景写真インラインstyleの url(&quot;...&quot;) 形式（閉じ引用符欠けは
     ブラウザで ERR_INVALID_URL となり背景が描画されないため機械検出する）
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from make_template import make_template  # noqa: E402

FORBIDDEN = ['ひだまり', '家庭料理', '0120-000', '0120000000', 'サンプル市',
             'ダミー', 'MISERU', '標準装備', 'SEO対策済み', 'chatbot', 'mcb-btn',
             '10万円', '5万円', '1万円', '制作費', 'NAILS ON']


def style_block(html):
    m = re.search(r'<style>.*?</style>', html, re.S)
    return m.group(0) if m else ''


def scripts(html):
    return re.findall(r'<script>.*?</script>', html, re.S)


def norm_tags(html, is_original=False):
    """構成比較用に、コンテンツで件数が変わる部分と除去ブロックを落としてタグ列化。"""
    h = html[html.find('<body'):]  # headメタはコンテンツ範囲として比較対象外
    h = re.sub(r'<script>.*?</script>', '', h, flags=re.S)
    if is_original:
        h = re.sub(r'<div class="gq-built[^>]*>.*?</div>', '', h, flags=re.S)
        h = re.sub(r'<a class="gq-ft-by"[^>]*>.*?</a>', '', h, flags=re.S)
    h = re.sub(r'(<ol class="gq-list">).*?(</ol>)', r'\1\2', h, flags=re.S)
    h = re.sub(r'(<p class="gq-pro-p[^>]*>).*?(</p>)', r'\1\2', h, flags=re.S)
    h = re.sub(r'(<p class="gq-row-p[^>]*>).*?(</p>)', r'\1\2', h, flags=re.S)
    h = re.sub(r'data:image/[^"\')]+', 'DATAURI', h)
    # <br> は住所等のコンテンツ側改行なので数えない
    return [t for t in re.findall(r'</?([a-zA-Z][a-zA-Z0-9]*)', h) if t != 'br']


def main():
    out = Path(sys.argv[1]).read_text(encoding='utf-8')
    original = (HERE / 'sample-original.html').read_text(encoding='utf-8')
    tpl = (HERE / 'template.html').read_text(encoding='utf-8')
    ok = True

    def check(name, cond, detail=''):
        nonlocal ok
        print(('OK  ' if cond else 'NG  ') + name + (f'  {detail}' if detail else ''))
        ok = ok and cond

    check('型=原本からの再生成と完全一致', make_template(original) == tpl)
    check('style原本と完全一致', style_block(out) == style_block(original),
          f'{len(style_block(out))} chars')
    # script: 型側プレースホルダをワイルドカード化して照合
    tpl_cmp = tpl
    if 'contact_href' in out or (len(sys.argv) > 2 and 'contact_href' in Path(sys.argv[2]).read_text(encoding='utf-8')):
        # build.py の contact_href 置換（電話未掲載の店）と同じ変換を型側にも適用
        tpl_cmp = tpl.replace('href="tel:{{tel_href}}"', 'href="{{contact_href}}"')
        tpl_cmp = tpl_cmp.replace('>電話で予約する<', '>LINEで予約する<').replace('電話でのご予約・お問い合わせ', 'LINEでのご予約・お問い合わせ')
    tpl_scripts, out_scripts = scripts(tpl_cmp), scripts(out)
    check('script本数（原本21-生成器/ボット2=19）',
          len(out_scripts) == len(tpl_scripts) == len(scripts(original)) - 2,
          f'生成{len(out_scripts)}')
    def script_match(t, o):
        pat = re.sub(r'\\\{\\\{[^}]+\\\}\\\}', '.*?', re.escape(t), flags=re.S)
        return re.fullmatch(pat, o, re.S) is not None
    check('script一致（置換分除く）',
          all(script_match(t, o) for t, o in zip(tpl_scripts, out_scripts)))
    check('タグ構造原本と一致（除去/件数可変部除く）',
          norm_tags(out) == norm_tags(original, is_original=True),
          f'生成{len(norm_tags(out))} / 原本{len(norm_tags(original, True))}')
    if len(sys.argv) > 2:
        with tempfile.TemporaryDirectory() as td:
            subprocess.run([sys.executable, str(HERE / 'build.py'), sys.argv[2], td],
                           check=True, capture_output=True)
            regen = (Path(td) / 'index.html').read_text(encoding='utf-8')
        check('店JSONからの再生成と完全一致', regen == out)
    bad = [w for w in FORBIDDEN if w in out]
    check('禁止文字列の残存なし', not bad, ', '.join(bad))
    check('未置換プレースホルダなし', '{{' not in out)
    check('原本写真URLの残存なし', 'images.pexels.com' not in out)
    # 背景写真 url(&quot;data:...&quot;) の閉じ引用符チェック。
    # 候補（data:/http(s):// で始まる背景url）全件が &quot;) で閉じていること。
    # JS内の文字列連結（url(&quot;' + esc(...) + '&quot;)）は候補に含めない。
    bg_candidates = len(re.findall(
        r'background-image:\s*url\(&quot;(?:data:|https?://)', out))
    bg_valid = len(re.findall(
        r'background-image:\s*url\(&quot;'
        r'(?:data:image/[a-z0-9.+-]+;base64,[A-Za-z0-9+/=]+'
        r'|https?://(?:(?!&quot;)[^"\')\s])+)&quot;\)', out))
    check('背景url形式（閉じ引用符あり・ERR_INVALID_URLなし）',
          bg_candidates > 0 and bg_valid == bg_candidates,
          f'正常{bg_valid}/{bg_candidates}件')
    print('RESULT', 'ALL OK' if ok else 'NGあり')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
