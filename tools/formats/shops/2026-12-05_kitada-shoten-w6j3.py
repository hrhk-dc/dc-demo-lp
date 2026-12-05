"""実店舗デモ：demo-lp/2026-12-05/kitada-shoten-w6j3（書店・A189 北田書店）。業種に合わせたオリジナル構成（orig_kit / orig_specs の shoten）。"""
from engine import *
import copy, orig_kit, orig_specs
_s = copy.deepcopy(orig_specs.SPECS["shoten"])
orig_kit.setup(globals(), "shoten_kitada_shoten_w6j3", _s, "kitada-shoten-w6j3", "demo-lp/2026-12-05/kitada-shoten-w6j3")
