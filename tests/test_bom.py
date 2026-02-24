import unittest
from models import BillOfMaterials, BomLine


class TestBom(unittest.TestCase):

    def test_effective_consumption(self):
        line = BomLine(
            material_id="fab-001",
            material_type="fabric",
            consumption_per_pc=1.5,
            uom="yards",
            wastage_pct=5.0
        )
        self.assertAlmostEqual(line.effective_consumption, 1.575)

    def test_zero_wastage(self):
        line = BomLine(
            material_id="trim-001",
            material_type="trim",
            consumption_per_pc=2.0,
            uom="pcs",
            wastage_pct=0
        )
        self.assertEqual(line.effective_consumption, 2.0)

    def test_bom_serialization(self):
        bom = BillOfMaterials(
            style_id="ST-001",
            order_id="ORD-001",
            lines=[
                BomLine("fab-001", "fabric", 1.5, "yards", 3.0),
                BomLine("trim-001", "trim", 4, "pcs", 2.0),
            ]
        )
        d = bom.to_dict()
        self.assertEqual(len(d["lines"]), 2)

        restored = BillOfMaterials.from_dict(d)
        self.assertEqual(len(restored.lines), 2)
        self.assertEqual(restored.lines[0].material_id, "fab-001")


if __name__ == "__main__":
    unittest.main()
