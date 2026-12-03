# 導入手順（Claude Code）

1. このフォルダ（dc-demo-site）をパソコンの好きな場所に置く
2. Mac：ターミナルで `bash dc-demo-site/install/install_mac.sh`
   Windows：PowerShellで `powershell -ExecutionPolicy Bypass -File dc-demo-site\install\install_windows.ps1`
3. 画面の最後に出る「A：Places APIキー」「B：Netlify」の設定をする
4. デモ作業用のフォルダ（例：`~/dc-demos`）で `claude` を起動し、
   「このお店のデモを作って <Googleマップのリンク>」と送る

入るもの

| 名前 | 役割 |
| --- | --- |
| dc-demo-site（このスキル） | マップのリンク → デモサイト＋営業報告 |
| frontend-design | Anthropic公式のデザインスキル。AIっぽい見た目を避ける |
| Playwright MCP / Python Playwright | 作った画面をスクショして自分で確認・修正 |
| impeccable（任意） | デザインの批評・仕上げ |
| Netlify CLI | デモを公開してURLを発行 |

スキルを更新した時は、同じスクリプトをもう一度実行すれば上書きされます。
