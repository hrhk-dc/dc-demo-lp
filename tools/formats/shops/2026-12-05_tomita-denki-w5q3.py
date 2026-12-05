"""実店舗デモ：demo-lp/2026-12-05/tomita-denki-w5q3（電器店・A164 トミタでんき）。業種に合わせたオリジナル構成（orig_kit / orig_specs）。地域語だけ差し替え。"""
from engine import *
import copy, json, orig_kit, orig_specs
_s = json.loads(json.dumps(orig_specs.SPECS["denki"], default=str)) if False else copy.deepcopy(orig_specs.SPECS["denki"])
def _rep(o):
    if isinstance(o, str): return o.replace("川口市芝樋ノ爪周辺", "板橋区坂下周辺").replace("川口市・芝樋ノ爪", "板橋区・坂下")
    if isinstance(o, list): return [_rep(x) for x in o]
    if isinstance(o, tuple): return tuple(_rep(x) for x in o)
    if isinstance(o, dict): return {k: _rep(v) for k, v in o.items()}
    return o
_s = _rep(_s)
orig_kit.setup(globals(), "denki_tomita_denki_w5q3", _s, "tomita-denki-w5q3", "demo-lp/2026-12-05/tomita-denki-w5q3")
