import unittest
from models import Order, ColorBreakdown, SizeQty
from services.packing_service import generate_packing


class TestPacking(unittest.TestCase):

    def setUp(self):
        self.order = Order(
            po_number="PO-TEST",
            buyer_id="B1",
            style_id="S1",
            colors=[
                ColorBreakdown(
                    color="Navy",
                    color_code="NVY",
                    sizes=[
                        SizeQty("S", 10),
                        SizeQty("M", 20),
                        SizeQty("L", 15),
                    ]
                )
            ]
        )

    def test_generates_cartons(self):
        cartons = generate_packing(self.order, pcs_per_carton=12)
        self.assertGreater(len(cartons), 0)

    def test_all_pieces_packed(self):
        cartons = generate_packing(self.order, pcs_per_carton=12)
        total = sum(c.total_pcs for c in cartons)
        self.assertEqual(total, 45)

    def test_carton_weight(self):
        cartons = generate_packing(self.order, pcs_per_carton=12, avg_weight_kg=0.3)
        for c in cartons:
            self.assertGreater(c.gross_weight_kg, c.net_weight_kg)

    def test_single_carton_small_order(self):
        small_order = Order(
            po_number="PO-SM",
            buyer_id="B1",
            style_id="S1",
            colors=[
                ColorBreakdown("Red", "RED", [SizeQty("M", 5)])
            ]
        )
        cartons = generate_packing(small_order, pcs_per_carton=12)
        self.assertEqual(len(cartons), 1)


if __name__ == "__main__":
    unittest.main()
