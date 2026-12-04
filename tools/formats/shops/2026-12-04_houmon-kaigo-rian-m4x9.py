"""実店舗デモ：demo-lp/2026-12-04/houmon-kaigo-rian-m4x9（訪問介護）。2026-12-04 作り直し：汎用お手本の内容は使わず、業種に合わせたオリジナル構成（orig_kit / orig_specs）。"""
from engine import *
import orig_kit, orig_specs
orig_kit.setup(globals(), "kaigo_houmon_kaigo_rian_m4x9", orig_specs.SPECS["kaigo"], "houmon-kaigo-rian-m4x9", "demo-lp/2026-12-04/houmon-kaigo-rian-m4x9")
