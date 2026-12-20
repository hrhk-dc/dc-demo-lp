# sekai-demo — 世界観型10万円プラン写真版デモ生成の仕組み

サンプル（dc-demo-templates `miseru-samples/sekai-100000-photo.html`、世界観型10万円プラン写真版）
のデザイン・フレーム・動き・スクロールアニメーションを完全同一に保ち、
店の内容（文言・写真・住所・営業時間・メニュー等）だけを差し替えてデモを作る仕組み。
毎回HTMLを読み解いて書き換えず、店JSONを書いて生成する。

## 構成

- `template.html` — サンプルの文言・写真を `{{プレースホルダ}}` 化した型。
  CSS/JS/レイアウト/セクション構成はサンプルと同一。**手で編集しない**
  （型を直す場合はサンプル側の変更として扱い、差分監査をやり直す）。
  ※初版は、写真版サンプルから制作・監査済みのNAILS ONデモ
  （demo-lp/2026-12-20/nailson-kokubunji-x7k2）からコンテンツを抜いて作成。
  サンプル原本ファイルは1.8MBでGitHubコネクタ経由では取得できなかったため。
- `build.py` — 店JSON → `index.html` 生成。画像はdata URI埋め込み
  （公開pushがUTF-8のみのため）。
- `diff_check.py` — 生成物と型の差分がコンテンツ部分だけか機械確認（監査用）。
- `shops/<店>.json` — 店ごとの内容JSON（実例: `shops/sorriso.json`）。
- `assets/<業種>/` — 業種別写真素材＋`index.json`（出典・選別基準）。
  現在ネイル業種のみ整備済み。他業種は同じ形式でフォルダを足す。

## 使い方（1件あたり）

1. 店の実情報を公式サイト等で確認し、`shops/sorriso.json` を写して店JSONを書く。
   - `values`: 店名・ヒーロー文言・営業時間表示・住所・地図クエリ等。
     `open_mins`/`close_mins` は営業中表示JS用の分換算（例 10:00→600）。
   - `menu`6件 / `craft`3件 / `figs`5件 / `photo`4件 / `voice`3件 /
     `faq`6件 / `info`8行 は型の枠数に合わせる（増減は型変更になるので不可）。
   - 不明なメニュー・価格は具体性を保ち「表示例」と注記する。捏造を実データのように書かない。
   - 旧プラン料金・プラン名、DCの料金表示、AIボット、サンプル店名・ダミー連絡先は入れない。
2. 写真は `assets/<業種>/index.json` から選び、店JSONの `images` に
   スロット名→相対パスで指定する（枠・枚数は型通り18スロット、ogとhero_wideは同一可）。
   素材が足りない場合は下記「素材の足し方」で先に素材集へ入れてから使う。
3. 生成:
   `python3 tools/sekai-demo/build.py tools/sekai-demo/shops/<店>.json demo-lp/<日付>/<slug>`
4. 差分監査（必須）:
   `python3 tools/sekai-demo/diff_check.py demo-lp/<日付>/<slug>/index.html tools/sekai-demo/shops/<店>.json`
   style完全一致／script一致／タグ構造一致／再生成一致／禁止文字列なし、が全てOKであること。
5. 機械チェック: `sh tools/formats/qa.sh demo-lp/<日付>/<slug>`（/tmpに空きが必要）。
6. `place.json`（既存デモ形式。kataに型と理由、写真出典を記録）とメール下書きを作り、
   自分のファイルだけcommitしてpush、本番URLの表示を確認する。
   監査（目視含む）は別担当。自己監査で完成と言わない。

## 素材の足し方（業種別）

- 条件: 商用可（Pexels License等、ライセンス明記）・高解像度・顔が特定できない・
  業種の雰囲気に合う。**目視選別してから**素材集に入れる（低品質・生活感の強い構図は除外）。
- 取得: `python3 tools/fetch_pexels.py <一時dir> <名前> <PexelsID> <横幅> <縦横比>`
  （ヒーロー1600px幅 8:5／スマホ用900px幅 3:4／その他900px幅 4:5、webp 300KB以下）。
  生成された `<一時dir>/img/*.webp` を `assets/<業種>/` へ移す。
- `assets/<業種>/index.json` に file・slot・pexels_id・page・license・note と
  選別基準（selection_criteria）を記録する。除外した候補と理由も残すと次回の選別が速い。
- 他業種を始める時は `assets/<業種>/index.json` を同じ形式で作り、
  その業種の枠（ヒーロー2・スライド2・メニュー6・こだわり3・写真4）に合う素材を揃える。

## 注意

- 型の枠数・構成を変えたくなったら、それは「サンプルと全く同じ」ルールの変更になる。
  勝手に変えず、ユーザー判断を仰ぐ。
- 文言内の `<span class="nb">…</span>` と `<br>` は改行位置の調整用（コンテンツ側）で、
  差分チェックでは数えない。それ以外のタグを文言に入れない。
