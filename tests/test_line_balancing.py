import unittest
from models import Style, Operation
from services.line_balancing_service import balance_line


class TestLineBalancing(unittest.TestCase):

    def setUp(self):
        self.style = Style(
            style_number="ST-TEST",
            description="Test T-Shirt",
            garment_type="T-Shirt",
            operations=[
                Operation("Shoulder join", "SSa", 0.45, "overlock"),
                Operation("Neck binding", "BSa", 0.60, "flatlock"),
                Operation("Sleeve attach", "SSa", 0.80, "overlock"),
                Operation("Side seam", "SSa", 0.55, "overlock"),
                Operation("Hem bottom", "EFb", 0.40, "coverstitch"),
                Operation("Hem sleeve", "EFb", 0.35, "coverstitch"),
                Operation("Label attach", "LSa", 0.25, "lockstitch"),
            ]
        )

    def test_balance_returns_stations(self):
        stations, output = balance_line(self.style, num_operators=4)
        self.assertGreater(len(stations), 0)
        self.assertGreater(output, 0)

    def test_more_operators_more_output(self):
        _, output_4 = balance_line(self.style, num_operators=4)
        _, output_6 = balance_line(self.style, num_operators=6)
        self.assertGreater(output_6, output_4)

    def test_empty_style(self):
        empty = Style(style_number="EMPTY", description="", garment_type="T-Shirt")
        stations, output = balance_line(empty, num_operators=4)
        self.assertEqual(stations, [])
        self.assertEqual(output, 0)


if __name__ == "__main__":
    unittest.main()
