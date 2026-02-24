import unittest
from quality.aql_inspector import determine_sample_size, evaluate_inspection


class TestAQL(unittest.TestCase):

    def test_small_lot(self):
        sample, accept, reject = determine_sample_size(50, "2.5")
        self.assertGreater(sample, 0)
        self.assertGreater(reject, accept)

    def test_large_lot(self):
        sample, accept, reject = determine_sample_size(5000, "2.5")
        self.assertGreater(sample, 50)

    def test_stricter_aql(self):
        _, accept_25, _ = determine_sample_size(1000, "2.5")
        _, accept_10, _ = determine_sample_size(1000, "1.0")
        self.assertGreaterEqual(accept_25, accept_10)

    def test_pass_inspection(self):
        result = evaluate_inspection(total_defects=2, critical_defects=0, accept_num=3)
        self.assertEqual(result, "pass")

    def test_fail_inspection(self):
        result = evaluate_inspection(total_defects=5, critical_defects=0, accept_num=3)
        self.assertEqual(result, "fail")

    def test_critical_auto_fail(self):
        result = evaluate_inspection(total_defects=0, critical_defects=1, accept_num=10)
        self.assertEqual(result, "fail")


if __name__ == "__main__":
    unittest.main()
