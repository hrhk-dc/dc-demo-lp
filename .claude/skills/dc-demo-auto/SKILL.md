---
name: "dc-demo-auto"
description: "完了報告アプリの訪問リストに保存されたGoogleマップのリンクから、DCのデモサイトを作ってGitHub→Cloudflare Pagesで公開し、アプリにURLを登録する一連の流れ。「デモの依頼を処理して」「自動でデモ作って」の時や定期実行で使う。"
---

# DC デモサイト 自動作成の流れ

使うのは Claude Code / GitHub / Cloudflare Pages / EmDash / 完了報告アプリだけ。**Netlifyは使わない。**

## 全体の仕組み

1. 作業員が完了報告アプリ（https://kanryouhoukoku-kanri.pages.dev/）の翌日訪問リストにGoogleマップのリンクを入れて保存する
2. アプリが `/api/demo-queue` に「デモ作成の依頼」を預ける（案件番号・訪問日・マップURL・店舗名・住所・電話・営業時間・業種・評価・ホームページ）
3. このスキルで依頼を受け取り、デモを作り、GitHub `hrhk-dc/dc-demo-lp` の main に push する
4. Cloudflare Pages（プロジェクト dc-demo-sites）が自動公開する → `https://dc-demo-sites.pages.dev/demo-lp/<訪問日>/<slug>/`
5. `/api/demo-url` にURLを登録する → 訪問リストと完了報告に「デモサイトを開く」が出る（アプリは5分ごとに確認）。依頼は自動で消える
6. EmDash（my-emdash-site.hrhk.workers.dev）の「デモLP」ページは日付フォルダの一覧 https://dc-demo-sites.pages.dev/ にリンクしているので、毎回の編集は不要

## 品質の大原則（必読）

- **デモは必ずジャンル別テンプレート（/templates/ のお手本）を土台にする。** `make_shop.py new` で作ったお手本の全コピーから始め、セクション・写真・機能を削らない。ゼロから簡易版を作らない。詳細・ジャンル対応表は `dc-demo-site` スキルの「制作方式の原則」。
- **情報が薄い店（電話・営業時間・メニュー不明）でも、テンプレートの具体性で作る。** 差し替えるのは店名・地域・ジャンル語・座標だけ。品書き・価格・営業時間・店主紹介・強みはお手本のサンプルを「表示例」と注記して残す。「お店に確認して記入します」だけの空欄ページは禁止。
- 公開前に `sh tools/formats/qa.sh demo-lp/<訪問日>/<slug>` を通す。品質ゲート（お手本比のセクション・画像・本文量）が不合格なら作り直す。簡易フォールバックでは公開しない。

## 公開前チェック3点（違反したら公開しない。2026-12-04 追加）

案件ごとに次の3点を確認し、結果を報告に必ず書く。`check_demo.py` が機械で検査する（NGなら公開不可）。

1. **店名の残存ゼロ**：title・OGP・ヒーロー(h1)・本文・フッター・構造化データの全箇所をこの店の名前に差し替え、お手本の店名（`name_big` や架空ブランド等）・他店の名前が1つも残っていないことを検索で確認する。駅名・地域・「汎用（例：…）」などお手本の語も残さない。
2. **「○万円プランの機能イメージ」の表示を必ず残す**：ネット予約の上に「5万円プランの機能イメージ」、LINEの上とフッターSNSの上に「3万円プランの機能イメージ」。これは料金・機能の説明なのでセクションごと落とさない。実店舗デモでも消さない（以前あった「プランタグを消す処理」は廃止。予約セクションが無い簡易版でも `reserve()` を入れる）。予約不要の店は `reserve(mode="none")`（3万円のタグのみ）。
3. **営業時間・住所・業種・店の特徴をGoogleマップ等の情報から反映**：時刻つきの営業時間を place.json と本文に入れ、店の特徴（strengths / menu）を本文に入れる。どうしても取得できない場合だけ、place.json の `info_unavailable`（hours / strengths に探した範囲と理由）を書き、報告に「取得不可」と明記する（推測で書かない）。

