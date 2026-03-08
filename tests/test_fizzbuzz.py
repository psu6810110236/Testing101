import unittest
import coe_number.fizzbuzz as fb # Import โค้ดหลักของเราเข้ามา

class TestFizzBuzz(unittest.TestCase):
    
    # Test case 1: หาร 3 ลงตัว
    def test_fizz(self):
        self.assertEqual(fb.fizzbuzz(3), "Fizz")
        
    # Test case 2: หาร 5 ลงตัว
    def test_buzz(self):
        self.assertEqual(fb.fizzbuzz(5), "Buzz")
        
    # Test case 3: หารทั้ง 3 และ 5 ลงตัว
    def test_fizzbuzz(self):
        self.assertEqual(fb.fizzbuzz(15), "FizzBuzz")
        
    # Test case 4: กรณีที่ไม่เข้าเงื่อนไขเลย (Edge case/ความหลากหลาย)
    def test_none(self):
        self.assertEqual(fb.fizzbuzz(1), "None")
        self.assertEqual(fb.fizzbuzz(-1), "None")