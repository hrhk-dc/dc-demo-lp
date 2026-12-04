#!/usr/bin/env python3
"""実在のお店のデモを、ジャンル別お手本から作る。

  python3 tools/formats/make_shop.py list
      → 使えるジャンル（お手本）の一覧
  python3 tools/formats/make_shop.py new <ジャンル名> <訪問日 YYYY-MM-DD> <slug>
      → tools/formats/shops/<訪問日>_<slug>.py を作る（お手本の設定をコピーし、
        place は demo-lp/<訪問日>/<slug>/place.json を読むように差し替える）
  python3 tools/formats/make_shop.py build <shopファイル>
      → demo-lp/<訪問日>/<slug>/index.html を作る。お手本の架空店舗の名前・電話・住所が
        残っていたら止まる（差し替え忘れ防止）

【作り方の原則（2026-12 改訂）】
・お手本（templates/<ジャンル>/）の構造・全セクション・デザイン・JS機能・写真の枚数と配置をそのまま使う。
  ゼロから簡易版を作らない。shop ファイルは new で作った「お手本の全コピー」から始め、削らない。
・差し替えるのは店舗固有の情報だけ（店名・地域・ジャンル語・マップ/座標・分かっている住所/電話/営業時間）。
  shop ファイル末尾の「店舗固有の差し替え」ブロック（G.update と SUBS）だけを書き換える。
・品書き・価格・営業時間・店主紹介・強みなど、実データが無い項目はお手本のサンプル内容のまま残し、
  build が「表示例」の注記を自動で付ける。『お店に確認して記入します』だけの空欄にしない。
・build は place.json に template / template_slug を書き、お手本の写真（img/）をコピーする。
  check_demo.py の品質ゲートが、お手本と比べて薄いデモを不合格にする。
"""
import sys, re, json, importlib.util, pathlib
HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))


