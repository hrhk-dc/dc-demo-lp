# sekai-demo — 世界観型サンプル原本ベースのデモ生成

お手本サンプル（https://dc-demo-templates.pages.dev/miseru-samples/sekai-100000-photo 、
世界観型10万円プラン写真版）のデザイン・フレーム・構成・動きを一切変えず、
文言・写真・住所・電話等のコンテンツだけを差し替えてデモを作る仕組み。

※初版は別デモ経由で型を作ったためサンプルと別物になり監査差し戻し（2026-12-20）。
現行版はサンプル原本HTMLを直接取得してプレースホルダ化したもの。

## 構成

- `sample-original.html` — サンプル原本（2026-12-20に公開URLから取得、1,815,868 bytes）。
  型と生成物の差分保証の基準。手で編集しない。原本が更新されたら再取得して
  `make_template.py` を回し直す（置換回数assertで変化を検知する）。
- `make_template.py` — 原本 → `template.html`。コンテンツ差し替え範囲だけを変更:
  文言・写真・連絡先のプレースホルダ化、DC側要素の除去（生成器・AIチャットボットの
  スクリプト、「標準装備 SEO対策済み」ブロック、「Produced by」リンク、
  動きスクリプトのコメント内プラン表記）、ドロワー再構築JS内の営業時間・電話の
  プレースホルダ化。各置換は出現回数をassertする。
- `template.html` — 生成された型。**手で編集しない**（直す場合は make_template.py）。
- `build.py` — 店JSON → `index.html`。画像は `assets/<業種>/` の webp を
  data URI 埋め込み（公開pushがUTF-8のみのため）。
- `diff_check.py` — 「原本との差分はコンテンツだけ」の機械保証:
  型=原本からの再生成一致／style原本完全一致／script一致（生成器・ボット除く19本、
  置換分除く）／タグ構造一致（除去ブロックと件数可変のメニュー行・序章文字span・
  強み見出し行・住所等の`<br>`を除く）／再生成一致／禁止文字列なし／
  背景写真インラインstyleの `url(&quot;...&quot;)` 閉じ引用符（欠けると
  ERR_INVALID_URL で背景が描画されない。2026-12-20に実欠陥から追加）。
- `shops/<店>.json` — 店ごとの内容JSON（実例: `shops/sorriso.json`）。
- `assets/<業種>/` — 業種別写真素材＋`index.json`（出典・選別基準）。現在ネイルのみ。

## 原本の枠（増減不可。メニュー行数だけ店の件数分）

- 章立て: ヒーロー／I 序章／II 強み3件（写真+見出しのみ、本文なし）／
  III 雰囲気（ピン）／IV メニュー（左写真+行リスト、原本4行）／
  V ギャラリー5枚（カバーフロー）／VI 店舗情報（巨大営業時間+情報表5行+電話+地図枠）／
  VII FAQ3件／VIII 予約（巨大電話+フォーム枠）／フッター。
- お客様の声・数字・写真キャプション等の枠は原本に無い。**作らない**
  （追加すると構成がサンプルと別物になる）。
- 画像スロット: hero（ヒーロー/ドロワー背景/予約章背景で共用）、craft1-3、
  atmosphere、menu_photo、gal1-5（序章背景・帯・FAQ背景・ギャラリー背景・
  フッター背景と原本通りに共用）、メニュー行ごとのホバー写真（menu[].image）。

## 使い方（1件あたり）

1. 店の実情報を公式サイト等で確認し、`shops/sorriso.json` を写して店JSONを書く。
   - `values`: 店名・キャッチ・営業時間・住所・電話・注記等（型のプレースホルダ分）。
   - `prologue_text`（序章本文、1文字ずつspan化される）/ `craft`3件（title_lines）/
     `menu`（件数自由、name/price/image）/ `info`5行 / `faq`3件。
   - 不明なメニュー・価格は具体性を保ち「表示例」と注記する。捏造を実データのように書かない。
   - 旧プラン料金・プラン名、DCの料金表示、AIボット、サンプル店名・ダミー連絡先は入れない。
2. 写真は `assets/<業種>/index.json` から目視選別済み素材を選ぶ。
3. 生成:
   `python3 tools/sekai-demo/build.py tools/sekai-demo/shops/<店>.json demo-lp/<日付>/<slug>`
4. 差分チェック（必須）:
   `python3 tools/sekai-demo/diff_check.py demo-lp/<日付>/<slug>/index.html tools/sekai-demo/shops/<店>.json`
   全てOKであること。ただし機械OK≠完成。目視監査は別担当（お手本と並べて比較、
   スクロール時の動き含む）。自己監査で完成と言わない。
5. 機械チェック: `python3 tools/formats/check_demo.py demo-lp/<日付>/<slug>`
6. `place.json` とメール下書きを作り、自分のファイルだけcommitしてpush、
   本番URLの表示を確認する。

## 素材の足し方（業種別）

- 条件: 商用可（Pexels License等）・高解像度・顔が特定できない・業種の雰囲気に合う。
  **目視選別してから**素材集に入れる（低品質・生活感の強い構図は除外）。
- 取得: `python3 tools/fetch_pexels.py <一時dir> <名前> <PexelsID> <横幅> <縦横比>`
  （webp 300KB以下）。生成された `<一時dir>/img/*.webp` を `assets/<業種>/` へ移す。
- `assets/<業種>/index.json` に file・slot・pexels_id・page・license・note と
  選別基準を記録する。除外候補と理由も残す。

## 注意

- 型の枠数・構成を変えたくなったら、それは「サンプルと全く同じ」ルールの変更。
  勝手に変えず、ユーザー判断を仰ぐ。
- CSS内の未使用クラス名（他型・チャットボット用等）は style 原本完全一致を
  優先して残している。表示・挙動には出ない。
