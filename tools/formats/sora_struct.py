"""参考デモ（Cafe Sora）と同じ並びにするための部品。
並び：01 シーン → 02 いま（時間／名物の仕掛け）→ 03 定番の品書き → 04 こだわり → 05 強み3つ(写真) → 06 お席 → 07 お持ち帰り／流れ → 08 予約(+LINE) → 09 FAQ → 10 営業時間・アクセス
あいさつ・評判・お知らせは載せない（参考デモに無いため）。"""
import re
from engine import sec, h2, photo, PCAP

ORDER = [("scene",), ("toki", "neta", "parts", "konomi", "enkai"), ("menu",), ("work",), ("strengths",), ("seats",),
         ("takeout", "demae", "first", "kanji"), ("reserve",), ("faq",), ("access",)]

def strengths(title, lead, items):
    """items: [(ラベル, 見出し(<br>可), 説明(<br>可), 写真URL, alt)] 3枚"""
    cards = ""
    for i, (tag, hd, body, src, alt) in enumerate(items, 1):
        cards += (f'<article class="str-c">{photo(src, alt, 700, 760)}<div class="str-t"><p class="str-n"><span>{tag}</span> <em>No.{i}</em><i></i></p>'
                  f'<h3>{hd}</h3><p>{body}</p></div></article>')
    return sec("str", "strengths", h2(title, lead) + f'<div class="str3">{cards}</div>{PCAP}')

def _id(s):
    m = re.search(r'<section class="[^"]*" id="([^"]*)"', s)
    return m.group(1) if m else None

def restructure(sections):
    by = {_id(s): s for s in sections if s}
    out = []
    for grp in ORDER:
        for k in grp:
            if k in by: out.append(by[k]); break
    return out