報告の形式：案件ごとに「コミット／URL／変更ファイル／結果1行」＋上の3点（店名の残存ゼロ／プラン機能イメージ表示あり／営業時間と特徴の反映）の結果。

## 準備（毎回）

- `add_repo(owner: "hrhk-dc", repo: "dc-demo-lp", access: "push")` で接続し、`/home/claude/dc-demo-lp` にクローン（既にあれば `git pull`）。リポジトリの `CLAUDE.md` も読む。
- 環境変数 `DC_INTEGRATION_TOKEN`（アプリの合言葉 INTEGRATION_TOKEN と同じ値）が必要。無ければ「環境変数 DC_INTEGRATION_TOKEN が未設定です」と報告して止まる。合言葉はファイル・コミット・チャットに書かない。

## 手順

1. **依頼を受け取る**：`cd /home/claude/dc-demo-lp && python3 tools/queue.py list`。items が空なら終了（1行で報告）。
   - チャットでGoogleマップのリンクを直接渡された場合は、依頼の代わりにそのリンクで進める（訪問日は渡された日、なければ今日。案件番号が分かれば最後に登録する）。
2. **1件ずつデモを作る**（1回の実行で最大5件。残りは次回）
   - `dc-demo-site` スキルの手順1〜5に従う（提案シートは作らない／公開の手順6は下の3でまとめて行う）。
   - **ジャンル別お手本（32種類）を土台に作る**：`python3 tools/formats/make_shop.py list` でジャンルを選び、`make_shop.py new <ジャンル> <visitDate> <slug>` → 設定ファイルの文章・料金をお店の情報に書き換え → `make_shop.py build ...` → `sh tools/formats/qa.sh demo-lp/<visitDate>/<slug>`。お手本一覧 https://dc-demo-sites.pages.dev/templates/
   - 70点の制限はなし。品質はお手本と同じかそれ以上を目指す。
   - 土台のお手本から削らない（原則は上の「品質の大原則」）。店舗情報は依頼の `info` を土台にし、足りない分は `mapsUrl` を WebFetch やブラウザで読んで補う。分からない情報は載せない。
   - 置き場所：`demo-lp/<visitDate>/<店名ローマ字-ランダム4文字>/index.html` と `place.json`
   - 公開前チェック3点（上の節）を通す。機械チェック（品質ゲート含む）が全部OKになるまで直す。見た目チェック（sheet.png を見る）は最大3周。品質ゲートを含む全項目OKにする。お手本の架空店舗の名前・地域・電話・住所は残さない（中身のサンプルは「表示例」として残す）。
   - 閉業・休業の店は作らず `python3 tools/queue.py skip <caseNo>`。既存のホームページがある店は作ったうえで報告に「既存サイトあり」と書く。
3. **公開する**
   - `python3 tools/build_index.py` で一覧ページ（トップと日付ごと）を作り直す。
   - `find tools -name __pycache__ -exec rm -rf {} +` のあと commit（メッセージに案件番号と店名）し、`git fetch origin main && git rebase origin/main` してから main に push。
   - 公開URLが 200 で開き、店名が入っていることを確認する（最大5分、30秒おきに確認）。
4. **アプリに登録する**：`python3 tools/queue.py done <caseNo> <公開URL> <mapsUrl>`。`ok: true` を確認する。
5. **報告する**：案件番号・店名・使ったお手本（ジャンル）・公開URL、作らなかった案件と理由、「既存サイトあり」の店。

## 社内ルール（dc-demo-site と同じ）

- 写真は使わない（SVGのイメージイラスト＋「※イラストはイメージです。ご契約後、お店の写真に差し替えます。」）
- 集客・売上の効果を保証する表現は禁止。口コミ本文は載せず要約する。
- フッターに「このページは株式会社DCが制作したサンプルです」。noindex。
- slug はランダム4文字付き（URL推測で他店のデモを見られないように）。

## 困った時

- push が 403：add_repo を access: push でやり直す。
- 公開URLが5分たっても404：Cloudflare の dc-demo-sites の Deployments を確認するよう報告する（自分で設定は変えない）。
- `queue.py` が 401：合言葉が違う。報告して止まる。