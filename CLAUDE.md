# dc-demo-lp（株式会社DC 営業用デモLP）
Netlifyは使わない。使うのは Claude Code / GitHub / Cloudflare Pages / EmDash / 完了報告アプリ。

## 公開の仕組み
- main に push すると Cloudflare Pages（プロジェクト dc-demo-sites）が自動公開する（1〜2分）
- 公開URL: https://dc-demo-sites.pages.dev/demo-lp/<訪問日>/<店名slug>/
- 一覧: https://dc-demo-sites.pages.dev/ （日付フォルダごと。EmDashの「デモLP」ページからリンク）

## 自動の流れ
1. 作業員が完了報告アプリの翌日訪問リストにGoogleマップのリンクを保存
2. アプリが /api/demo-queue に依頼を預ける（案件番号・訪問日・マップURL・店舗名・住所・電話・営業時間など）
3. `python3 tools/queue.py list` で依頼を受け取る（環境変数 DC_INTEGRATION_TOKEN が必要）
4. 1件ずつ dc-demo-site スキルの手順1〜6でデモを作る（提案シートは作らない）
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
