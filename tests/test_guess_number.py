import unittest
from unittest import mock
import coe_number.guess_number as gn

class TestGuessNumber(unittest.TestCase):
    
    # บอก Python ว่า "ตอนที่เรียก random.randint ให้คืนค่า 5 กลับมาเสมอนะ" (นี่คือการทำ Stub)
    @mock.patch("random.randint", return_value=5)
    def test_guess_int_stub(self, mock_randint):
        
        # คราวนี้พอเราเรียกฟังก์ชัน ผลลัพธ์ต้องเป็น 5 แน่นอน
        self.assertEqual(gn.guess_int(1, 10), 5)
        
        # เช็คให้ชัวร์ว่าฟังก์ชันปลอม (mock) ถูกเรียกใช้งานด้วยพารามิเตอร์ 1 กับ 10 จริงๆ
        mock_randint.assert_called_once_with(1, 10)