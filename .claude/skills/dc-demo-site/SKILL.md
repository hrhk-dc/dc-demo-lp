---
name: "dc-demo-site"
description: "株式会社DCの営業用デモサイト（ジャンル別お手本をもとにしたHPサンプル）を作り、GitHub→Cloudflare Pagesで公開して営業報告まで出す。Googleマップのリンクだけが送られてきた時、または「このお店のデモ作って」「訪問用のサンプルHP」と頼まれた時に使う。"
---

# DC デモサイト自動生成

Googleマップのリンク1本から、次の3つを出力する。

1. `demo-lp/<訪問日>/<slug>/index.html` … スマホで見せるデモサイト（**点数の上限なし。お客さんが「買いたい」と思える品質**。ジャンル別お手本33種類を土台に作る。お手本は人気店サイトの型入り・12項目・ジャンル別背景（2026-12刷新）。一覧 https://dc-demo-sites.pages.dev/templates/ ）
2. `demo-lp/<訪問日>/<slug>/place.json` … 取得した店舗情報（根拠データ）
3. 営業担当への報告（公開URL、訪問前チェック、トークメモ、未確認事項）

置き場所は GitHub `hrhk-dc/dc-demo-lp`（`/home/claude/dc-demo-lp` にクローン）。訪問日が分からなければ今日の日付。完了報告アプリの訪問リストからの依頼をまとめて処理する時は `dc-demo-auto` スキルの流れを使う。

**提案シート（proposal.html）は作らない**（2026-11-02 方針変更。デモサイトだけでよい）。頼まれた時だけ `references/proposal-sheet.md` で作る。
**Netlifyは使わない**（2026-11-05 方針変更。公開は GitHub → Cloudflare Pages）。
**70点の制限はなし**（2026-11-08 方針変更。リポジトリ `tools/formats/` のジャンル別お手本から作る）。
**写真禁止はやめた**（2026-11-22 方針変更）。トップ（ファーストビュー）は **画像生成AIで作った高品質な画像**（Gemini→Cloudflare Workers AIなどClaudeから使える画像生成AI→どちらもダメな時だけフリー写真。2026-12-03 DCの方針）、ほかは商用利用できるフリー写真を使う（下の「画像のルール」）。`references/features.md`・`site-spec.md`・`design/common.md` にある「写真は使わない」「SVGイラストだけ」の記述は古いので従わない。
**フッターにSNSロゴを並べる**（2026-11-22 追加）。

食べログ・ホットペッパー・Instagram のリンクや営業メモが一緒に渡されたら補足情報として使う。

## 公開前チェック3点と日時依存の項目（2026-12-04 追加・dc-demo-auto と同一ルール）

詳細は `dc-demo-auto` スキルの同名の節。デモを作る時は必ず守り、`check_demo.py` が機械で検査する（NGなら公開しない）。

