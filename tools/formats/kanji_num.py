"""ページ内の算用数字を漢数字にする（時間・電話番号は残す）。表示される文字だけを対象にする。"""
import re
D = "〇一二三四五六七八九"
def _pos(s): return "".join(D[int(c)] for c in s)
def _val(n):
    if n == 0: return "〇"
    out = ""
    for unit, name in ((10000, "万"), (1000, "千"), (100, "百"), (10, "十")):
        q, n = divmod(n, unit)
        if q:
            out += ("" if (q == 1 and unit < 10000) else (_val(q) if unit == 10000 else "〇一二三四五六七八九"[q])) + name
    return out + (D[n] if n else "")
def kan(s):
    s = s.replace(",", "")
    return _pos(s) if (len(s) > 1 and s[0] == "0") or s == "0" else _val(int(s))
_SKIP = re.compile(r'<(script|style|svg)\b.*?</\1>', re.S)
_PHONE = re.compile(r'\d{2,4}-\d{3,4}-\d{4}')
_TIME = re.compile(r'\d{1,2}:\d{2}')
def _text(t):
    keep = []
    def hold(m): keep.append(m.group(0)); return "\ue000" + chr(0xe100 + len(keep) - 1) + "\ue001"
    t = _PHONE.sub(hold, t); t = _TIME.sub(hold, t)
    t = re.sub(r'(\d{1,2})\.(\d{1,2})(?=　)', lambda m: f"{kan(str(int(m.group(1))))}月{kan(str(int(m.group(2))))}日", t)
    t = re.sub(r'\d[\d,]*\d|\d', lambda m: kan(m.group(0)), t)
    return re.sub('\ue000(.)\ue001', lambda m: keep[ord(m.group(1)) - 0xe100], t)
def convert(html):
    parts, last, out = [], 0, []
    for m in _SKIP.finditer(html):
        out.append(("t", html[last:m.start()])); out.append(("k", m.group(0))); last = m.end()
    out.append(("t", html[last:]))
    res = []
    for kind, s in out:
        if kind == "k": res.append(s); continue
        # <span class="n">01</span> の章番号は9までは〇一〜〇九、10からは十・十一・十二（「一一」が「ーー」に見えるため）
        s = re.sub(r'(<span class="n">)(\d+)(</span>)', lambda m: m.group(1) + (_pos(m.group(2)) if int(m.group(2)) < 10 else _val(int(m.group(2)))) + m.group(3), s)
        s = re.sub(r'>([^<>]*\d[^<>]*)<', lambda m: ">" + _text(m.group(1)) + "<", s)
        res.append(s)
    return "".join(res)
