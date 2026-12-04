"""実店舗デモ：demo-lp/2026-12-04/tanaka-denki-p2n6（電器店）。2026-12-04 作り直し：汎用お手本の内容は使わず、業種に合わせたオリジナル構成（orig_kit / orig_specs）。"""
from engine import *
import orig_kit, orig_specs
orig_kit.setup(globals(), "denki_tanaka_denki_p2n6", orig_specs.SPECS["denki"], "tanaka-denki-p2n6", "demo-lp/2026-12-04/tanaka-denki-p2n6")
