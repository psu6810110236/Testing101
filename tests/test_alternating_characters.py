import unittest
from unittest import mock
import coe_number.alternating_characters as alt_char

class TestAlternatingCharacters(unittest.TestCase):
    
    def test_no_deletions_needed(self):
        result = alt_char.alternatingCharacters("ABABABA")
        self.assertEqual(result, 0)

    def test_all_same_characters(self):
        result = alt_char.alternatingCharacters("AAAA")
        self.assertEqual(result, 3)

    @mock.patch("coe_number.alternating_characters.fetch_string_from_api", return_value="AABAAB")
    def test_process_record_with_stub(self, mock_fetch):
        result = alt_char.process_alternating_record(1)
        self.assertEqual(result, 2)
        mock_fetch.assert_called_with(1)

    def test_fetch_string_real_call(self):
        result = alt_char.fetch_string_from_api(99)
        self.assertIsNone(result)