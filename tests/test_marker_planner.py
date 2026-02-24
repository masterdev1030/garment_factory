import unittest
from cutting.marker_planner import plan_markers, calc_marker_efficiency


class TestMarkerPlanner(unittest.TestCase):

    def test_small_size_run(self):
        markers = plan_markers({"S": 1, "M": 2}, 58)
        self.assertEqual(len(markers), 1)

    def test_large_size_run(self):
        markers = plan_markers({"S": 1, "M": 2, "L": 2, "XL": 1}, 58)
        self.assertEqual(len(markers), 2)

    def test_marker_has_pcs(self):
        markers = plan_markers({"M": 3, "L": 2}, 60)
        self.assertGreater(markers[0]["pcs_per_ply"], 0)

    def test_efficiency_calc(self):
        eff = calc_marker_efficiency(5000, 3.5, 58)
        self.assertGreater(eff, 0)
        self.assertLessEqual(eff, 100)

    def test_zero_area(self):
        eff = calc_marker_efficiency(5000, 0, 58)
        self.assertEqual(eff, 0)


if __name__ == "__main__":
    unittest.main()
