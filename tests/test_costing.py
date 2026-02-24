import unittest
from utils.calculations import calc_cmt_cost, calc_fob_price


class TestCosting(unittest.TestCase):

    def test_cmt_basic(self):
        cmt = calc_cmt_cost(10.0)
        self.assertGreater(cmt, 0)

    def test_higher_smv_higher_cost(self):
        cmt_low = calc_cmt_cost(5.0)
        cmt_high = calc_cmt_cost(15.0)
        self.assertGreater(cmt_high, cmt_low)

    def test_fob_includes_all(self):
        fob = calc_fob_price(
            fabric_cost=1.50,
            trim_cost=0.30,
            cmt_cost=0.80,
            margin_pct=10
        )
        self.assertGreater(fob, 1.50 + 0.30 + 0.80)

    def test_fob_zero_margin(self):
        fob = calc_fob_price(1.0, 0.5, 0.5, margin_pct=0)
        # 1.0 + 0.5 + 0.5 + 0.15 freight = 2.15
        self.assertAlmostEqual(fob, 2.15, places=2)


if __name__ == "__main__":
    unittest.main()
