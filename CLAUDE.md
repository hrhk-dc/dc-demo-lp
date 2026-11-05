# dc-demo-lp（株式会社DC 営業用デモLP）
Netlifyは使わない。使うのは Claude Code / GitHub / Cloudflare Pages / EmDash / 完了報告アプリ。

## 公開の仕組み
- main に push すると Cloudflare Pages（プロジェクト dc-demo-sites）が自動公開する
- 公開URL: https://dc-demo-sites.pages.dev/demo-lp/<訪問日>/<店名slug>/

## デモを追加する手順（Googleマップのリンクから）
1. dc-demo-site スキルでデモを作る（デモだけ。1枚提案シートは不要）
2. demo-lp/<訪問日 YYYY-MM-DD>/<slug>/ に index.html と place.json を置く
3. python3 tools_build_index.py で一覧ページを作り直す（出力先は /home/claude/dc-demo-lp）
4. commit して main に push（公開まで1〜2分。URLが開くか確認）
5. EmDash（my-emdash-site.hrhk.workers.dev/_emdash/admin）の「デモLP <日付>」ページに「店名: URL」を追記して公開
   （日付ページが無ければ作る。slug は demo-lp-YYYY-MM-DD、親ページ demo-lp にリンクを足す）
6. 完了報告アプリ（kanryouhoukoku-kanri.pages.dev）の訪問リストで該当案件を編集し、メモ欄に「デモサイト: URL」を入れて更新
   （報告一覧に同じ案件がある場合も同様）

## 注意
- slug はランダム文字列（推測されにくくする）。noindex・robots 設定済み
- GitHubのAPIはセッションに接続したリポジトリだけ通る。新しいリポジトリは add_repo(access: push) で接続する
