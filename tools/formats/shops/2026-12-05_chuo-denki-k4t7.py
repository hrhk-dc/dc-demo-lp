"""実店舗デモ：demo-lp/2026-12-05/chuo-denki-k4t7（電器店）。業種に合わせたオリジナル構成（orig_kit / orig_specs の denki）。"""
from engine import *
import copy, json, orig_kit, orig_specs

def _sub(o):
    if isinstance(o, str): return o.replace("川口市・芝樋ノ爪", "板橋区・坂下").replace("川口市芝樋ノ爪周辺", "板橋区坂下周辺")
    if isinstance(o, dict): return {k: _sub(v) for k, v in o.items()}
    if isinstance(o, list): return [_sub(v) for v in o]
    if isinstance(o, tuple): return tuple(_sub(v) for v in o)
    return o
SPEC = _sub(copy.deepcopy(orig_specs.SPECS["denki"]))
orig_kit.setup(globals(), "denki_chuo_denki_k4t7", SPEC, "chuo-denki-k4t7", "demo-lp/2026-12-05/chuo-denki-k4t7")
