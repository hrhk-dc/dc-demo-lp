#!/usr/bin/env bash
# out/ フォルダ全体を、デモ置き場の Netlify サイトに公開する。
# 各店のデモは https://<サイト名>.netlify.app/<slug>/ で見られる。
#
# 初回だけの準備:
#   npm install -g netlify-cli
#   netlify login
#   netlify sites:create --name dc-demo-<好きな英数字>   # 表示された Site ID を控える
#   export DC_NETLIFY_SITE=<Site ID>   # ~/.zshrc 等に書いておく
#
# 使い方: bash scripts/deploy_netlify.sh [outフォルダ]  (省略時 ./out)
set -euo pipefail
OUT_DIR="${1:-out}"

if ! command -v netlify >/dev/null 2>&1; then
  echo "netlify コマンドがありません。npm install -g netlify-cli で入れてください。" >&2
  exit 1
fi
if [ -z "${DC_NETLIFY_SITE:-}" ]; then
  echo "環境変数 DC_NETLIFY_SITE（デモ置き場サイトの Site ID）が未設定です。このファイル先頭の準備手順を見てください。" >&2
  exit 1
fi
if [ ! -d "$OUT_DIR" ]; then
  echo "$OUT_DIR が見つかりません。" >&2
  exit 1
fi

# スクショや生データは公開しない
STAGE="$(mktemp -d)"
rsync -a --exclude "_shots" --exclude "place.json" "$OUT_DIR"/ "$STAGE"/
# 検索エンジンに載せない
printf "User-agent: *\nDisallow: /\n" > "$STAGE/robots.txt"
printf "/*\n  X-Robots-Tag: noindex\n" > "$STAGE/_headers"

netlify deploy --dir "$STAGE" --prod --site "$DC_NETLIFY_SITE" --message "dc demo $(date +%F-%H%M)"
rm -rf "$STAGE"
echo "公開しました。各店のURLは https://<サイト名>.netlify.app/<slug>/ です。"
