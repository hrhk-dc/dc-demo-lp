"""実店舗デモ：demo-lp/2026-12-05/chuo-denki-k8t3（電器店・A147 中央電器）。業種に合わせたオリジナル構成（orig_kit / orig_specs）。地域語だけ差し替え。"""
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
orig_kit.setup(globals(), "denki_chuo_denki_k8t3", _s, "chuo-denki-k8t3", "demo-lp/2026-12-05/chuo-denki-k8t3")
