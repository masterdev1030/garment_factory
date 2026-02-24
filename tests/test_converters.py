import unittest
from utils.converters import (
    yards_to_meters, meters_to_yards,
    kg_to_lbs, lbs_to_kg,
    dozen_to_pieces, pieces_to_dozen,
    smv_to_sam, inches_to_cm
)


class TestConverters(unittest.TestCase):

    def test_yards_meters_roundtrip(self):
        original = 100
        converted = yards_to_meters(original)
        back = meters_to_yards(converted)
        self.assertAlmostEqual(back, original, places=5)

    def test_kg_lbs_roundtrip(self):
        original = 50
        self.assertAlmostEqual(lbs_to_kg(kg_to_lbs(original)), original, places=3)

    def test_dozen(self):
        self.assertEqual(dozen_to_pieces(1), 12)
        self.assertEqual(dozen_to_pieces(10), 120)
        self.assertAlmostEqual(pieces_to_dozen(24), 2.0)

    def test_smv_to_sam(self):
        sam = smv_to_sam(10)
        self.assertAlmostEqual(sam, 11.5)

    def test_inches_to_cm(self):
        self.assertAlmostEqual(inches_to_cm(1), 2.54)


if __name__ == "__main__":
    unittest.main()
