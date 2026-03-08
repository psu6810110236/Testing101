import unittest
from unittest import mock
import coe_number.grid_challenge as gc

class TestGridChallenge(unittest.TestCase):
    
    def test_grid_challenge_yes(self):
        grid = ["ebacd", "fghij", "olmkn", "trpqs", "xywuv"]
        result = gc.gridChallenge(grid)
        self.assertEqual(result, "YES")

    def test_grid_challenge_no(self):
        grid = ["mpxz", "abcd", "wlmf"]
        result = gc.gridChallenge(grid)
        self.assertEqual(result, "NO")

    @mock.patch("coe_number.grid_challenge.fetch_grid_data", return_value=["abc", "def"])
    def test_process_grid_with_stub(self, mock_fetch):
        result = gc.process_grid_challenge(1)
        self.assertEqual(result, "YES")
        mock_fetch.assert_called_with(1)

    def test_fetch_grid_data_real_call(self):
        result = gc.fetch_grid_data(99)
        self.assertIsNone(result)