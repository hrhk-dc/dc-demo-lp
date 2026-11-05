#!/usr/bin/env python3
"""完了報告アプリの「デモ作成の依頼」を受け取る／作ったデモのURLを登録する。
  python3 tools/queue.py list                      # 依頼一覧（JSON）
  python3 tools/queue.py done A020 <公開URL> [マップURL]  # 登録（依頼は自動で消える）
  python3 tools/queue.py skip A020                 # 作らない依頼を消す（閉業など）
合言葉は環境変数 DC_INTEGRATION_TOKEN。"""
import json, os, sys, urllib.request

APP = "https://kanryouhoukoku-kanri.pages.dev"
TOKEN = os.environ.get("DC_INTEGRATION_TOKEN", "").strip()

def call(method, path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(APP + path, data=data, method=method,
        headers={"Content-Type": "application/json", "X-Integration-Token": TOKEN, "User-Agent": "dc-demo-bot"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        return json.loads(e.read() or b"{}") | {"status": e.code}

if not TOKEN:
    sys.exit("環境変数 DC_INTEGRATION_TOKEN（合言葉）がありません")
cmd = sys.argv[1] if len(sys.argv) > 1 else "list"
if cmd == "list":
    print(json.dumps(call("GET", "/api/demo-queue"), ensure_ascii=False, indent=1))
elif cmd == "done":
    case, url = sys.argv[2], sys.argv[3]
    maps = sys.argv[4] if len(sys.argv) > 4 else None
    print(json.dumps(call("POST", "/api/demo-url", {"caseNo": case, "url": url, "mapsUrl": maps, "token": TOKEN}), ensure_ascii=False))
elif cmd == "skip":
    print(json.dumps(call("DELETE", "/api/demo-queue?caseNo=" + sys.argv[2]), ensure_ascii=False))
else:
    sys.exit(__doc__)
