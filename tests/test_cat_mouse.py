import unittest
import coe_number.cat_mouse as cm

class TestCatMouse(unittest.TestCase):
    def test_cat_b_wins(self):
        self.assertEqual(cm.cat_and_mouse(1, 2, 3), "Cat B")
    def test_mouse_escapes(self):
        self.assertEqual(cm.cat_and_mouse(1, 3, 2), "Mouse C")
    def test_cat_a_wins(self):
        self.assertEqual(cm.cat_and_mouse(5, 10, 6), "Cat A")