def load(path):
    spec = importlib.util.spec_from_file_location(pathlib.Path(path).stem.replace("-", "_"), path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


def cmd_list():
    rows = []
    for p in sorted((HERE / "genres").glob("*.py")):
        if p.stem.startswith("_"): continue
        m = load(p); rows.append((m.GROUP, m.ORDER, p.stem, m.LABEL, m.SLUG))
    for g, o, n, l, s in sorted(rows):
        print(f"{g}\t{n}\t{l}\t（お手本 https://dc-demo-sites.pages.dev/templates/{s}/）")


SHOP_BLOCK = '''

# =====================================================================
# 店舗固有の差し替え（ここだけ書き換える。上のお手本の中身は削らない）
#   差し替えてよいもの：店名・地域・ジャンル語・マップ/座標・分かっている住所/電話/営業時間
#   差し替えないもの  ：品書き・価格・店主紹介・強み等のサンプル内容（build が「表示例」注記を付ける）
# =====================================================================
G.update(
    area_line="{area}　{genre_word}",      # FVの小さな地域行
    name_small="",                          # 店名を2行にする時の上の行（不要なら "" ）
    name_big="{name}",                      # 店名（一番目立たせる）
    title_genre="{genre_label}",
    description="{area}の{genre_label}「{name}」のご案内（営業用サンプル）。",
    share_title="{name}（{genre_label}）",
)
# お手本の架空店舗の言葉 → この店の言葉（HTML全体を置換。長い語を先に）。名前・地域は build が自動でも置換する
SUBS = []
'''


def cmd_new(genre, date, slug):
    src = (HERE / "genres" / f"{genre}.py").read_text(encoding="utf-8")
    a = src.index("\nplace = {"); b = src.index("\n}\n", a) + 3
    out_dir = f"demo-lp/{date}/{slug}"
    head = (f'"""実店舗デモ：{out_dir}（お手本 genres/{genre}.py の全コピーから作成）\n'
            'お手本の構造・全セクション・機能は削らない。書き換えるのは末尾の「店舗固有の差し替え」ブロックだけ。\n'
            'トップ画像・メニュー写真など：お手本の img/ と同じ枚数・配置が自動でコピーされる（ジャンルに合う画像）。\n'
            'SNS：お店の実アカウントが分かれば place.json の sns に {"Instagram": "URL"} を入れる。"""\n')
    body = src[src.index("from engine import *"):a]
    body += (f'\nimport json, pathlib\nOUT = "{out_dir}"\nTEMPLATE = "{genre}"\n'
             'place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))\n')
    body += src[b:]
    pj = ROOT / out_dir / "place.json"
    P = json.loads(pj.read_text(encoding="utf-8")) if pj.exists() else {}
    tplm = load(HERE / "genres" / f"{genre}.py")
    body += SHOP_BLOCK.format(name=P.get("name") or "店名", area=P.get("area") or "地域", genre_word=tplm.LABEL,
                              genre_label=P.get("category") or tplm.LABEL)
    dst = HERE / "shops" / f"{date}_{slug}.py"
    dst.parent.mkdir(exist_ok=True)
    if dst.exists(): sys.exit(f"もうあります: {dst}")
    dst.write_text(head + body, encoding="utf-8")
    if not pj.exists():
        print(f"注意: {out_dir}/place.json がまだありません。先に作ってください。")
    print(dst)


SAMPLE_NOTE = ('<p class="note sample-note">※この項目の内容（{what}）は、ジャンルに合わせた<b>表示例</b>です。'
               '実際の内容は、お店に確認して差し替えます。</p>')
SAMPLE_WHAT = {"menu": "品書き・料金", "k-kanban": "看板メニュー・料金", "k-story": "食べ方の案内", "strengths": "強みの文章",
               "k-people": "店主・担当者の紹介", "seats": "席・店内の案内", "k-anshin": "席数・お支払い・ご利用の決まり", "konomi": "選べる内容・料金",
               "reserve": "お知らせの内容", "access": "営業時間・駅からの道順"}


def add_sample_notes(html):
    """実データが無い項目に『表示例』の注記を付ける（お手本の中身は残す）"""
    for sid, what in SAMPLE_WHAT.items():
        m = re.search(r'<section\b[^>]*\bid="%s"' % re.escape(sid), html)
        if not m: continue
        end = html.index("</section>", m.start())
        cut = html.rindex("</div>", m.start(), end)
        if "sample-note" in html[m.start():end]: continue
        html = html[:cut] + SAMPLE_NOTE.format(what=what) + html[cut:]
    return html


def copy_template_images(tpl_slug, out):
    """お手本と同じ写真（トップ・こだわり等）をコピーする。既にあるファイルは上書きしない"""
    src = ROOT / "templates" / tpl_slug / "img"
    if not src.exists(): return
    (out / "img").mkdir(parents=True, exist_ok=True)
    for f in src.iterdir():
        if not (out / "img" / f.name).exists():
            (out / "img" / f.name).write_bytes(f.read_bytes())


def cmd_build(path):
    m = load(path)
    tplm = load(HERE / "genres" / f"{m.TEMPLATE}.py")
    tpl = tplm.place
    out = ROOT / m.OUT
    copy_template_images(tplm.SLUG, out)  # お手本と同じ写真（トップ・こだわり等）を先にコピー
    if not m.G.get("hero_img") and (out / "img" / "hero-wide.webp").exists():
        tall = (out / "img" / "hero-tall.webp").exists()
        m.G["hero_img"] = {"wide": "img/hero-wide.webp", "tall": "img/hero-tall.webp" if tall else None,
                           "alt": f'{m.place["name"]}のイメージ写真'}
    if m.place.get("sns") and not m.G.get("sns"):
        m.G["sns"] = m.place["sns"]
    html = __import__("engine").page(m.G)
    html = __import__("kata").inject(html, m.G)  # 人気店サイトから学んだ型（G["kata"] に書いたものだけ）
    html, _ = __import__("sections").apply(html, getattr(tplm, "SLUG", ""))  # 項目を10〜12個に絞る（お知らせ・新着は外す）
    # 店舗固有の言葉に置換（お手本の架空店名・地域 → この店）。長い語を先に
    subs = list(getattr(m, "SUBS", []))
    for old, new in ((tpl["name"], m.place["name"]), (tpl.get("area"), m.place.get("area") or ""), (tpl.get("name_kana"), m.place.get("name_kana") or "")):
        if old: subs.append((old, new))
    for old, new in sorted(subs, key=lambda x: -len(x[0])):
        html = html.replace(old, new)
    html = add_sample_notes(html)
    if getattr(m, "SORA", None):  # 参考デモ（Cafe Sora）のデザイン層
        html = __import__("sora").apply(html, m.G, m.SORA)
    html = __import__("engine").finalize(html, m.G)  # 共通UI：ハンバーガー・固定バーの出入り・横スクロール・マーキー
    html = __import__("backdrop").apply(html, getattr(m, "BACKDROP", None) or getattr(tplm, "BACKDROP", None), m.G)  # ジャンルの背景デザイン
    html = __import__("engine").drop_daily(html)  # 日時依存の項目（空き状況・日替わり・ブログ・日付入り新着）は作らない
    tg = getattr(tplm, "G", {})
    leak_words = [tpl["name"], tpl["phone"], tpl["address"].split("（")[0], tpl.get("area"), tg.get("name_big"), "テスト用の架空店舗", "お手本用の架空店舗", "tel:None", "tel:null"]
    left = [v for v in leak_words if v and len(v) >= 2 and v in html and v not in m.place["name"] and v != m.place.get("area")]
    if left:
        sys.exit("NG お手本の架空店舗の情報が残っています: " + " / ".join(left))
    # 「○万円プランの機能イメージ」は料金・機能の説明。お手本と同じく予約・LINE・SNSの上に必ず残す（2026-12-04：消す処理を廃止）
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(html, encoding="utf-8")
    # place.json に土台のお手本と写真の出典を記録（品質ゲートが使う）
    pj = out / "place.json"
    P = json.loads(pj.read_text(encoding="utf-8"))
    P["template"], P["template_slug"] = m.TEMPLATE, tplm.SLUG
    if getattr(tplm, "IMAGES", None) and not P.get("images_from_template"):
        P["images"] = tplm.IMAGES; P["images_from_template"] = True
    pj.write_text(json.dumps(P, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"built {m.OUT}/index.html ({len(html)//1024}KB)  お手本: {m.TEMPLATE}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] == "list": cmd_list()
    elif a[0] == "new" and len(a) == 4: cmd_new(*a[1:])
    elif a[0] == "build" and len(a) == 2: cmd_build(a[1])
    else: sys.exit(__doc__)
