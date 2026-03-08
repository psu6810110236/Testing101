import unittest
from unittest import mock
import coe_number.funny_string as funny_string

class TestFunnyString(unittest.TestCase):
    
    def test_funnyString_should_return_funny(self):
        result = funny_string.funnyString("acxz")
        self.assertEqual(result, "Funny")

    def test_funnyString_should_return_not_funny(self):
        result = funny_string.funnyString("bcxz")
        self.assertEqual(result, "Not Funny")

    @mock.patch("coe_number.funny_string.fetch_string_from_db", return_value="lmnop")
    def test_process_funny_string_with_stub_funny(self, fetch_mock):
        result = funny_string.process_funny_string_record(1)
        self.assertEqual(result, "Funny")
        fetch_mock.assert_called_with(1)

    @mock.patch("coe_number.funny_string.fetch_string_from_db", return_value="abce")
    def test_process_funny_string_with_stub_not_funny(self, fetch_mock):
        result = funny_string.process_funny_string_record(2)
        self.assertEqual(result, "Not Funny")
        fetch_mock.assert_called_with(2)

    def test_fetch_string_from_db_real_call(self):
        result = funny_string.fetch_string_from_db(99)
        self.assertIsNone(result)
