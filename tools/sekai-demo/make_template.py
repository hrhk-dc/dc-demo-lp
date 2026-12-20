#!/usr/bin/env python3
"""サンプル原本 → 型 template.html を生成する（原本ベースのプレースホルダ化）。

原本: sample-original.html
  = https://dc-demo-templates.pages.dev/miseru-samples/sekai-100000-photo
    （世界観型10万円プラン写真版サンプル、2026-12-20取得、1,815,868 bytes）
    GitHub hrhk-dc/dc-demo-templates の miseru-samples/sekai-100000-photo.html と同一内容想定。

方針: 原本のCSS/JS/構成/動きは一切変えない。変えるのは次の「コンテンツ差し替え範囲」だけ。
  1. 文言・写真URL・住所・電話・営業時間等を {{プレースホルダ}} 化
  2. DC側の要素の除去: 生成器スクリプト・AIチャットボットスクリプト（表示に不要な
     サンプル生成用コード）、「標準装備 SEO対策済み」ブロック、「Produced by」リンク、
     動きスクリプトのコメント内のプラン表記
  3. ドロワーを再構築する動きスクリプト内の営業時間・電話のハードコードも
     プレースホルダ化（表示内容なのでコンテンツ範囲）
各置換は出現回数をassertする。原本が更新されて回数が変わったらここで止まる。
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

# 原本の写真ID → 画像スロット（同じ写真の再利用箇所は同じスロット。原本の再利用パターンを維持）
PHOTO_SLOTS = {
    '858496': 'hero',        # ヒーロー／ドロワー背景／予約章背景
    '15998893': 'gal1',      # 序章背景／ギャラリー1
    '1860196': 'craft1',     # 強み1
    '8951245': 'craft2',     # 強み2
    '9424910': 'craft3',     # 強み3
    '4088769': 'atmosphere', # 雰囲気章（ピン）
    '8951498': 'menu_photo', # メニュー左写真
    '3298057': 'gal2',       # ギャラリー2／店舗情報帯背景
    '8093861': 'gal3',       # ギャラリー3／FAQ背景
    '3298065': 'gal4',       # ギャラリー4／ギャラリー背景
    '8112424': 'gal5',       # ギャラリー5／フッター背景
}


def sub(html, pattern, repl, count, flags=0):
    html, n = re.subn(pattern, repl, html, flags=flags)
    assert n == count, f'置換回数不一致 {pattern!r}: {n} != {count}'
    return html


def seq(html, pattern, names, flags=0):
    """出現順に {{name}} へ置換する。"""
    it = iter(names)
    html, n = re.subn(pattern, lambda m: '{{' + next(it) + '}}', html, flags=flags)
    assert n == len(names), f'順次置換回数不一致 {pattern!r}: {n} != {len(names)}'
    return html


def make_template(original: str) -> str:
    h = original

    # --- DC側スクリプト除去: 先頭2本（生成器・AIチャットボット）。表示済みDOMには不要 ---
    scripts = list(re.finditer(r'<script>.*?</script>\s*', h, re.S))
    assert len(scripts) == 21, f'script本数 {len(scripts)} != 21'
    assert 'PLANS' in scripts[0].group(0) and 'chatbot' in scripts[1].group(0)
    h = h[:scripts[0].start()] + h[scripts[2].start():]

    # --- 動きスクリプトのコメント内プラン表記を除去（コメントのみ・挙動不変） ---
    head, sep, tail = h.partition('<script>')
    tail = (tail.replace('MISERU+ ', '').replace('10万円', '').replace('10万', '')
            .replace('サンプル', 'サイト').replace('プラン', '型'))
    h = head + sep + tail

    # --- DC側表示ブロック除去 ---
    h = sub(h, r'<div class="gq-built[^>]*>.*?</div><p class="gs-stock-note">',
            '<p class="gs-stock-note">', 1, re.S)  # 標準装備 SEO対策済み 等
    h = sub(h, r'<a class="gq-ft-by"[^>]*>.*?</a>', '', 1, re.S)  # Produced by リンク

    # --- 写真URL → 画像スロット ---
    for pid, slot in PHOTO_SLOTS.items():
        # 背景写真は style="background-image:url(&quot;<URL>&quot;)" 形式。
        # URL末尾の &quot;（閉じ引用符）まで食うと生成物の背景が
        # ERR_INVALID_URL で描画されなくなるため、&quot; の手前で止める。
        h, n = re.subn(r'https://images\.pexels\.com/photos/' + pid
                       + r'/(?:(?!&quot;)[^"\')\s])*',
                       '{{img:' + slot + '}}', h)
        assert n >= 1, f'写真 {pid} が見つからない'
    # 背景写真の url(&quot;...&quot;) が閉じ引用符まで揃っていること
    bg_open = len(re.findall(r'background-image:\s*url\(&quot;\{\{img:', h))
    bg_closed = len(re.findall(
        r'background-image:\s*url\(&quot;\{\{img:[^}]+\}\}&quot;\)', h))
    assert bg_open == bg_closed and bg_open > 0, \
        f'背景url閉じ引用符 {bg_closed}/{bg_open}'
    assert 'images.pexels.com' not in h.split('<script>')[0], '本文に原本写真URLが残存'

    # --- メニュー行（原本4行のli形式をbuild.py側で件数分生成） ---
    h = sub(h, r'(<ol class="gq-list">).*?(</ol>)', r'\1{{menu_rows}}\2', 1, re.S)
    # 序章の本文（1文字ずつspan。build.pyが店文から生成）
    h = sub(h, r'(<p class="gq-pro-p[^>]*>).*?(</p>)', r'\1{{prologue_chars}}\2', 1, re.S)
    # 強み3件の見出し（行分割はコンテンツ）
    it = iter(['craft1_title', 'craft2_title', 'craft3_title'])
    h, n = re.subn(r'(<p class="gq-row-p[^>]*>).*?(</p>)',
                   lambda m: m.group(1) + '{{' + next(it) + '}}' + m.group(2), h, flags=re.S)
    assert n == 3, f'強み見出し {n}'

    # --- 個別文言 ---
    # headメタ（見た目・構成に影響しないコンテンツ範囲。原本はtitleのみ）
    h = sub(h, r'<title>sample</title>',
            '<title>{{title}}</title>\n'
            '<meta name="description" content="{{meta_description}}">\n'
            '<meta name="robots" content="noindex,nofollow">\n'
            '<meta property="og:title" content="{{title}}">\n'
            '<meta property="og:description" content="{{og_description}}">\n'
            '<meta property="og:type" content="website">\n'
            '<meta property="og:image" content="{{img:hero}}">\n'
            '<script type="application/ld+json">{{json_ld}}</script>', 1)
    h = sub(h, r'<b>家</b>', '<b>{{logo_mark}}</b>', 1)
    h = sub(h, r'飲食', '{{genre}}', 2)  # ヒーロー／雰囲気章の業種ラベル
    h = sub(h, r'地域で愛される、', '{{hero_catch1}}', 1)
    h = sub(h, r'>旬の味<', '>{{hero_catch2}}<', 1)
    h = sub(h, r'>ようこそ、<', '>{{prologue_catch1}}<', 1)
    h = sub(h, r'>家庭料理の店 ひだまりへ。<', '>{{prologue_catch2}}<', 1)
    h = sub(h, r'季節を、', '{{menu_head1}}', 1)
    h = sub(h, r'一皿に。', '{{menu_head2}}', 1)
    h = sub(h, r'おすすめの一皿', '{{menu_caption}}', 1)
    h = sub(h, r'※ 価格はサンプルです（税込）', '{{menu_note}}', 1)
    h = sub(h, r'※写真はイメージです。ご契約後、お店の写真に差し替えます。',
            '{{photo_note}}', 1)

    # マーキー／序章の英字（語だけ差し替え、流れ・回数は原本通り）
    for word, name in [('FRESH', 'mq1'), ('SEASONAL', 'mq2'),
                       ('HANDMADE', 'mq3'), ('LOCAL', 'mq4'),
                       ('Fresh', 'pro_word1'), ('Seasonal', 'pro_word2'),
                       ('Handmade', 'pro_word3')]:
        h, n = re.subn(r'(?<=>)' + word + r'(?=<)', '{{' + name + '}}', h)
        assert n >= 4, f'{word} 置換 {n}'

    # ギャラリーのキャプション／alt
    h = seq(h, r'(?<=<figcaption>)写真(?=</figcaption>)',
            [f'gal{i}_caption' for i in range(1, 6)])
    h = sub(h, r'alt="トップ写真"', 'alt="{{alt_hero}}"', 1)
    h = sub(h, r'<figcaption>トップ写真</figcaption>',
            '<figcaption>{{hero_caption}}</figcaption>', 1)
    h = sub(h, r'alt="メニュー・お料理の写真"', 'alt="{{alt_menu}}"', 1)
    h, n = re.subn(r'alt="写真"', 'alt="{{alt_photo}}"', h)
    assert n == 9, f'alt写真 {n}'

    # 営業時間・定休日まわり（文脈ごとに）
    h = sub(h, r'10:00 — 19:00', '{{hours_short}}', 3)  # ドロワー本文/ヒーロー/ドロワー再構築JS
    h = sub(h, r'<em>Closed</em>水曜日', '<em>Closed</em>{{closed_short}}', 3)  # 本文2+ドロワー再構築JS1
    h = sub(h, r'<p class="gq-hrs-s">.*?</p>', '<p class="gq-hrs-s">{{hours_sub}}</p>', 1, re.S)
    h = sub(h, r'<b>10:00</b>', '<b>{{open_time}}</b>', 1)
    h = sub(h, r'<b>19:00</b>', '<b>{{close_time}}</b>', 1)
    h = sub(h, r'営業時間 10:00〜19:00 ／ 定休日 水曜日', '{{contact_hours}}', 1)
    h = sub(h, r'営業時間 10:00〜19:00<br>定休日 水曜日<br>',
            '{{footer_hours}}<br>', 1)

    # 店舗情報表（5行: dt/ddともコンテンツ）
    h = seq(h, r'(?<=<dt>).*?(?=</dt>)', [f'info{i}_dt' for i in range(1, 6)])
    h = seq(h, r'(?<=<dd>).*?(?=</dd>)', [f'info{i}_dd' for i in range(1, 6)], re.S)
    h = sub(h, r'<p class="gq-small">受付 10:00〜19:00（ダミーの番号です）</p>',
            '<p class="gq-small">{{tel_note}}</p>', 1)
    h = sub(h, r'<small>ここにGoogleマップが入ります</small>',
            '<small>{{map_small}}</small>', 1)
    h = sub(h, r'<p class="gq-small">サンプル市中央1-2-3（ダミーの住所です）／ 駅から徒歩5分</p>',
            '<p class="gq-small">{{map_note}}</p>', 1)

    # FAQ 3件
    h = seq(h, r'(?<=<summary><em>Q\.\d\d</em><span>).*?(?=</span>)',
            ['faq1_q', 'faq2_q', 'faq3_q'], re.S)
    h = seq(h, r'(?<=</summary><p><span>).*?(?=</span></p>)',
            ['faq1_a', 'faq2_a', 'faq3_a'], re.S)

    # フッター
    h = sub(h, r'<p>サンプル市中央1-2-3（ダミー）</p>', '<p>{{address}}</p>', 1)
    h = sub(h, r'style="--gqn:11"', 'style="--gqn:{{ft_word_n}}"', 1)
    h = sub(h, r'© 2026 家庭料理の店 ひだまり — Sample site',
            '© 2026 {{shop_name}}', 1)
    h = sub(h, r'<em>Follow</em><a href="javascript:void\(0\)">Instagram</a>'
                r'<a href="javascript:void\(0\)">X</a>',
            '<em>{{footer_contact_em}}</em>'
            '<a href="{{footer_line_href}}">{{footer_line_label}}</a>'
            '<a href="tel:{{tel_href}}">{{footer_tel_label}}</a>', 1)

    # CTAの遷移先（予約章へ。見た目不変）
    h, n = re.subn(r'(<a class="gq-btn pri gq-mag" href=")javascript:void\(0\)(">)',
                   r'\1#gw-s-contact\2', h)
    assert n == 3, f'CTA {n}'
    h = sub(h, r'<a class="gs-fb-main" href="javascript:void\(0\)">',
            '<a class="gs-fb-main" href="#gw-s-contact">', 1)

    # 店名・電話（残り全部。本文＋ドロワー再構築JS）
    h, n = re.subn(r'家庭料理の店 ひだまり', '{{shop_name}}', h)
    assert n >= 10, f'店名 {n}'
    h, n = re.subn(r'0120-000-000', '{{tel}}', h)
    assert n >= 8, f'電話表示 {n}'
    h, n = re.subn(r'tel:0120000000', 'tel:{{tel_href}}', h)
    assert n >= 8, f'電話リンク {n}'

    # 残存チェック（型の時点で原本コンテンツが残っていないこと。
    # CSS内の未使用クラス名等はstyle完全一致を優先して残す）
    for bad in ['ひだまり', '0120', 'サンプル市', '家庭料理', 'MISERU',
                '標準装備', 'SEO対策済み', 'chatbot']:
        assert bad not in h, f'型に残存: {bad}'
    return h


def main():
    original = (HERE / 'sample-original.html').read_text(encoding='utf-8')
    tpl = make_template(original)
    (HERE / 'template.html').write_text(tpl, encoding='utf-8')
    print(f'template.html {len(tpl)} chars / placeholders '
          f'{len(set(re.findall(chr(123)*2 + "([^}]+)" + chr(125)*2, tpl)))}種')


if __name__ == '__main__':
    main()
