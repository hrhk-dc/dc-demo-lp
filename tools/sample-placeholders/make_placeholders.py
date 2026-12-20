#!/usr/bin/env python3
"""10万円プラン サンプルHTMLをプレースホルダ化する。

使い方:
  python3 make_placeholders.py <サンプルHTML> <型名> [--out-dir DIR]
  例: python3 make_placeholders.py sekai-100000-photo.html sekai

出力 (既定: このスクリプトと同じ場所の <型名>/):
  template.html        プレースホルダ化済みHTML (デザイン・動き・script/styleは無変更)
  fields.json          差し替え項目一覧 (キー / 意味・場所 / 初期値 / 出現箇所)
  content.example.json 初期値入りの流し込み用JSON (コピーして店の内容に書き換える)

方針:
  - 表示文言 (テキストノード)、title、alt / aria-label / title / placeholder 属性、
    meta description・OGP等のcontent、画像URL (img src・インラインstyleの背景URL)、
    data-name / data-tags、tel:/mailto: リンクを {{キー}} に置き換える。
  - script / style の中身、class / id、onclick等のハンドラ、デザイン・動きに関わる
    属性は変えない。アンカー (#...)・javascript:void(0)・フォント等の
    サンプル共通リンクも変えない。
    例外: script内のドロワーメニュー生成文字列に直書きされた電話番号・営業時間・
    定休日だけは、店固有情報のため {{phone}} 等に置き換える (ロジック・動きは不変)。
  - 同じ文言は原則同じキーにまとめる (店名などを一括差し替えできる)。
    ただし1文字ずつ分割表示される文言 (縦書きアニメーション等) は、
    同じ文字でも出現ごとに char_### を振る (文字の並びを自由に書き換えられるように)。
  - 短い複合行 (フッター・アクセス行など) の中の店名・住所・電話・営業時間は
    部分置換し、残りの断片も text_### として差し替え可能にする。
  - 値はサンプルの生文字列のまま保持する (&amp; 等の実体参照もそのまま)。
    apply.py は値をそのまま挿入するので、初期値での往復は元HTMLと完全一致する。
"""
import argparse
import json
import re
import sys
from pathlib import Path

# 意味の分かるキー (値 -> (キー, 説明))。サンプル共通のダミー値に対応。
SEMANTIC = {
    "sample": ("page_title", "ページタイトル (<title>)"),
    "家庭料理の店 ひだまり": ("shop_name", "店名"),
    "家": ("shop_initial", "ロゴの頭文字 (店名の頭文字など1文字)"),
    "飲食": ("category", "業種カテゴリ表示"),
    "地域で愛される、旬の味": ("catch_copy", "キャッチコピー"),
    "地域で愛される、": ("catch_copy_line1", "キャッチコピー1行目"),
    "旬の味": ("catch_copy_line2", "キャッチコピー2行目"),
    "0120-000-000": ("phone", "電話番号 (表示)"),
    "tel:0120000000": ("phone_href", "電話リンク (tel:番号。ハイフンなし推奨)"),
    "サンプル市中央1-2-3": ("address", "住所"),
    "水曜日": ("closed_day", "定休日"),
    "10:00 — 19:00": ("hours", "営業時間"),
    "10:00〜19:00": ("hours_compact", "営業時間 (〜表記)"),
    "駅から徒歩5分": ("access_note", "アクセス補足 (最寄り駅・徒歩分数など)"),
    "✦": ("decorative_mark", "装飾記号"),
    "Q": ("faq_q_mark", "FAQのQマーク"),
    "A": ("faq_a_mark", "FAQのAマーク"),
    "円": ("price_unit", "価格の単位"),
}

# 短い複合行の中で部分置換する値 (長い順に適用)
SUBSTRINGS = [
    "家庭料理の店 ひだまり",
    "地域で愛される、旬の味",
    "サンプル市中央1-2-3",
    "0120-000-000",
    "10:00 — 19:00",
    "10:00〜19:00",
    "駅から徒歩5分",
]
SUBSTRING_MAX_LEN = 60  # これより長い文は全体を1つの text_### にする

