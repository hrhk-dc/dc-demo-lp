# DCデモサイト用：Claude Code にスキルと関連ツールを入れる（Windows）
# 使い方：PowerShell で
#   powershell -ExecutionPolicy Bypass -File install\install_windows.ps1
# 何度実行しても大丈夫。
$ErrorActionPreference = "Continue"
$Here = Split-Path -Parent $PSScriptRoot
function Ok($m){ Write-Host "  OK $m" -ForegroundColor Green }
function Ng($m){ Write-Host "  要対応 $m" -ForegroundColor Red }
function Has($c){ $null -ne (Get-Command $c -ErrorAction SilentlyContinue) }

Write-Host "1/6 前提の確認"
if (Has node) { Ok "Node.js $(node -v)" } else { Ng "Node.js がありません → https://nodejs.org から LTS を入れてください" }
if (Has python) { Ok "Python $(python -V)" } else { Ng "Python がありません → https://www.python.org（Add to PATH にチェック）" }
if (Has claude) { Ok "Claude Code" } else { Ng "Claude Code がありません → npm install -g @anthropic-ai/claude-code の後、再実行"; exit 1 }

Write-Host "2/6 スキル本体（dc-demo-site）をコピー"
$Dest = Join-Path $HOME ".claude\skills\dc-demo-site"
New-Item -ItemType Directory -Force -Path (Split-Path $Dest) | Out-Null
if (Test-Path $Dest) { Remove-Item -Recurse -Force $Dest }
Copy-Item -Recurse $Here $Dest
Remove-Item -Recurse -Force (Join-Path $Dest "install") -ErrorAction SilentlyContinue
Ok $Dest

Write-Host "3/6 frontend-design（Anthropic公式デザインスキル）"
claude plugin install frontend-design@claude-plugins-official *> $null
if ($LASTEXITCODE -eq 0) { Ok "frontend-design" } else { Ng "Claude Code で /plugin install frontend-design@claude-plugins-official と入力してください" }

Write-Host "4/6 Playwright MCP（画面のスクショ確認）"
$list = claude mcp list 2>$null
if ($list -match "playwright") { Ok "playwright（登録済み）" } else {
  claude mcp add --scope user playwright -- npx -y "@playwright/mcp@latest" *> $null
  if ($LASTEXITCODE -eq 0) { Ok "playwright" } else { Ng "claude mcp add --scope user playwright -- npx -y @playwright/mcp@latest を手動で" } }
python -m pip install --user --quiet playwright *> $null
python -m playwright install chromium *> $null
if ($LASTEXITCODE -eq 0) { Ok "Python版 Playwright" } else { Ng "pip install playwright; python -m playwright install chromium を手動で" }

Write-Host "5/6 impeccable（任意）"
npx -y skills add pbakaus/impeccable --agent claude-code -g -y *> $null
if ($LASTEXITCODE -eq 0) { Ok "impeccable" } else { Ng "任意：npx skills add pbakaus/impeccable を手動で" }

Write-Host "6/6 Netlify CLI"
if (-not (Has netlify)) { npm install -g netlify-cli *> $null }
if (Has netlify) { Ok "netlify" } else { Ng "npm install -g netlify-cli を手動で" }

Write-Host @"

━━ あと2つだけ、手作業の設定があります ━━
A. Googleマップから自動で店舗情報を取る（推奨）
   1) https://console.cloud.google.com で「Places API (New)」を有効にし、APIキーを作る
   2) PowerShell で  setx GOOGLE_MAPS_API_KEY "取得したキー"
B. デモの公開先（Netlify）
   1) netlify login
   2) netlify sites:create --name dc-demo-好きな英数字   → Site ID を控える
   3) setx DC_NETLIFY_SITE "控えたSite ID"
   ※ Windows では scripts/deploy_netlify.sh の代わりに、Claude Code に
     「out を Netlify の DC_NETLIFY_SITE に公開して」と頼めば同じことをします。

設定後、新しいターミナルで claude を起動し、
「このお店のデモを作って https://maps.app.goo.gl/....」と送れば動きます。
"@
