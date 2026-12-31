import unittest
from database import Malumot

class StoreTests(unittest.TestCase):
    def setUp(self):
        self.db = Malumot()
        self.item = self.db.tex[0]

    def test_positive_quantity_required(self):
        stock = self.item.miqdor
        for qty in (0, -1, 1.5, True):
            self.assertFalse(self.db.sav.qush(self.item, qty)[0])
            self.assertFalse(self.db.sot_qil(self.item.id, 1, qty, "test")[0])
        self.assertEqual(self.item.miqdor, stock)
        self.assertEqual(self.db.sot, [])

    def test_cart_quantity_validation(self):
        self.assertTrue(self.db.sav.qush(self.item, 1)[0])
        self.assertFalse(self.db.sav.son_uzgart(self.item.id, 0)[0])
        self.assertFalse(self.db.sav.son_uzgart(self.item.id, self.item.miqdor + 1)[0])
        self.assertEqual(self.db.sav.kur()[0].son, 1)

    def test_atomic_cart_validation(self):
        first, second = self.db.tex[:2]
        self.db.sav.qush(first, 1)
        self.db.sav.qush(second, 1)
        second.miqdor = 0
        stock = first.miqdor
        self.assertFalse(self.db.savat_sot(1, "test")[0])
        self.assertEqual(first.miqdor, stock)
        self.assertEqual(self.db.sot, [])
        second.miqdor = 1
        self.assertTrue(self.db.savat_sot(1, "test")[0])
        self.assertEqual(len(self.db.sot), 2)
