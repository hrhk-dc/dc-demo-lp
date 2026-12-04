"""実店舗デモ：demo-lp/2026-12-04/harmony-hirata-w6t2（自転車店）。2026-12-04 作り直し：汎用お手本の内容は使わず、業種に合わせたオリジナル構成（orig_kit / orig_specs）。"""
from engine import *
import orig_kit, orig_specs
orig_kit.setup(globals(), "bike_harmony_hirata_w6t2", orig_specs.SPECS["bike"], "harmony-hirata-w6t2", "demo-lp/2026-12-04/harmony-hirata-w6t2")
