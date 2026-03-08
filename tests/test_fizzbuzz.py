import unittest
import coe_number.fizzbuzz as fb

class TestFizzBuzz(unittest.TestCase):
    def test_fizz(self):
        self.assertEqual(fb.fizzbuzz(3), "Fizz")
    def test_buzz(self):
        self.assertEqual(fb.fizzbuzz(5), "Buzz")
    def test_fizzbuzz(self):
        self.assertEqual(fb.fizzbuzz(15), "FizzBuzz")
    def test_none(self):
        self.assertEqual(fb.fizzbuzz(1), "None")