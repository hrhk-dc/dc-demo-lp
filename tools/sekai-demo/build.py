#!/usr/bin/env python3
"""世界観型サンプル原本ベースのデモ生成: 店JSON → index.html

使い方:
  python3 tools/sekai-demo/build.py tools/sekai-demo/shops/<店>.json <出力dir>

- template.html（サンプル原本 sample-original.html を make_template.py で
  プレースホルダ化した型）の {{...}} を店JSONの内容で置換するだけ。
  CSS/JS/構成/動きはサンプル原本と同一（保証は diff_check.py）。
- 画像は assets/<業種>/ の webp を data URI で埋め込む（公開pushがUTF-8のみのため）。
- 店JSONの書き方は shops/sorriso.json と README.md を参照。
"""
import base64
import html as html_mod
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def esc(s):
    return html_mod.escape(str(s), quote=False)


def flatten(shop: dict) -> dict:
    v = dict(shop['values'])
    # 序章本文: 原本と同じ1文字ずつ span（--ci 連番）
    v['prologue_chars'] = ''.join(
        f'<span class="gq-c" style="--ci:{i}">{esc(c)}</span>'
        for i, c in enumerate(shop['prologue_text']))
    # 強み見出し: 原本と同じ行マスク span（--k 連番）
    for i, c in enumerate(shop['craft'], 1):
        v[f'craft{i}_title'] = ''.join(
            f'<span class="gq-ln"><span style="--k:{k}">{esc(line)}</span></span>'
            for k, line in enumerate(c['title_lines']))
    for i, f in enumerate(shop['faq'], 1):
        v[f'faq{i}_q'] = esc(f['q'])
        v[f'faq{i}_a'] = esc(f['a'])
    for i, r in enumerate(shop['info'], 1):
        v[f'info{i}_dt'] = esc(r['dt'])
        v[f'info{i}_dd'] = r['dd']  # <br>可（コンテンツ側の改行）
    # フッター巨大店名の文字数（原本 --gqn と同じ役割）
    v.setdefault('ft_word_n', str(len(v['shop_name'])))
    return v


def menu_rows(shop: dict, img_uri) -> str:
    """原本のメニュー行 li 形式そのまま、店の件数分（原本は4件）。"""
    rows = []
    for i, m in enumerate(shop['menu']):
        rows.append(
            f'<li class="gq-rv in" style="--d:{i * 0.08:.2f}s" '
            f'data-gqh="{img_uri(m["image"])}">'
            f'<em>{i + 1:02d}</em><b>{esc(m["name"])}</b><i></i>'
            f'<span>{esc(m["price"])}</span></li>')
    return ''.join(rows)


def build(shop: dict) -> str:
    tpl = (HERE / 'template.html').read_text(encoding='utf-8')
    values = flatten(shop)
    # 電話未掲載の店: contact_href があれば tel: リンクを公式LINE等へ置換（任意・2026-12-26追加）
    if values.get('contact_href'):
        tpl = tpl.replace('href="tel:{{tel_href}}"', 'href="{{contact_href}}"')
        tpl = tpl.replace('>電話で予約する<', '>LINEで予約する<').replace('電話でのご予約・お問い合わせ', 'LINEでのご予約・お問い合わせ')
        tpl = tpl.replace('電話番号（タップで発信）', values.get('contact_label', '公式LINE（タップで開く）'))

    def img_uri(rel):
        p = HERE / 'assets' / rel
        # 使用禁止素材（ブランド名可読等）は生成側でも弾く。index.json が台帳。
        idx_path = p.parent / 'index.json'
        if idx_path.exists():
            idx = json.loads(idx_path.read_text(encoding='utf-8'))
            for item in idx.get('images', []):
                if item.get('file') == p.name and (
                        item.get('banned') or '使用禁止' in str(item.get('note', ''))):
                    sys.exit(f"使用禁止素材は使えない: {rel} "
                             f"({item.get('banned_reason') or item.get('note')})")
        if not p.exists():
            sys.exit(f'画像なし: {p}（webp実体はGitHubに無くローカル保持。'
                     f'{idx_path} の pexels_id から tools/fetch_pexels.py で再取得し、'
                     f'この場所へ配置してから再実行する）')
        return 'data:image/webp;base64,' + base64.b64encode(p.read_bytes()).decode()

    for slot, rel in shop['images'].items():
        values[f'img:{slot}'] = img_uri(rel)
    values['menu_rows'] = menu_rows(shop, img_uri)
    missing = [k for k in sorted(set(re.findall(r'\{\{([^}]+)\}\}', tpl)))
               if k not in values]
    if missing:
        sys.exit('未入力プレースホルダ: ' + ', '.join(missing))
    out = re.sub(r'\{\{([^}]+)\}\}', lambda m: str(values[m.group(1)]), tpl)
    assert '{{' not in out
    return out


def main():
    shop_path, out_dir = Path(sys.argv[1]), Path(sys.argv[2])
    shop = json.loads(shop_path.read_text(encoding='utf-8'))
    out = build(shop)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / 'index.html').write_text(out, encoding='utf-8')
    print(f'{out_dir}/index.html {len(out)} chars')


if __name__ == '__main__':
    main()
