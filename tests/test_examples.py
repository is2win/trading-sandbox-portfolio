"""Smoke tests for offline entry points and the assumptions illustrated by the demos."""

import json
import subprocess
import sys
import unittest
from decimal import Decimal
from pathlib import Path

from demos.avwap_bybit import anchored_vwap
from demos.common import Candle, previous_z
from demos.dtw import demo as analogue_demo
from demos.dtw import distance
from demos.funding_moex import demo as funding_demo
from demos.kama_composites import kama
from demos.myrrey_math_trader import edge_rebound, octave
from demos.pair_trade_crypto import weighted_center
from demos.pair_trade_crypto_next_gen import anchored_spread
from demos.polymarket_spread_calc import settle_pair
from demos.smc_signal_scanner import first_close_above, value_gaps
from demos.trade_terminal import backtest
from run import DEMOS


ROOT = Path(__file__).resolve().parents[1]


class OfflineExamples(unittest.TestCase):
    def test_command_line_runs_every_case_and_reports_synthetic_data(self):
        command = [sys.executable, "-B", "run.py"]
        first = subprocess.check_output(command, cwd=ROOT, text=True)
        self.assertEqual(first, subprocess.check_output(command, cwd=ROOT, text=True))
        output = json.loads(first)
        self.assertEqual(output["data"], "synthetic")
        self.assertEqual(list(output["examples"]), list(DEMOS))
        self.assertEqual(len(output["examples"]), 12)
        self.assertTrue(all(output["examples"].values()))

    def test_analogues_do_not_overlap_each_other_or_query(self):
        result = analogue_demo()
        starts = sorted(result["analogue_starts"])
        self.assertEqual(len(starts), 3)
        self.assertEqual(distance([0, 1, 2], [0, 1, 1, 2]), 0)
        for start, following in zip(starts, [*starts[1:], result["query_start"]]):
            self.assertLessEqual(start + 15 + 5, following)

    def test_flat_series_and_equal_weight_volumes(self):
        self.assertIsNone(previous_z(5, [5, 5, 5]))
        self.assertEqual(kama([8, 8, 8], 2, 2, 4), [8, 8, 8])
        points = [Candle(price, price, price, price, 100) for price in (7, 10, 14)]
        self.assertEqual(anchored_vwap(points, 1), [None, (10, 0), (12, 2)])

    def test_cost_and_assumed_payout_are_distinct(self):
        result = settle_pair(Decimal("0.43"), Decimal("0.54"), 20, Decimal("0.01"))
        self.assertEqual(Decimal(result["illustrative_net_usd"]), Decimal("0.20"))
        self.assertEqual(Decimal(result["break_even_down_price_usd"]), Decimal("0.55"))

    def test_funding_and_basis_use_the_correct_quote_sides(self):
        result = funding_demo()["scenarios"]
        self.assertEqual(result["long_spot_short_quarterly"]["entry_basis_per_unit"], "0.46")
        self.assertEqual(result["long_quarterly_short_perpetual"]["entry_basis_per_unit"], "-0.49")
        self.assertEqual(result["long_quarterly_short_perpetual"]["funding_per_unit"], "0.54")

    def test_spread_center_is_volume_weighted(self):
        self.assertEqual(weighted_center([1, 5], [3, 1]), 2)

    def test_spread_has_unit_anchor_and_normalized_ratio(self):
        first, second, spread = anchored_spread([100, 110, 121], [80, 88, 88], 1)
        self.assertEqual((first[0], second[0], spread[0]), (1, 1, 1))
        self.assertAlmostEqual(spread[1], 1.1)

    def test_smc_uses_close_and_confirms_gap_on_third_bar(self):
        bars = [Candle(8, 10, 7, 9, 80), Candle(9, 14, 8, 10, 100), Candle(12, 15, 11, 14, 90)]
        self.assertEqual(first_close_above(bars, 12), 2)
        self.assertEqual(value_gaps(bars), [{"confirmed_bar": 2, "side": "up", "zone": [10, 11]}])

    def test_murrey_reversal_uses_preceding_bars_for_levels(self):
        levels = octave([Candle(10, 18, 10, 12, 100)])
        self.assertEqual(levels, list(range(10, 19)))
        signal = edge_rebound(Candle(17, 19, 17, 17.5, 100), levels)
        self.assertEqual(signal, "back_inside_from_above")

    def test_signal_fills_at_next_open(self):
        bars = [
            Candle(10, 10, 10, 10, 100),
            Candle(10, 12, 10, 12, 100),
            Candle(13, 14, 11, 11, 100),
            Candle(10, 11, 9, 10, 100),
        ]
        result = backtest(bars, period=2, fee_bps=0)
        self.assertEqual(result["fills"][0], {"bar": 2, "action": "buy", "fill_price": 13})
        self.assertEqual(result["fills"][1], {"bar": 3, "action": "sell", "fill_price": 10})


if __name__ == "__main__":
    unittest.main()
