import unittest
from unittest import mock
import coe_number.two_characters as tc

class TestTwoCharacters(unittest.TestCase):

    def test_alternate_valid(self):
        result = tc.alternate("beabeefeab")
        self.assertEqual(result, 5)

    def test_alternate_invalid_or_short(self):
        result = tc.alternate("a")
        self.assertEqual(result, 0)

    @mock.patch("coe_number.two_characters.fetch_raw_string", return_value="abaacdabd")
    def test_process_with_stub(self, mock_fetch):
        result = tc.process_two_characters(1)
        self.assertEqual(result, 4)
        mock_fetch.assert_called_with(1)

    def test_fetch_raw_string_real_call(self):
        result = tc.fetch_raw_string(99)
        self.assertIsNone(result)