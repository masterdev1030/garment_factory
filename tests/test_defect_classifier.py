import unittest
from quality.defect_classifier import classify_defect, summarize_defects, get_defect_description


class TestDefectClassifier(unittest.TestCase):

    def test_known_defect(self):
        self.assertEqual(classify_defect("OPN"), "critical")
        self.assertEqual(classify_defect("BHS"), "major")
        self.assertEqual(classify_defect("HEM"), "minor")

    def test_unknown_defect(self):
        self.assertEqual(classify_defect("XYZ"), "minor")

    def test_description(self):
        desc = get_defect_description("BHS")
        self.assertIn("Broken", desc)

    def test_summarize(self):
        defects = [
            {"code": "BHS", "qty": 3},
            {"code": "OPN", "qty": 1},
            {"code": "HEM", "qty": 2},
        ]
        result = summarize_defects(defects)
        self.assertEqual(result["total"], 6)
        self.assertTrue(result["has_critical"])
        self.assertEqual(result["by_category"]["critical"], 1)
        self.assertEqual(result["by_category"]["major"], 3)
        self.assertEqual(result["by_category"]["minor"], 2)


if __name__ == "__main__":
    unittest.main()