1. **店名の全面差し替えと残存ゼロ**：title・OGP・ヒーロー(h1)・本文・フッター・構造化データの全箇所を店の名前にし、お手本の店名・駅名・地域語（「汎用（例：…）」等）・他店の名前が残っていないことを検索で確認する。
2. **料金・プラン表示を入れない（2026-12-18 ユーザー指示。旧「機能イメージ表示を残す」は廃止）**：デモ内に「○万円プラン」「○万円プランの機能イメージ」「この見本の内容（○万円プラン）」「全プラン共通の標準項目」「PRO PLAN」「保守 月○円」など、DCの料金・プラン・機能の有料／無料の区分を示す表示を**1つも入れない**。予約・LINE・SNS連携のセクション自体は残してよいが、上にプランのタグを付けない。フッター最下部にも料金を書かない。店のメニュー料金（お店の情報）は対象外で残す。`check_demo.py`（plan_checks）が検出したら公開しない。生成処理・お手本（genres/・templates/）にもこの表示を置かない。
3. **営業時間・住所・業種・店の特徴をGoogleマップ等の情報から反映**し、特徴を本文に入れる。取得できない項目だけ place.json の `info_unavailable`（hours / strengths に探した範囲と理由）に記録し、報告に「取得不可」と明記する（推測で書かない）。
4. **日時依存の項目は作らない・消す**：ブログ／日付入りの新着・お知らせ／今日の空き予定・本日の空席／今日・明日の予定（空き状況表）／日替わりメニュー／直近日付のイベント告知／カレンダー（今月の店休日・営業日カレンダー等）。定休日は文章で残す。`engine.drop_daily()` が自動で消す。**お手本（genres/*.py・sora_conf.py・templates/）自体にも置かない**。
5. 報告：案件ごとに「コミット／URL／変更ファイル／結果1行」＋3点の結果＋削除した日時依存項目の種類。

### 店舗情報の調査手順と書き戻し（dc-demo-auto と同一ルール・2026-12-04 追加）

dc-demo-auto の依頼経由で作る時は、`dc-demo-auto` の「店舗情報の調査手順（共通）」の順序で調べる：①マップリンクから店名・住所を確定 → ②店名でウェブ検索し公式サイト・食べログ等の店舗ページ・OSM登録情報を当たる → ③**Google API（Places等）は使わない**・マップのページ単独にも依存しない → ④分からない項目は推測で埋めず空欄（`info_unavailable`、書き戻しには送らない）。登録（`queue.py done`）が成功した後に、確認できた項目だけを `POST /api/demo-store-info`（`caseNo`・`token`・`fields`{hours, regularHoliday, address, features の4項目だけ。電話番号は調査も書き戻しもしない}・`sourceUrl`）でアプリへ書き戻す。特に必要なのは営業時間とその店の正しい住所：住所は番地まで確定し、マップリンクが指す店と同一店舗と確認できたものだけを `addressVerified: true` を付けて送り、確認できない住所・番地未確定の住所は送らない（詳細は dc-demo-auto）。失敗してもデモの成功は取り消さず、報告に残す。

### 業種ミスマッチの禁止（dc-demo-auto と同一ルール・2026-12-04 追加）

- お手本は、その店の業種に当てはまるものがある場合だけ使う。「その他」や当てはまるお手本が無い業種で、汎用お手本（other-hanyou、中身はクリーニング）を流用しない。その店の業種に合わせたオリジナル構成で作る。
- 公開前チェックに「業種一致チェック」を加える：お手本固有の名詞・サービス・料金項目が店の業種と一致しているか確認し、他業種の語（例：自転車店のデモに「仕上がり日」「シミぬき」「集荷」「ワイシャツ料金」）が残っていたら公開不可。

### 画像の業種一致（dc-demo-auto と同一ルール・2026-12-04 追加）

- 使う画像はすべて、その店の業種と本文の内容に紐づいた被写体にする。トップ（ヒーロー）画像は、その業種の店だと一目で分かる被写体（自転車店なら自転車そのもの・自転車が並ぶ店内・修理作業）。「業種の小物が少し写っているだけ」の写真は不可（例：自転車が壁の装飾のカフェ内装を自転車店のトップに使った事故）。
- 他のデモやお手本から画像を流用する時は、流用前に画像そのもの、または出典ページの説明で被写体を確認する（ファイル名・altだけで判断しない）。
- 公開前チェックに「画像一致チェック」を加える：ヒーロー画像とギャラリー画像の被写体が業種と一致しているか。合っていなければ差し替えるまで公開しない。お手本側の画像も、お手本の業種と被写体が一致していること。

## 制作方式の原則（最優先・2026-12 改訂）

**デモは必ず、ジャンル別テンプレート（https://dc-demo-sites.pages.dev/templates/ ＝リポジトリ `templates/<スラッグ>/`）を土台にして作る。** ゼロから簡易版・骨組みページを書くことを禁止する。

1. 最初に `python3 tools/formats/make_shop.py list` と /templates/ の一覧を確認し、下の対応表でジャンルを決める。
2. `make_shop.py new <ジャンル> <訪問日> <slug>` が作る shop ファイルは **お手本の全コピー**。そのHTML構造・全セクション・デザイン・JS機能・写真の枚数と配置を **そのまま使い、削らない**。
3. 差し替えてよいのは **店舗固有の情報だけ**：店名・地域・ジャンル語・座標／マップリンク・分かっている住所／電話／営業時間。shop ファイル末尾の「店舗固有の差し替え」ブロック（`G.update` と `SUBS`）だけを書く。
4. メニュー名・価格・営業時間・店主紹介・強みなどの具体的な中身は、**実データが無い項目はジャンルに合ったお手本のサンプル内容で埋め、「表示例」と注記する**（build が各セクションに「※…は、ジャンルに合わせた表示例です」を自動で付ける）。**「お店に確認して記入します」だけの空欄セクションを作らない。** 情報が薄い店でも、テンプレートの具体性（メニュー・価格・写真・店主紹介・強み・アクセスまで）で作る。
5. 写真はお手本と同じ枚数・同じ配置（build がお手本の `img/` をコピーし、メニュー写真のURLもお手本のまま）。ジャンルに合う画像を使う。
6. **品質ゲート**：`sh tools/formats/qa.sh demo-lp/<訪問日>/<slug>` の `check_demo.py` が、土台のお手本と比べてセクション（全ID必須）・画像枚数（80%以上）・本文量（80%以上）・機能のJS量（70%以上）・FAQ数（80%以上）・空欄文言の多さを判定する。**不合格なら公開せず作り直す。汎用の簡易フォールバックで公開しない。** 実データが取れなくても、止まる理由にはならない（表示例で作る）。

## 型の選び方（2026-12-20 ユーザー指示・最新）

- 型は **LPも含めた全ての型（世界観・和モダン・コーポレート・ポップ・EC・LP）** から、その店に一番合うものをチョイスして作る。LP型を除外しない。
- 土台は常に **10万円プラン（プロ）のデザイン** を元にする（型お手本は `templates/types/<型>/plan-10man/`、ジャンルお手本は `templates/<ジャンル>/plan-10man/`）。
- 選んだ型と理由は place.json の `kata`（name／label／reason）に記録し、報告にも明記する。
- 経緯：2026-12-19 17:52の「LP以外から選ぶ」ルールは、2026-12-20のユーザー指示で上書き・廃止。既に完成したデモはこの変更だけでは作り直さない（作り直し指示があったものだけ）。
- デモ内に料金・プラン表示（○万円プラン等）や旧プランの料金・プラン名は入れない（公開前チェック2のとおり。土台が10万円プランでも表示はしない）。

### ジャンル対応表（make_shop のジャンル名 → /templates/ のお手本）

| 業種 | ジャンル名 | 内容 | お手本 |
| --- | --- | --- | --- |
| その他 | hanyou | クリーニング店など業種が合う場合のみ（合わない業種には使わない） | /templates/other-hanyou/ |
| アパレル | select | セレクト・婦人服 | /templates/apparel-select/ |
| アパレル | furugi | 古着 | /templates/apparel-furugi/ |
| アパレル | gofuku | 呉服・着物 | /templates/apparel-gofuku/ |
| アパレル | kutsu | 靴・バッグ・小物 | /templates/apparel-kutsu/ |
| 不動産 | chintai | 賃貸仲介 | /templates/fudosan-chintai/ |
| 不動産 | baibai | 売買・買取 | /templates/fudosan-baibai/ |
| 建築・土木 | koumuten | 工務店・注文住宅・リフォーム | /templates/build-koumuten/ |
| 建築・土木 | tosou | 外壁・屋根塗装 | /templates/build-tosou/ |
| 建築・土木 | setsubi | 水道・電気・設備 | /templates/build-setsubi/ |
| 建築・土木 | gaikou | 外構・造園 | /templates/build-gaikou/ |
| 建築・土木 | kaitai | 土木・解体 | /templates/build-kaitai/ |
| 教室・スクール | juku | 学習塾（個別指導・小中高） | /templates/school-juku/ |
| 整体・整骨院 | seikotsu | 整骨院・接骨院 | /templates/seitai-seikotsu/ |
| 整体・整骨院 | seitai | 整体・カイロ | /templates/seitai-seitai/ |
| 整体・整骨院 | shinkyu | 鍼灸 | /templates/seitai-shinkyu/ |
| 整体・整骨院 | relax | リラクゼーション | /templates/seitai-relax/ |
| 美容院 | beauty | 美容室（ヘア） | /templates/beauty-hair/ |
| 美容院 | barber | 理容室・バーバー | /templates/beauty-barber/ |
| 美容院 | nail | ネイル・まつげ | /templates/beauty-nail/ |
| 美容院 | esthe | エステ・脱毛 | /templates/beauty-esthe/ |
| 飲食店 | sushi | 寿司・割烹 | /templates/food-sushi/ |
| 飲食店 | yakitori | 焼き鳥・やきとん | /templates/food-yakitori/ |
| 飲食店 | ramen | ラーメン・中華そば | /templates/food-ramen/ |
| 飲食店 | izakaya | 居酒屋・大衆酒場 | /templates/food-izakaya/ |
| 飲食店 | cafe | カフェ・喫茶 | /templates/food-cafe/ |
| 飲食店 | yakiniku | 焼肉・ホルモン | /templates/food-yakiniku/ |
| 飲食店 | soba | そば・うどん | /templates/food-soba/ |
| 飲食店 | bakery | パン・洋菓子・和菓子 | /templates/food-bakery/ |
| 飲食店 | bistro | イタリアン・フレンチ・ビストロ | /templates/food-bistro/ |
| 飲食店 | chuka | 中華・餃子 | /templates/food-chuka/ |
| 飲食店 | teishoku | 定食・食堂・とんかつ・洋食 | /templates/food-teishoku/ |
| 飲食店 | snack | バー・スナック | /templates/food-snack/ |

どれにも当てはまらなければ、**汎用お手本（hanyou＝クリーニング）は流用せず**、その店の業種に合わせたオリジナル構成で作る（下の「業種ミスマッチの禁止」）。迷ったら /templates/ を開いて比べる。

## リンクだけ届いた時の進め方

Googleマップのリンクが1本だけ送られてきたら、それが依頼のすべて。**確認待ちで止まらず、手順1〜8を最後まで通す。**（聞きたいことがあれば質問は出してよいが、返事を待たずに進める）
最初に一言「〇〇（店名）のデモを作ります」と伝えてタスクリストを作り、終わったら手順8の報告と公開URLだけを返す。

- 途中で止めてよいのは2つだけ：店が閉業・休業している（`business_status` が OPERATIONAL 以外）／GitHubに push できない（add_repo で接続できない）。後者の場合も、デモの作成とチェックは先に終えておき、状況を報告して待つ。
- 既にWebサイトがある店は、作成は続けたうえで報告の先頭に「既存サイトあり」と書く。
- スクショ確認は最大3周。
- トップ画像が作れない・間に合わない時も止まらない。商用利用OKのフリー写真（なるべくUnsplash、ダメならPexels）でトップを作り、報告に「トップ画像：フリー写真（生成できず：理由）」と一言書く。

## 絶対に守る社内ルール

- **お店の実物ではない画像には必ず注記する**。画像（または画像のまとまり）の直下に「※写真はイメージです。ご契約後、お店の写真に差し替えます。」と書く。
- **使ってはいけない画像**：Googleマップ・食べログ・Instagram等にあるお店や他店の写真、ライセンスが不明な画像、商用利用不可の画像、実在する他店の看板・ロゴ・店名が写った画像、顔がはっきり分かる人物の写真。
- `<meta name="robots" content="noindex,nofollow">` を必ず入れる（実在店のサンプルが検索に出て、お店の公式サイトと間違われないようにする）。
- **集客・売上・施術の効果を保証する表現は禁止**（「必ず」「確実に」「治ります」「売上アップ保証」「お客様が増えます」等）。料金の計算機（概算・初期費用など）は「目安」「表示例」と書き、実際の金額はお店が決めることを明記する。
- 店名を一番目立たせる。電話番号はタップで発信できるようにする。
- フッターに「このページは株式会社DCが制作したサンプルです」と明記する。
- 口コミ本文はそのまま載せない。「評判のポイント」として自分の言葉で要約する。
- 分からない情報は、`place.json` では `null`（推測で事実として書かない）。サイト上は **お手本のサンプル内容を「表示例」と明記して載せる**（上の「制作方式の原則」）。実在店の事実として断定しない（住所・電話・実績・店主名は未取得なら載せない／肩書きだけ）。
- 金額はすべて税込で書く。料金は `references/pricing.md`。会社の料金が変わっている可能性があるので、`dc-hp-business-policy` スキルや社内文書が使える環境ではそちらを優先する。

## 手順

タスクリストを作り、次の順で進める。

### 1. 店舗情報を取る → `place.json`

スキーマは `references/place-schema.md`。

- **A：APIキーがある場合**（※dc-demo-auto の依頼経由の調査では使わない。上の「店舗情報の調査手順と書き戻し」が優先）：環境変数 `GOOGLE_MAPS_API_KEY` があれば
  `python3 scripts/fetch_place.py "<マップのURL>" --out <置き場所>/place.json`
- **B：APIキーがない場合**：完了報告アプリの依頼に入っている店舗情報（`info`）を土台にし、WebFetch や使えるブラウザでリンクを開いてページのテキストを読み、`place.json` を手で作る。店名・住所・電話・営業時間・定休日・カテゴリ・評価・口コミ件数・口コミの傾向・Webサイト有無を拾う。
- 追加リンク（食べログ等）があれば、メニュー・価格帯・こだわりを補う。どの情報がどこから来たかを `sources` に残す。
- 営業時間は `{"day":"月","text":"11:30〜14:00, 17:00〜22:00"}`（休みは `"定休日"`）の形にする。営業中バッジ・営業時間の表・予約の時間がこれで動く（店休日カレンダーは作らない。定休日は「毎週○曜日 定休」と文章で書く）。
- `slug` は店名のローマ字＋ランダム4文字（例 `soba-yuzuki-k3f9`）。URL推測で他店のデモを見られないようにするため。
- 既にWebサイトがある店（`website` が埋まる）は、そのことを営業報告の先頭で知らせる（対象外の可能性）。

### 1.5 画像を用意する（画像のルール）

**A. トップ（ファーストビュー）＝画像生成AIで作る**（2026-12-03 DCの方針）
- 目的は「思わずこの店に行きたくなる」高品質な1枚。看板メニューや店の空気を主役に、シズル感（湯気・照り・光）と奥行きのある構図にする。
- **作業の最初に、ほかの手順と並行して作り始める。** 画像を待ってほかの作業を止めない。サイトは仮のトップ写真で先に作り、できた画像をすぐ差し替えられるようにしておく。デモはサクッと仕上げるのが優先。
- 使う順番（上がダメな時や時間がかかりすぎる時だけ次へ）：
  1. DCのパソコンのChrome（Claude in Chrome）がつながっている時は、Gemini（gemini.google.com）で作る。手順はスキル `gemini-image-making`。
  2. Chromeが使えない時は、Claudeから使える画像生成AIで作る。まずCloudflare Workers AI（無料枠。下の決まり）、キーが無い時はその時つながっている画像生成AI（Canva・Figma・Picsartなど。ファイルとして取り込めるものだけ）。
  3. どちらもできない時だけ、商用利用可のフリー写真（B）。
- 1つの手段で長く粘らない。課金・プラン変更はしない。
- 以下はCloudflare Workers AIを使う時の決まり。
- **無料枠の範囲だけで使う。** モデルは `@cf/black-forest-labs/flux-1-schnell`（Apache 2.0で商用利用可）、`steps` は 4、1店につき **生成は1枚だけ**（1024×1024。横長・縦長は同じ1枚を `object-fit:cover` と `object-position` で切り出す）。1枚およそ60ニューロン、無料枠は1日1万ニューロン（毎朝9時・日本時間にリセット）なので1日約150枚が目安。作り直しは1店1回まで。
- 呼び出し：環境変数 `CF_ACCOUNT_ID` と `CF_API_TOKEN`（Workers AI の権限だけ付けたトークン）がある時に
  `POST https://api.cloudflare.com/client/v4/accounts/$CF_ACCOUNT_ID/ai/run/@cf/black-forest-labs/flux-1-schnell`、本文 `{"prompt": "…", "steps": 4}`、返り値 `result.image`（base64のJPEG）をデコードして保存する。
- **有料に進まない**：Cloudflare の Workers Paid プランには入らない・切り替えない。無料枠を超えると API がエラー（429 や「daily free allocation」系のメッセージ）を返すので、その時はその日の残りの店すべてを次の手段に切り替え、何度もやり直さない。キーが無い・通信できない時も次の手段に切り替える。
- 生成画像も「※写真はイメージです。」の注記対象。使ったことを `place.json` の `images` に `{"use":"トップ","source":"Cloudflare Workers AI (FLUX.1 schnell)","license":"Apache-2.0（AI生成）"}` で残す。
- プロンプトは英語で書く（その方が精度が高い）。型：「Hero photo for the website of a 〔業種 in English〕 in 〔地名〕, Japan. Main subject: 〔看板メニュー／仕事道具〕. 〔時間帯・光〕, 〔雰囲気〕. Professional advertising photography, shallow depth of field, warm tones. No text, no logos, no signage, no recognizable faces.」
- 生成した画像に文字・看板・崩れた手や顔が出ていたら1回だけ作り直し、それでもダメなら次の手段に切り替える。
- 画像には文字を入れない（店名はHTMLの文字で重ねる。読みやすさのため画像の上に半透明の暗いグラデーションを敷く）。
- 保存先：`demo-lp/<訪問日>/<slug>/img/hero-wide.webp`・`hero-tall.webp`（横幅1600px／900px、WebP、各300KB以下）。`<picture>` でスマホは縦長を出す。LCPのため `loading="lazy"` は付けず `fetchpriority="high"`。

**B. トップ以外（メニュー・こだわり・店内など）＝商用利用OKのフリー写真**
- 使ってよい配布元：Unsplash・Pexels・Pixabay（いずれも商用利用可・クレジット不要。ただし配布元のライセンスページの条件をその都度守る）。ぱくたそ・写真ACは利用規約を確認できた時だけ。
- WebSearch／WebFetch で業種とLPの色・雰囲気に合う写真を探す（暖色の居酒屋なら暖色の夜の写真、白基調のカフェなら明るい自然光の写真、と全体のトーンをそろえる）。
- シェルからは外部サイトに接続できないことが多いので、ダウンロードできない時は配布元の画像URL（例 `images.unsplash.com/...?w=900&auto=format`）を直接 `<img>` で使う。
- 使った写真は `place.json` の `images` に `{"use":"メニュー","url":…,"source":"Unsplash","page":写真ページURL,"license":"Unsplash License"}` で残す。
- すべての `<img>` に `alt`・`width`・`height`、トップ以外は `loading="lazy"`。
- 写真が見つからない場所は、従来のSVGイラストのままでよい（注記は「※イラストはイメージです」）。

**C. フッターのSNSロゴ**
- フッターに Instagram・LINE・X・Facebook・TikTok・YouTube・Googleマップ のロゴを横並びにし、見出しは「SNSとの連携イメージ」、下に「ご契約後、お店のアカウントとつなげます（リンクはサンプルのため無効）」と書く。
- ロゴは simple-icons（CC0、`npm i simple-icons`）のSVGをインラインで使い、各社の公式色か店のテーマ色の単色にする。形・比率は変えない。
- お店が実際にSNSを持っていて分かった時（補足リンク等）は、そのアイコンだけ実際のURLにつないでよい。
- 各アイコンに `aria-label`（例「Instagram（連携イメージ）」）。

### 2. ジャンル（お手本）を選ぶ

`cd /home/claude/dc-demo-lp && python3 tools/formats/make_shop.py list` で一覧を出し、Googleのカテゴリとメニューから一番近いお手本を1つ選ぶ。迷ったらお手本のページ（一覧に出るURL）を開いて比べる。どれにも当てはまらなければ `hanyou`（汎用）。報告に「お手本：〇〇」と書く。

| 業種 | お手本（ジャンル名） |
| --- | --- |
| 飲食店 | sushi（寿司・和食・割烹）／yakitori／izakaya／ramen／cafe／yakiniku／soba（そば・うどん）／bakery（パン・洋菓子・和菓子）／bistro（イタリアン・フレンチ）／chuka／teishoku（定食・とんかつ・洋食）／snack（バー・スナック） |
| 美容院 | beauty（美容室）／barber／nail（ネイル・まつげ）／esthe（エステ・脱毛） |
| アパレル | select（セレクト・婦人服）／furugi／gofuku（呉服・着物）／kutsu（靴・バッグ・小物） |
| 整体・整骨院 | seikotsu／seitai（整体・カイロ）／shinkyu（鍼灸）／relax（リラクゼーション） |
| 不動産 | chintai（賃貸仲介）／baibai（売買・買取） |
| 建築・土木 | koumuten（工務店・リフォーム）／tosou（塗装）／setsubi（水道・電気・設備）／gaikou（外構・造園）／kaitai（土木・解体） |
| その他 | hanyou はクリーニング店など業種が合う場合のみ。合わない業種ではオリジナル構成（hanyou を流用しない） |

各ジャンルで調べたこと・効いている見せ方・営業トークは、claude.ai プロジェクト「lpフォーマット制作」の `research-ジャンル別まとめ.md` と、お手本の `place.json` の `template.research` にある。

### 3. お手本から店の設定ファイルを作り、書き換える

```
python3 tools/formats/make_shop.py new <ジャンル名> <訪問日> <slug>
```
→ `tools/formats/shops/<訪問日>_<slug>.py` ができる（place は手順1の place.json を読む）。
このファイルは **お手本の全コピー**。末尾の「店舗固有の差し替え」ブロックで店名・地域・ジャンル語・座標だけを差し替え、分かっている実データ（住所・電話・営業時間・メニュー）があればその項目だけ書き換える。お手本の架空店舗の **名前・地域・電話・住所** は残さない（build が検出して止まる）。中身（メニュー・流れ・強み等）はサンプルとして残し「表示例」にする。

- 差し替え対象の目安：`area_line`・`name_small`/`name_big`（店名を大きく。長い店名は `.fv h1 .nm` の font-size を下げ、はみ出さないようにする）・`catch`・`description`・`title_genre`・`share_title`・`schema`
- メニュー・料金表：分かったものは実データ。**分からない分はお手本のサンプルをそのまま残し「表示例」の注記**（build が自動で付ける）。空欄・「要確認」だけの表にしない
- シグネチャー（ジャンルの目玉の仕掛け：部位マップ・計算機・タブなど）：中身をお店のメニュー・料金・言葉に差し替える。お店に合わなければ別の仕掛けに変えてよい
- `scene`（使い方の入口）・`flow`（はじめての流れ）・`work`（こだわり）・`greeting`（ごあいさつ。仮文の付箋つき。名前が分からなければ肩書きだけ）・`space`（店内の見取り図）・`review` の見出し・`news`・`faq`（分からない答えは None）・`access`（駅からの道。分からなければ書かない）
- 人気店サイトの型（`G["kata"]`：看板3つ・スライダー・流れ・料金の内訳・ご相談の前に・担当者など）も、お店の内容に書き換える。分からない所は表示例のまま残す（外さない）
- **お手本の項目・部品・写真を削らない**（「分からない所は部品ごと外してよい」は廃止）。項目は10〜12個のまま。お知らせ・ブログ・新着・空き状況・日替わり・カレンダーなど日時依存の項目は足さない（下の「公開前チェック3点／日時依存の項目」参照。これだけは削る例外）
- 色・書体はお手本のままでもよいが、店名・地名・看板メニュー・創業年などから **この店だけの要素を1つ** 入れる（店名・地名など。中身の書き換えは必須ではない）
- お手本のSVGイラストは、手順1.5の写真に差し替える（トップは生成画像、ほかはフリー写真）。差し替えない場所のSVGは `role="img"` 1枚1500文字以内
- 文章は店の言葉づかいに寄せた「仮文」。オーナーに直してもらう前提で、盛りすぎない

### 4. 作る

```
python3 tools/formats/make_shop.py build tools/formats/shops/<訪問日>_<slug>.py
```
お手本の架空店舗の名前・電話・住所が残っていると NG で止まるので、直してやり直す。

### 5. チェック（機械＋見た目、最大3周）

```
sh tools/formats/qa.sh demo-lp/<訪問日>/<slug>
```
- 機械チェックがすべて OK になるまで直す（チェック項目は下の「機械チェック項目」）。
- 写真が見るポイントに加わる：トップ画像で行きたくなるか／店名が画像の上でも読めるか／写真どうしのトーンがそろっているか／他店の看板・ロゴが写り込んでいないか／画像が重すぎないか。
- 品質ゲートが NG（セクション・画像・本文・JS・FAQ がお手本を大きく下回る／空欄文言が多い）なら、shop ファイルがお手本の中身を削っていないか確認し、`make_shop.py new` からやり直す。
- `/tmp/qa/<slug>/sheet.png`（スマホ全体を並べた一覧）と `m*.png`・`d0.png`（PC）を Read で見る。
- 見るポイント：店名が一番目立つか、はみ出していないか／文字の重なり・横スクロール／電話ボタンが押しやすいか／イラストが崩れていないか、何の店か一目で分かるか／架空店舗の文章が残っていないか／シグネチャーの仕掛けが動くか（計算結果が出るか）／「目安」「表示例」の注意書きがあるか。
- 直したら 4 → 5 をもう一度。品質の基準はお手本と同じかそれ以上。
- お手本自体の不具合に気づいたら `tools/formats/genres/<ジャンル>.py` か `engine.py` を直し、`python3 tools/formats/build.py <ジャンル>` → `sh tools/formats/qa.sh <お手本のslug>` で確かめて一緒に push する。

### 6. 公開（GitHub → Cloudflare Pages）

- `add_repo(owner: "hrhk-dc", repo: "dc-demo-lp", access: "push")` で接続し、`/home/claude/dc-demo-lp` にクローン（既にあれば `git pull`）。
- `python3 tools/build_index.py` で一覧ページ（トップ・日付ごと・お手本一覧）を作り直す。
- `find tools -name __pycache__ -exec rm -rf {} +` のあと commit（メッセージに店名、分かれば案件番号）し、`git fetch origin main && git rebase origin/main` してから main に push。Cloudflare Pages（dc-demo-sites）が自動で公開する。
- 公開URL `https://dc-demo-sites.pages.dev/demo-lp/<訪問日>/<slug>/` をスマホ幅で開き、表示・営業中バッジ・よくある質問・予約イメージを確認する（公開まで1〜2分）。
- 完了報告アプリの案件番号が分かっていて、環境変数 `DC_INTEGRATION_TOKEN` があれば `python3 tools/queue.py done <案件番号> <公開URL> <マップURL>` で登録する（訪問リスト・完了報告に「デモサイトを開く」が出る）。
- EmDashの「デモLP」ページは一覧 https://dc-demo-sites.pages.dev/ にリンク済みなので、編集は不要。
- 公開前に営業担当へ確認を取る必要はない（デモはサンプル扱い）。ただし本番ドメインやWordPressには載せない。

### 機械チェック項目（2026-11-22 改定）

リポジトリの `check_demo.py` を次の内容に合わせる（古い版のままなら直して push する）。**品質ゲート（土台のお手本と比べて薄い実店舗デモは不合格）が入っていること**（`place.json` の `template_slug` を使う。make_shop.py の build が自動で書く）。

- 削除：`<img>` を使っていない／背景画像に写真を使っていない／イメージイラスト3枚以上／イラストがシンプル（1500文字以内）※SVGを残した時だけ判定
- 変更：『イラストはイメージです』の注記 → 『写真はイメージです』（イラストを残した場合は両方）
- 追加：
  - トップ画像がある（`img/hero-*` を `<picture>` で表示、`fetchpriority="high"`）
  - すべての `<img>` に alt・width・height
  - トップ以外の `<img>` に `loading="lazy"`
  - 画像の出どころが許可リスト内（同じフォルダ／images.unsplash.com／images.pexels.com／pixabay.com）
  - Googleの写真URL（googleusercontent.com・ggpht.com）を使っていない
  - 画像ファイル1枚300KB以下
  - `place.json` の `images` に出典がある
  - フッターのSNSロゴ（Instagram・LINEを含む5種以上）と「連携イメージ」の表記
  - `noindex` の指定
  - OGP（og:title・og:image）

### 7. 営業担当への報告

`references/sales-report.md` の形で返す。トップ画像をどの手段で作ったか（Gemini／ほかの画像生成AI／フリー写真と理由）を一言書く。チャットに貼れる長さに収める。「お手本：〇〇」と、そのジャンルの営業トーク（research-ジャンル別まとめ.md の「こうした方がいい」）を1つ入れる。

## ファイル一覧

- リポジトリ `tools/formats/`（**今の作り方の本体**）
  - `engine.py` 共通フォーマット（FV・ナビ・使い方の入口・メニュー・シグネチャー・こだわり・評判・予約・LINE・FAQ・アクセス・固定バー・フッター）
  - `kata.py` 人気店サイトの型の部品（看板3つ・期間限定・スライダー・流れ・料金の内訳・初回料金・空き状況・取り扱い・ご相談の前に・担当者）。各ジャンルの `G["kata"]` に書いたものだけ入る
  - `sections.py` 項目を10〜12個に絞る（お知らせ・新着は全種で外す）／`backdrop.py` ジャンル別の背景デザイン（各 genres の BACKDROP）
  - `genres/*.py` ジャンル別お手本33種類（架空店舗）
  - `make_shop.py` 実店舗デモの作成（list / new / build）
  - `build.py` お手本の作り直し／`qa.sh` チェック＋スクショ／`check_demo.py` 機械チェック／`screenshot.py`
  - `illust_kit.py`・`textures.py` イラスト部品・背景の質感
- このスキルの `references/`
  - `place-schema.md` place.json の形／`pricing.md` 料金（税込）／`sales-report.md` 営業への報告テンプレ／`proposal-sheet.md` 提案シート（頼まれた時だけ）
  - `site-spec.md`・`features.md`・`design/*.md` は旧方式の資料。色や言葉づかいの参考にだけ使う（構成はお手本に従う）
- このスキルの `scripts/fetch_place.py` マップURL→店舗情報（Places API）。同じフォルダの `check_demo.py`・`screenshot.py`・`illust_kit.py`・`textures.py` は旧版なので、リポジトリ `tools/formats/` の方を使う
- `assets/samples/` 旧基準のお手本（参考程度。今の基準は https://dc-demo-sites.pages.dev/templates/ ）
- `scripts/deploy_netlify.sh`・`scripts/pack_for_drop.py` は旧方式（Netlify）。使わない。