import unittest
from unittest import mock
import coe_number.caesar_cipher as cc

class TestCaesarCipher(unittest.TestCase):
    
    def test_caesar_cipher_normal(self):
        result = cc.caesarCipher("middle-Outz", 2)
        self.assertEqual(result, "okffng-Qwvb")

    def test_caesar_cipher_large_k(self):
        result = cc.caesarCipher("Hello_World!", 87)
        self.assertEqual(result, "Pelqv_Oveyk!")

    @mock.patch("coe_number.caesar_cipher.get_shift_key", return_value=3)
    def test_process_with_stub(self, mock_get_key):
        result = cc.process_caesar_cipher("abc", 1)
        
        self.assertEqual(result, "def")
        mock_get_key.assert_called_with(1)

    def test_get_shift_key_real_call(self):
        result = cc.get_shift_key(99)
        self.assertIsNone(result)