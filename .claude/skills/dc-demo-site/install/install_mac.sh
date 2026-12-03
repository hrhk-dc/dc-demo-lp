#!/usr/bin/env bash
# DCデモサイト用：Claude Code にスキルと関連ツールを入れる（Mac）
# 使い方：ターミナルで  bash install/install_mac.sh
# 何度実行しても大丈夫（入っているものはスキップ・上書き）。
set -u
HERE="$(cd "$(dirname "$0")/.." && pwd)"
ok(){ printf "  \033[32mOK\033[0m %s\n" "$1"; }
ng(){ printf "  \033[31m要対応\033[0m %s\n" "$1"; }

echo "1/6 前提の確認"
command -v node >/dev/null && ok "Node.js $(node -v)" || ng "Node.js がありません → https://nodejs.org から LTS を入れてください"
command -v python3 >/dev/null && ok "Python $(python3 -V 2>&1)" || ng "Python3 がありません → https://www.python.org"
if command -v claude >/dev/null; then ok "Claude Code $(claude --version 2>/dev/null | head -1)"; else
  ng "Claude Code がありません → npm install -g @anthropic-ai/claude-code を実行してから、もう一度このスクリプトを実行"; exit 1; fi

echo "2/6 スキル本体（dc-demo-site）をコピー"
mkdir -p "$HOME/.claude/skills"
rm -rf "$HOME/.claude/skills/dc-demo-site"
rsync -a --exclude install "$HERE"/ "$HOME/.claude/skills/dc-demo-site/" && ok "~/.claude/skills/dc-demo-site"

echo "3/6 frontend-design（Anthropic公式デザインスキル）"
if claude plugin install frontend-design@claude-plugins-official >/dev/null 2>&1; then ok "frontend-design"
else ng "自動で入らなかったので、Claude Code を起動して  /plugin install frontend-design@claude-plugins-official  と入力してください"; fi

echo "4/6 Playwright MCP（画面のスクショ確認）"
if claude mcp list 2>/dev/null | grep -q playwright; then ok "playwright（登録済み）"
elif claude mcp add --scope user playwright -- npx -y @playwright/mcp@latest >/dev/null 2>&1; then ok "playwright"
else ng "claude mcp add --scope user playwright -- npx -y @playwright/mcp@latest を手動で実行してください"; fi
python3 -m pip install --user --quiet playwright >/dev/null 2>&1 && python3 -m playwright install chromium >/dev/null 2>&1 \
  && ok "Python版 Playwright（scripts/screenshot.py 用）" || ng "pip install playwright && python3 -m playwright install chromium を手動で"

echo "5/6 impeccable（デザインの批評・仕上げ用、任意）"
if npx -y skills add pbakaus/impeccable --agent claude-code -g -y >/dev/null 2>&1; then ok "impeccable"
else ng "任意：npx skills add pbakaus/impeccable を手動で（入らなくてもデモ作成は動きます）"; fi

echo "6/6 Netlify CLI（デモの公開）"
if command -v netlify >/dev/null || npm install -g netlify-cli >/dev/null 2>&1; then ok "netlify $(netlify --version 2>/dev/null | head -1)"
else ng "npm install -g netlify-cli を手動で（権限エラーなら sudo を付ける）"; fi

cat <<'EOF'

━━ あと2つだけ、手作業の設定があります ━━
A. Googleマップから自動で店舗情報を取る（推奨）
   1) https://console.cloud.google.com で「Places API (New)」を有効にし、APIキーを作る
   2) ~/.zshrc に  export GOOGLE_MAPS_API_KEY=取得したキー  を追記
   ※ キーが無くても、Claude がブラウザで地図ページを読んで作れます（少し遅くなります）

B. デモの公開先（Netlify）
   1) netlify login
   2) netlify sites:create --name dc-demo-好きな英数字   → 表示される Site ID を控える
   3) ~/.zshrc に  export DC_NETLIFY_SITE=控えたSite ID  を追記

設定後、新しいターミナルで  claude  を起動し、
「このお店のデモを作って https://maps.app.goo.gl/....」と送れば動きます。
EOF
