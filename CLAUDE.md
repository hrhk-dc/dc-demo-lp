# dc-demo-lp（株式会社DC 営業用デモLP）
Netlifyは使わない。使うのは Claude Code / GitHub / Cloudflare Pages / EmDash / 完了報告アプリ。

## 公開の仕組み
- main に push すると Cloudflare Pages（プロジェクト dc-demo-sites）が自動公開する（1〜2分）
- 公開URL: https://dc-demo-sites.pages.dev/demo-lp/<訪問日>/<店名slug>/
- 一覧: https://dc-demo-sites.pages.dev/ （日付フォルダごと）／全件検索: https://dc-demo-sites.pages.dev/all/ ／機械用データ: /demos.json（build_index.py が自動生成）
- EmDash（my-emdash-site.hrhk.workers.dev、管理画面 /_emdash/admin）：メニュー「デモLP」(/pages/demo-lp) に全件検索と日付ページへのリンク。日付ごとに「デモLP YYYY-MM-DD」(slug demo-lp-YYYY-MM-DD) のページがあり、各ページは一覧URLへのリンクを持つ。一覧は push で自動更新されるので、同じ日付に店が増えてもEmDashの編集は不要。新しい日付が初めて出た時だけ、Chromeの管理画面で日付ページを1枚追加し、「デモLP」に1行足す（公開）

## 自動の流れ
1. 作業員が完了報告アプリの翌日訪問リストにGoogleマップのリンクを保存
2. アプリが /api/demo-queue に依頼を預ける（案件番号・訪問日・マップURL・店舗名・住所・電話・営業時間など）
3. `python3 tools/queue.py list` で依頼を受け取る（環境変数 DC_INTEGRATION_TOKEN が必要）
4. 1件ずつ dc-demo-site スキルの手順でデモを作る（提案シートは作らない。70点の制限なし）
   - ジャンル別お手本（tools/formats/genres、一覧 https://dc-demo-sites.pages.dev/templates/）を土台にする：
     `python3 tools/formats/make_shop.py list` → `new <ジャンル> <訪問日> <slug>` → 文章・料金をお店の情報に書き換え → `build tools/formats/shops/<訪問日>_<slug>.py` → `sh tools/formats/qa.sh demo-lp/<訪問日>/<slug>`
   - 店舗情報は依頼の info を土台にし、足りない分はマップのリンクで補う
   - 置き場所: demo-lp/<訪問日 YYYY-MM-DD>/<slug>/index.html と place.json
5. `python3 tools/build_index.py` で一覧ページを作り直す
6. commit して main に push → 公開URLが開くまで確認（200 と店名を確認）
7. `python3 tools/queue.py done <案件番号> <公開URL> <マップURL>` で登録
   → 訪問リスト・完了報告に「デモサイトを開く」が出る（アプリは5分ごとに確認）
8. 閉業・休業などで作らない時は `python3 tools/queue.py skip <案件番号>`

## 注意
- slug は店名ローマ字＋ランダム4文字（推測されにくくする）。noindex・robots 設定済み
- GitHubのAPIはセッションに接続したリポジトリだけ通る。add_repo(owner: hrhk-dc, repo: dc-demo-lp, access: push) で接続する
- 合言葉はリポジトリやコミットに書かない

## GitHub Actions 上で動く場合
GitHub Actions 上で動く場合は、add_repo は不要（リポジトリはチェックアウト済み）。DC_INTEGRATION_TOKEN、CF_API_TOKEN、CF_ACCOUNT_ID は環境変数で渡される。
push で起動した場合は queue/ の依頼ファイルを処理し、終わったものは queue/done/ へ移動する。
