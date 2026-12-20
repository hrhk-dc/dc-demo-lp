#!/usr/bin/env python3
"""デモ制作の高速化プリフライト（制作前・生成直後の機械チェック）。

背景（2026-12-20 Sorriso、約69分・監査4回）:
  1回目 型がサンプル原本でなく別デモ経由で別物 → 作り直し
  2回目 全画面写真章の白文字が明るい写真に埋もれる
  3回目 他社ブランド名が読める写真2点
  4回目 OK＋背景写真生成バグ（url閉じ引用符欠け）発見
これらを監査で見つけるのではなく、制作前／生成直後に機械で止める。

使い方:
  # 制作前（必須）: 型の原本出典・テンプレートのハッシュ確認
  python3 tools/demo_preflight.py --type sekai
  # 生成直後（必須）: 生成HTMLの生成バグ・禁止文字列チェック
  python3 tools/demo_preflight.py --type sekai --html demo-lp/<日付>/<slug>/index.html
  # 写真選定時: 使う素材が使用禁止でないか、白文字を重ねる素材の明度タグ確認
  python3 tools/demo_preflight.py --type sekai \
      --photo-index tools/sekai-demo/assets/nail/index.json \
      --use hero-wide.webp,slide-dark.webp --overlay slide-dark.webp
  # サンプル原本を意図的に更新した時だけ（別作業。往復検証後に実行）
  python3 tools/demo_preflight.py --update-manifest

終了コード 0=全OK、1=NGあり（制作開始・公開禁止）。
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "tools/sample-placeholders/source-manifest.json"
TYPES = ["sekai", "corp", "lp", "wa", "pop"]
# 旧プラン料金・プラン名／DC料金表示／AIボット／サンプル残存の代表語。
# 店自身のメニュー料金は対象外（「○万円プラン」等のDC側表示だけを弾く）。
FORBIDDEN = ["ひだまり", "サンプル市", "0120-000", "0120000000", "ダミー",
             "MISERU", "標準装備", "SEO対策済み", "chatbot", "mcb-btn",
             "10万円プラン", "5万円プラン", "1万円プラン", "PRO PLAN",
             "全プラン共通", "機能イメージ"]


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def build_manifest():
    types = {}
    for t in TYPES:
        base = ROOT / "tools/sample-placeholders" / t
        fields = json.loads((base / "fields.json").read_text(encoding="utf-8"))
        types[t] = {
            "source": f"hrhk-dc/dc-demo-templates miseru-samples/{t}-100000-photo.html",
            "fields_source": fields.get("source"),
            "template_sha256": sha256(base / "template.html"),
            "fields_sha256": sha256(base / "fields.json"),
        }
    return {
        "upstream": {"repo": "hrhk-dc/dc-demo-templates", "commit": None,
                     "note": "上流コミット未固定の間は sha256 照合が正。取得できたら記録する。"},
        "description": "10万円プランサンプル5型の原本出典とプレースホルダ型のハッシュ。"
                       "制作前に demo_preflight.py で照合し、不一致なら制作を開始しない。"
                       "サンプル更新時は型を再生成・往復検証してから --update-manifest する。",
        "types": types,
        "sekai_original": {
            "source": "https://dc-demo-templates.pages.dev/miseru-samples/sekai-100000-photo",
            "path": "tools/sekai-demo/sample-original.html",
            "sha256": sha256(ROOT / "tools/sekai-demo/sample-original.html"),
            "template_path": "tools/sekai-demo/template.html",
            "template_sha256": sha256(ROOT / "tools/sekai-demo/template.html"),
        },
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--type", choices=TYPES)
    ap.add_argument("--html")
    ap.add_argument("--content", help="content.json（文言長チェック用）")
    ap.add_argument("--photo-index")
    ap.add_argument("--use", default="", help="使う素材ファイル名（カンマ区切り）")
    ap.add_argument("--overlay", default="",
                    help="白文字等を重ねる素材ファイル名（カンマ区切り）")
    ap.add_argument("--update-manifest", action="store_true")
    args = ap.parse_args()

    if args.update_manifest:
        MANIFEST.write_text(json.dumps(build_manifest(), ensure_ascii=False, indent=2) + "\n",
                            encoding="utf-8")
        print(f"OK  manifest更新 {MANIFEST.relative_to(ROOT)}")
        return 0
    if not args.type:
        ap.error("--type が必要です（--update-manifest 時を除く）")

    ok = True

    def check(name, cond, detail=""):
        nonlocal ok
        print(("OK  " if cond else "NG  ") + name + (f"  {detail}" if detail else ""))
        ok = ok and cond

    # --- 制作前: 原本出典・ハッシュ（別デモ経由の型を掴む事故の防止） ---
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    entry = manifest["types"][args.type]
    base = ROOT / "tools/sample-placeholders" / args.type
    fields = json.loads((base / "fields.json").read_text(encoding="utf-8"))
    check("原本出典が miseru-samples の該当型",
          fields.get("source") == f"{args.type}-100000-photo.html"
          and entry["fields_source"] == fields.get("source"),
          str(fields.get("source")))
    check("template.html ハッシュ一致（原本由来の型であること）",
          sha256(base / "template.html") == entry["template_sha256"])
    check("fields.json ハッシュ一致",
          sha256(base / "fields.json") == entry["fields_sha256"])
    if args.type == "sekai":
        orig = manifest["sekai_original"]
        check("sekai サンプル原本ハッシュ一致",
              sha256(ROOT / orig["path"]) == orig["sha256"])
        check("sekai template.html ハッシュ一致",
              sha256(ROOT / orig["template_path"]) == orig["template_sha256"])

    # --- 写真選定: 使用禁止・明度タグ（監査2・3回目の再発防止） ---
    if args.photo_index:
        idx = json.loads(Path(args.photo_index).read_text(encoding="utf-8"))
        items = idx.get("images") or idx.get("photos") or []
        by_file = {Path(i.get("file", "")).name: i for i in items}
        use = [s.strip() for s in args.use.split(",") if s.strip()]
        overlay = [s.strip() for s in args.overlay.split(",") if s.strip()]
        check("使う素材が素材集indexに登録済み（その場探し禁止）",
              bool(use) and all(u in by_file for u in use),
              ",".join(u for u in use if u not in by_file))
        for name in use:
            item = by_file.get(name, {})
            note = str(item.get("note", ""))
            banned = bool(item.get("banned")) or "使用禁止" in note
            check(f"使用禁止でない: {name}", not banned,
                  str(item.get("banned_reason") or note) if banned else "")
            # 目視確認済み（false明記）でなければ未確認として止める
            check(f"ブランド名可読・顔特定なし（目視確認済み）: {name}",
                  item.get("brand_readable") is False
                  and item.get("face_identifiable") is False,
                  f"brand_readable={item.get('brand_readable')} "
                  f"face_identifiable={item.get('face_identifiable')}")
        for name in overlay:
            item = by_file.get(name, {})
            # 白文字を重ねる章は、明度タグで white_ok が確認できた素材だけ。
            # タグ無し（旧素材）は未確認として止める。目視でタグ付けしてから使う。
            check(f"白文字オーバーレイ可（明度タグ）: {name}",
                  item.get("overlay_text") == "white_ok"
                  and item.get("brightness") in ("dark", "mid"),
                  f"brightness={item.get('brightness')} overlay_text={item.get('overlay_text')}")

    # --- 生成直後: 生成バグ・禁止文字列（監査4回目の再発防止） ---
    if args.html:
        html = Path(args.html).read_text(encoding="utf-8")
        check("未置換プレースホルダなし", "{{" not in html)
        bad = [w for w in FORBIDDEN if w in html]
        check("禁止文字列なし（旧プラン・DC料金・AIボット・サンプル残存）",
              not bad, ",".join(bad))
        # 背景url引用符: 生成側が書くインラインstyle形式（&quot;）で
        # data:/http(s) で始まる背景url全件が閉じていること。
        # styleブロック内の素の引用符形式（原本CSSのSVG data URI等）は対象外。
        cand = len(re.findall(r'background-image:\s*url\(&quot;(?:data:|https?://)', html))
        valid = len(re.findall(
            r'background-image:\s*url\(&quot;'
            r'(?:data:image/[a-z0-9.+-]+;base64,[A-Za-z0-9+/=]+'
            r'|https?://(?:(?!&quot;)[^"\')\s])+)'
            r'&quot;\)', html))
        check("背景url形式（閉じ引用符あり）", valid == cand,
              f"正常{valid}/{cand}件")
        check("noindexあり", 'name="robots"' in html and "noindex" in html)
        # 全型共通: ダミー残存（フッターの「サンプルです」注記は正規なので除く）
        dummy = [w for w in ["Lorem", "TODO", "○○", "××", "example.com",
                             "000-0000", "サンプル市", "ダミー"] if w in html]
        check("ダミー文言の残存なし", not dummy, ",".join(dummy))
        # 全型共通: 電話・リンク形式
        tels = re.findall(r'href="tel:([^"]*)"', html)
        bad_tel = [t for t in tels
                   if not re.fullmatch(r"\+?\d{10,11}", re.sub(r"[-() ]", "", t))]
        check("電話リンク形式（tel:＋10〜11桁）", not bad_tel, ",".join(bad_tel))
        bad_mail = [m for m in re.findall(r'href="mailto:([^"]*)"', html)
                    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", m)]
        check("メールリンク形式", not bad_mail, ",".join(bad_mail))
        check("空のhref/srcなし",
              'href=""' not in html and 'src=""' not in html)
    if args.content:
        # 全型共通: 文言長（サンプル初期値比）。char_* 超過は崩れるのでNG、
        # その他は大幅超過を警告（目視で確認し、文言を寄せて直す）。
        content = json.loads(Path(args.content).read_text(encoding="utf-8"))
        fields = {f["key"]: f.get("default", "")
                  for f in json.loads((base / "fields.json").read_text(encoding="utf-8"))["fields"]}
        for key, val in sorted(content.items()):
            if key not in fields or not isinstance(val, str):
                continue
            init = len(str(fields[key]))
            if key.startswith("char_") and len(val) > max(init, 1):
                check(f"文言長 char超過なし: {key}", False,
                      f"{len(val)}字 > 初期値{init}字")
            elif init >= 4 and len(val) > max(2 * init, init + 40):
                print(f"WARN 文言長が初期値比で大幅超過: {key} "
                      f"{len(val)}字 / 初期値{init}字（目視確認）")

    print("RESULT", "ALL OK" if ok else "NGあり（制作開始・公開禁止）")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
