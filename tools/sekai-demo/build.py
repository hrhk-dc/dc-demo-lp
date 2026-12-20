#!/usr/bin/env python3
"""世界観型（sekai）10万円プラン写真版デモ生成: 店JSON → index.html

使い方:
  python3 tools/sekai-demo/build.py tools/sekai-demo/shops/<店>.json <出力dir>

- template.html の {{プレースホルダ}} を店JSONの内容で置換するだけ。
  CSS/JS/レイアウト/動きは型と完全同一（差分確認は diff_check.py）。
- 画像は assets/<業種>/ の webp を data URI で埋め込む（公開pushが
  UTF-8のみのため。nailsonデモと同じ方式）。
- 店JSONの書き方は shops/sorriso.json と README.md を参照。
"""
import base64, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

def flatten(shop: dict) -> dict:
    """構造化JSON（menu/craft/faq/info配列）を型のキーへ展開する。"""
    v = dict(shop.get('values', {}))
    for i, m in enumerate(shop.get('menu', []), 1):
        v[f'menu{i}_name'] = m['name']; v[f'menu{i}_price'] = m['price']
        v[f'menu{i}_meta'] = m.get('meta', ''); v[f'menu{i}_text'] = m['text']
        tags = m.get('tags', [])
        v[f'menu{i}_tags'] = ('<ul class="tags">' + ''.join(f'<li>{t}</li>' for t in tags) + '</ul>') if tags else ''
        v.setdefault(f'alt_menu{i}', m.get('alt', f"{m['name']}のイメージ"))
    for i, c in enumerate(shop.get('craft', []), 1):
        v[f'craft{i}_no'] = c['no']; v[f'craft{i}_title'] = c['title']; v[f'craft{i}_text'] = c['text']
        v.setdefault(f'alt_craft{i}', c.get('alt', '店内のイメージ'))
    for i, f in enumerate(shop.get('figs', []), 1):
        v[f'fig{i}_n'] = f['n']; v[f'fig{i}_l'] = f['l']
    for i, f in enumerate(shop.get('faq', []), 1):
        v[f'faq{i}_q'] = f['q']; v[f'faq{i}_a'] = f['a']
    for i, r in enumerate(shop.get('info', []), 1):
        v[f'info{i}_dt'] = r['dt']; v[f'info{i}_dd'] = r['dd']
    for i, p in enumerate(shop.get('photo', []), 1):
        v[f'photo{i}_label'] = p['label']; v[f'photo{i}_cap'] = p['cap']
        v.setdefault(f'alt_photo{i}', p.get('alt', '店内のイメージ'))
    for i, vc in enumerate(shop.get('voice', []), 1):
        v[f'voice{i}'] = vc['text']; v[f'voice{i}_by'] = vc['by']
    return v

def main():
    shop_path, out_dir = Path(sys.argv[1]), Path(sys.argv[2])
    shop = json.loads(shop_path.read_text(encoding='utf-8'))
    tpl = (HERE / 'template.html').read_text(encoding='utf-8')
    values = flatten(shop)
    # 画像スロット: shop.images = {スロット名: assets相対パス}
    for slot, rel in shop['images'].items():
        p = HERE / 'assets' / rel
        assert p.exists(), f'画像なし: {p}'
        values[f'img:{slot}'] = 'data:image/webp;base64,' + base64.b64encode(p.read_bytes()).decode()
    missing = [k for k in sorted(set(re.findall(r'\{\{([^}]+)\}\}', tpl))) if k not in values]
    if missing:
        sys.exit('未入力プレースホルダ: ' + ', '.join(missing))
    html = re.sub(r'\{\{([^}]+)\}\}', lambda m: str(values[m.group(1)]), tpl)
    assert '{{' not in html
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / 'index.html').write_text(html, encoding='utf-8')
    print(f"{out_dir}/index.html {len(html)} bytes")

if __name__ == '__main__':
    main()
