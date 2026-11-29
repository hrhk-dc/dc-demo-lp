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


# ---- 残り27ジャンル用（上5つと同じ並びに揃える）----
_DROP = {"aisatsu", "review", "news"}
_KNOWN = {"scene": 0, "menu": 2, "work": 3, "strengths": 4, "seats": 5,
          "takeout": 6, "demae": 6, "first": 6, "kanji": 6, "reserve": 7, "faq": 8, "access": 9}

def restructure_any(sections):
    """上5つと同じ並び。ジャンル独自の仕掛け（id が既知でないもの）は「02 いま」の位置にそのまま置く。
    あいさつ・評判・お知らせは載せない。"""
    slots = {i: [] for i in range(10)}
    for s in sections:
        if not s: continue
        i = _id(s)
        if i in _DROP: continue
        slots[_KNOWN.get(i, 1)].append(s)
    return [s for i in range(10) for s in slots[i]]

def sora_css(C):
    """ジャンルの配色 C から、上5つと同じ作りの背景・帯・見出し色の CSS を作る"""
    p, w, a = C["paper"], C["wood"], C["acc"]
    return (".fv-photo .area,.fv-photo .catch,.fv-photo .kana,.fv-photo .est,.fv-photo h1 small,.fv-photo .status,.fv-photo .btn.line{color:#F6EAD0!important}"
            f"body{{background:{p}}}"
            f".scene,.str{{background:color-mix(in srgb,{p} 55%,#fff)}}"
            f".seats,.demae{{background:{w}}}"
            f".work,.rv{{background:color-mix(in srgb,{w} 82%,{p})}}"
            f".s-band{{background-image:repeating-linear-gradient(90deg,color-mix(in srgb,{a} 18%,transparent) 0 14px,transparent 14px 28px),"
            f"repeating-linear-gradient(0deg,color-mix(in srgb,{a} 18%,transparent) 0 14px,transparent 14px 28px)}}")
