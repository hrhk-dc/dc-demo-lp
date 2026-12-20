# 10万円プラン サンプル プレースホルダ化テンプレート

10万円プラン サンプル一覧（https://dc-demo-templates.pages.dev/miseru-samples/100000）の
5型をプレースホルダ化したもの。**デザイン・フレーム・作り・動き・スクロール
アニメーションはサンプルと全く同じで、文言・写真等のコンテンツだけを差し替えて**
店のデモサイトを作るための道具。

| 型 | フォルダ | 元サンプル |
|---|---|---|
| 世界観 | `sekai/` | `miseru-samples/sekai-100000-photo.html` |
| コーポレート | `corp/` | `miseru-samples/corp-100000-photo.html` |
| LP | `lp/` | `miseru-samples/lp-100000-photo.html` |
| 和モダン | `wa/` | `miseru-samples/wa-100000-photo.html` |
| ポップ・EC | `pop/` | `miseru-samples/pop-100000-photo.html` |

元データは GitHub `hrhk-dc/dc-demo-templates` の `miseru-samples/<型>-100000-photo.html`。

## 使い方

### 1. 型を選ぶ

店に一番合う型を1つ選ぶ（世界観 / コーポレート / LP / 和モダン / ポップ・EC）。
迷ったらサンプル一覧で見比べる。

### 2. content.json を作る

```bash
cd tools/sample-placeholders
cp sekai/content.example.json content.json   # 型名は選んだ型に合わせる
```

`content.example.json` にはサンプルの初期値が全フィールド分入っている。
これを店の内容に書き換える。どのキーが何かは同じフォルダの `fields.json`
（キー / 意味・場所 / 初期値 / 出現箇所）で確認する。

書き換えの要点:

- まず意味の分かるキーから: `page_title`、`shop_name`、`shop_initial`（ロゴ頭文字）、
  `category`、`catch_copy`（型により `catch_copy_line1/2`）、`phone`、`phone_href`
  （`tel:`＋ハイフンなし番号）、`address`、`access_note`、`hours` / `hours_compact`、
  `closed_day`、`hero_image`、`image_02`〜`image_11`。
  同じ文言・同じ写真URLは1つのキーにまとまっているので、1か所直せば全出現箇所が変わる。
- 次に `text_###`: 初期値と出現箇所を見て書き換える。見出し・メニュー名・料金・
  FAQ・紹介文など。**初期値のまま残すとサンプルのダミー文言がそのまま出る**ので、
  全件目を通すこと。特に初期値に「ひだまり」「サンプル」「ダミー」「0120」
  「10:00」を含むものは必ず書き換える。
- `char_###`: 1文字ずつ分割表示される文言（縦書き・出現アニメーション用）。
  並び順に1文字ずつ書き換える。文字数はサンプルと同じにするのが安全
  （余る場合は空文字 `""` にできるが、レイアウトが崩れることがある）。
- 写真は `hero_image` と `image_02`〜`image_11` の計11枚。業種に合う高品質な写真
  （`../photo-library/` 参照）のURLに差し替える。URL中の `&` は `&amp;` と書く。
- 値はHTMLにそのまま挿入される。改行したい所は `<br>` と書く。
  `phone` / `hours` / `closed_day` は script 内のドロワーメニューにも使われるため、
  引用符（`'` `"`）を含めないこと。

### 3. 流し込む

```bash
python3 apply.py sekai content.json -o out/index.html
```

- 未置換プレースホルダ（content.jsonに無いキー）と未知キー（綴り間違い）は
  エラーになり、出力されない。エラーに出たキーを直して再実行する。
- 生成された `index.html` がそのままデモサイト（1ファイル完結）。

### 4. チェック

- ブラウザで開いて目視確認する（スクロール時の動き・アニメーションも含む）。
- サンプルのダミーが残っていないか検索する:
  `ひだまり` / `サンプル市` / `0120` / `ダミー` / `pexels`（写真を差し替えた場合）。
- 電話リンク（`phone_href`）・住所・営業時間・定休日が店の実情報と合っているか。
- デザイン・動きは変えない。文言が長すぎて崩れる場合は、デザインではなく
  文言の長さをサンプルに寄せて直す。

## ファイル構成

```
tools/sample-placeholders/
  README.md               このファイル
  apply.py                content.json を流し込んで index.html を生成
  make_placeholders.py    サンプルHTMLからプレースホルダ版を再生成
  <型>/
    template.html         プレースホルダ化済みサンプル ({{キー}} 形式)
    fields.json           差し替え項目一覧 (キー / 意味・場所 / 初期値 / 出現箇所)
    content.example.json  初期値入りJSON (コピーして書き換える)
```

## プレースホルダ化の範囲

- 対象: 表示文言（テキストノード）、`<title>`、alt / aria-label / title /
  placeholder 属性、meta description・OGP等のcontent、画像URL
  （img src・インラインstyleの背景URL・data属性内の画像URL）、
  data-name / data-tags、`tel:` / `mailto:` / 店固有の外部リンク。
- 対象外（サンプルと完全同一）: script / style の中身、class / id、
  onclick等のハンドラ、アンカー（`#...`）、`javascript:void(0)`、フォント、
  MISERU+への制作クレジットリンク。
  例外として、script内のドロワーメニュー生成文字列に直書きされた
  電話番号・営業時間・定休日だけは店固有情報のためプレースホルダ化してある
  （ロジック・動きは不変）。
- 同じ文言は原則同じキー。ただし1文字分割表示は出現ごとに `char_###`。
- 短い複合行（フッター・アクセス行など）の中の店名・住所・電話・営業時間は
  部分置換してあり、`shop_name` 等を直せばその行にも反映される。

## サンプルが更新されたら（再生成）

```bash
python3 make_placeholders.py <新しいサンプルHTMLのパス> <型名>
# 例: python3 make_placeholders.py sekai-100000-photo.html sekai
```

`<型名>/` の template.html / fields.json / content.example.json が再生成される。
再生成後は往復検証を必ず行う:

```bash
python3 apply.py <型名> <型名>/content.example.json -o /tmp/index.html
cmp <サンプルHTML> /tmp/index.html   # 差分なし (バイト完全一致) が正しい状態
```

初期値での生成結果が元サンプルとバイト完全一致することが、
「デザイン・動きを変えていない」ことの検証になる。

## 検証済み状態（2026-12-20）

5型すべて、content.example.json（初期値）で生成したHTMLが元サンプルと
バイト完全一致することを確認済み。

| 型 | フィールド数 | プレースホルダ出現箇所 | 往復検証 |
|---|---|---|---|
| sekai（世界観） | 250 | 472 | 一致 |
| corp（コーポレート） | 186 | 402 | 一致 |
| lp（LP） | 136 | 205 | 一致 |
| wa（和モダン） | 217 | 436 | 一致 |
| pop（ポップ・EC） | 200 | 839 | 一致 |

各型とも写真は11枚（hero_image + image_02〜image_11）。