TEXT_ATTRS = {"alt", "aria-label", "title", "placeholder", "data-name", "data-tags"}
# meta content を差し替える name/property (viewport等は対象外)
META_TEXT_KEYS = {"description", "keywords", "og:title", "og:description",
                  "twitter:title", "twitter:description"}
META_IMAGE_KEYS = {"og:image", "twitter:image"}

TOKEN_RE = re.compile(
    r"<!--.*?-->|<(script|style)\b[^>]*>.*?</\1\s*>|<[^>]+>|[^<]+",
    re.S | re.I,
)
ATTR_RE = re.compile(r"""(\s)([a-zA-Z_:][-a-zA-Z0-9_:.]*)(\s*=\s*)("[^"]*"|'[^']*')""")
TAGNAME_RE = re.compile(r"<\s*(/?)\s*([a-zA-Z][a-zA-Z0-9-]*)")
STYLE_URL_RE = re.compile(r"url\((&quot;|\"|')?(https?://[^\s)\"'&]+(?:&amp;[^\s)\"'&]+)*)(&quot;|\"|')?\)")


class Placeholderizer:
    def __init__(self, type_name):
        self.type_name = type_name
        self.fields = {}       # key -> dict
        self.order = []        # keys in first-appearance order
        self.value_to_key = {} # (kind, value) -> key  (kind: text/image/link)
        self.counters = {"text": 0, "char": 0, "image": 0, "link": 0}
        self.tag_stack = []

    # ---- キー登録 -----------------------------------------------------
    def register(self, key, label, value, context):
        if key not in self.fields:
            self.fields[key] = {
                "key": key,
                "label": label,
                "default": value,
                "occurrences": 0,
                "contexts": [],
            }
            self.order.append(key)
        f = self.fields[key]
        f["occurrences"] += 1
        if context and context not in f["contexts"] and len(f["contexts"]) < 6:
            f["contexts"].append(context)
        return key

    def context(self, where):
        path = " > ".join(self.tag_stack[-4:]) if self.tag_stack else "(root)"
        return f"{path} [{where}]"

    def key_for_text(self, value, where):
        """表示文言のキー。同じ文言は同じキー、1文字分割は出現ごと。"""
        if value in SEMANTIC:
            key, label = SEMANTIC[value]
            return self.register(key, label, value, self.context(where))
        if len(value) == 1:
            self.counters["char"] += 1
            key = f"char_{self.counters['char']:03d}"
            return self.register(
                key,
                "1文字ずつ分割表示される文言の1文字 (並び順に書き換える。"
                "文字数が変わる場合は同じ文字数に収めるか、余りを空文字にする)",
                value, self.context(where))
        ck = ("text", value)
        if ck in self.value_to_key:
            return self.register(self.value_to_key[ck], "", value, self.context(where))
        self.counters["text"] += 1
        key = f"text_{self.counters['text']:03d}"
        self.value_to_key[ck] = key
        return self.register(key, "表示文言 (初期値と出現箇所を見て書き換える)",
                             value, self.context(where))

    def key_for_image(self, value, where):
        ck = ("image", value)
        if ck in self.value_to_key:
            return self.register(self.value_to_key[ck], "", value, self.context(where))
        self.counters["image"] += 1
        n = self.counters["image"]
        key = "hero_image" if n == 1 else f"image_{n:02d}"
        label = ("ヒーロー画像URL (最初に現れる写真。同じURLの再利用箇所も一括で変わる)"
                 if n == 1 else
                 "写真URL (同じURLの再利用箇所も一括で変わる。URL中の & は &amp; と書く)")
        self.value_to_key[ck] = key
        return self.register(key, label, value, self.context(where))

    def key_for_link(self, value, where):
        if value in SEMANTIC:
            key, label = SEMANTIC[value]
            return self.register(key, label, value, self.context(where))
        ck = ("link", value)
        if ck in self.value_to_key:
            return self.register(self.value_to_key[ck], "", value, self.context(where))
        self.counters["link"] += 1
        key = f"link_{self.counters['link']:03d}"
        self.value_to_key[ck] = key
        return self.register(key, "店固有のリンク先URL", value, self.context(where))

    # ---- 文言の置換 ---------------------------------------------------
    def replace_text_core(self, core, where):
        """空白を除いた文言coreをプレースホルダ列に変換する。"""
        if core in SEMANTIC or len(core) == 1:
            return "{{" + self.key_for_text(core, where) + "}}"
        if len(core) <= SUBSTRING_MAX_LEN:
            # 複合行: 店名・住所等を部分置換し、残り断片も差し替え可能にする
            parts = []  # (is_semantic, str)
            rest = core
            while rest:
                hit = None
                for sub in SUBSTRINGS:
                    i = rest.find(sub)
                    if i >= 0 and (hit is None or i < hit[0]):
                        hit = (i, sub)
                if hit is None:
                    parts.append((False, rest))
                    break
                i, sub = hit
                if i > 0:
                    parts.append((False, rest[:i]))
                parts.append((True, sub))
                rest = rest[i + len(sub):]
            if any(is_sem for is_sem, _ in parts):
                out = []
                for is_sem, s in parts:
                    if is_sem:
                        out.append("{{" + self.key_for_text(s, where) + "}}")
                    elif s.strip():
                        out.append("{{" + self.key_for_text(s, where) + "}}")
                    else:
                        out.append(s)  # 空白だけの断片はそのまま
                return "".join(out)
        return "{{" + self.key_for_text(core, where) + "}}"

    def replace_text_node(self, node):
        if not node.strip():
            return node
        m = re.match(r"^(\s*)(.*?)(\s*)$", node, re.S)
        lead, core, trail = m.groups()
        return lead + self.replace_text_core(core, "text") + trail

    # ---- タグの置換 ---------------------------------------------------
    def replace_tag(self, tag):
        m = TAGNAME_RE.match(tag)
        if not m:
            return tag
        closing, name = m.group(1), m.group(2).lower()
        if closing:
            if name in self.tag_stack:
                while self.tag_stack and self.tag_stack[-1] != name:
                    self.tag_stack.pop()
                if self.tag_stack:
                    self.tag_stack.pop()
            return tag

        # meta の種別を先に判定
        meta_kind = None
        if name == "meta":
            attrs = {a.group(2).lower(): a.group(4)[1:-1] for a in ATTR_RE.finditer(tag)}
            ident = (attrs.get("name") or attrs.get("property") or "").lower()
            if ident in META_TEXT_KEYS:
                meta_kind = "text"
            elif ident in META_IMAGE_KEYS:
                meta_kind = "image"

        def repl(am):
            space, attr, eq, quoted = am.groups()
            quote, value = quoted[0], quoted[1:-1]
            low = attr.lower()
            if not value.strip():
                return am.group(0)
            if low in TEXT_ATTRS:
                new = self.replace_text_core(value, f"@{low}")
            elif low == "content" and meta_kind == "text":
                new = self.replace_text_core(value, "@content(meta)")
            elif low == "content" and meta_kind == "image":
                new = "{{" + self.key_for_image(value, "@content(meta)") + "}}"
            elif low == "src" and name in ("img", "source", "input"):
                if value.startswith("data:"):
                    return am.group(0)
                new = "{{" + self.key_for_image(value, "@src") + "}}"
            elif low == "srcset":
                # "url 1x, url 2x" 形式のURL部分だけ置換
                def srcset_repl(sm):
                    return "{{" + self.key_for_image(sm.group(1), "@srcset") + "}}" + (sm.group(2) or "")
                new = re.sub(r"(https?://[^\s,]+)(\s+[\d.]+[wx])?", srcset_repl, value)
                if new == value:
                    return am.group(0)
            elif low == "href" and name == "a":
                if value.startswith(("tel:", "mailto:")):
                    new = "{{" + self.key_for_link(value, "@href") + "}}"
                elif value.startswith(("http://", "https://")) and \
                        "miseru-plus-dc.com" not in value:
                    new = "{{" + self.key_for_link(value, "@href") + "}}"
                else:
                    return am.group(0)  # アンカー・javascript:・制作クレジットは不変
            elif re.fullmatch(r"https?://[^\s\"']+\.(?:jpe?g|png|webp|gif|avif)(?:\?[^\s\"']*)?",
                              value, re.I):
                # data-* 等に単独で入っている画像URL (ホバー表示用など)
                new = "{{" + self.key_for_image(value, f"@{low}") + "}}"
            elif low == "style":
                def url_repl(um):
                    q1, url, q2 = um.group(1) or "", um.group(2), um.group(3) or ""
                    return "url(" + q1 + "{{" + self.key_for_image(url, "@style背景") + "}}" + q2 + ")"
                new = STYLE_URL_RE.sub(url_repl, value)
                if new == value:
                    return am.group(0)
            else:
                return am.group(0)
            return f"{space}{attr}{eq}{quote}{new}{quote}"

        new_tag = ATTR_RE.sub(repl, tag)
        if not tag.rstrip().endswith("/>") and name not in (
                "meta", "link", "img", "br", "hr", "input", "source", "area",
                "base", "col", "embed", "track", "wbr"):
            self.tag_stack.append(name)
        return new_tag

    def convert(self, html):
        out = []
        for m in TOKEN_RE.finditer(html):
            tok = m.group(0)
            if tok.startswith("<!--") or m.group(1) == "style":
                out.append(tok)  # コメント / style は不変
            elif m.group(1) == "script":
                # ドロワー生成文字列に直書きされた店固有情報だけ置換 (ロジック不変)
                for value in ("tel:0120000000", "0120-000-000",
                              "10:00 — 19:00", "10:00〜19:00", "水曜日"):
                    if value in tok:
                        key = self.key_for_text(value, "script内ドロワー")
                        tok = tok.replace(value, "{{" + key + "}}")
                out.append(tok)
            elif tok.startswith("<"):
                out.append(self.replace_tag(tok))
            else:
                out.append(self.replace_text_node(tok))
        return "".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("sample", help="サンプルHTMLのパス")
    ap.add_argument("type_name", help="型名 (sekai / corp / lp / wa / pop)")
    ap.add_argument("--out-dir", default=None,
                    help="出力先 (既定: スクリプトと同じ場所の <型名>/)")
    args = ap.parse_args()

    src = Path(args.sample)
    if not src.is_file():
        sys.exit(f"エラー: サンプルHTMLが見つかりません: {src}")
    html = src.read_text(encoding="utf-8")

    p = Placeholderizer(args.type_name)
    template = p.convert(html)

    out_dir = Path(args.out_dir) if args.out_dir else Path(__file__).resolve().parent / args.type_name
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "template.html").write_text(template, encoding="utf-8")

    fields = [p.fields[k] for k in p.order]
    (out_dir / "fields.json").write_text(
        json.dumps({
            "type": args.type_name,
            "source": src.name,
            "placeholder_format": "{{key}}",
            "note": "defaultはサンプルの初期値。content.jsonではこの値を店の内容に書き換える。"
                    "値はHTMLにそのまま挿入される (URL中の & は &amp;、改行は <br> と書く)。",
            "field_count": len(fields),
            "fields": fields,
        }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    content = {k: p.fields[k]["default"] for k in p.order}
    (out_dir / "content.example.json").write_text(
        json.dumps(content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    total_occ = sum(f["occurrences"] for f in fields)
    print(f"{args.type_name}: フィールド {len(fields)} 件 / プレースホルダ出現 {total_occ} 箇所 -> {out_dir}")


if __name__ == "__main__":
    main()
