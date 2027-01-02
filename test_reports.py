import unittest
from database import Malumot
from reports import summary

class ReportTests(unittest.TestCase):
    def test_empty_sales_and_inventory(self):
        db = Malumot()
        db.tex[0].miqdor = 0
        report = summary(db)
        self.assertEqual(report["gross_sales"], 0)
        self.assertEqual(report["units_sold"], 0)
        self.assertIn((db.tex[0].id, db.tex[0].nom, 0), report["low_stock"])
        self.assertEqual(report["inventory_value"], sum(p.narx*p.miqdor for p in db.tex))

    def test_aggregate_without_customer_data(self):
        db = Malumot()
        p = db.tex[0]
        self.assertTrue(db.sot_qil(p.id, 1, 2, "demo")[0])
        report = summary(db)
        self.assertEqual(report["top_products"], [(p.id, 2, 2*p.narx)])
        self.assertEqual(report["gross_sales"], 2*p.narx)
        self.assertEqual(report["units_sold"], 2)

    def test_invalid_threshold(self):
        with self.assertRaises(ValueError):
            summary(Malumot(), -1)
