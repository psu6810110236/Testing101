import unittest
import coe_number.staircase as sc

class TestStaircase(unittest.TestCase):
    def test_staircase_n2(self):
        n, pattern = 2, '#'
        expected = " #\n##"
        result = sc.staircase(n, pattern)
        self.assertEqual(result, expected)

    def test_staircase_out_of_range(self):
        self.assertEqual(sc.staircase(31, '#'), "Out of range")