import unittest
from unittest import mock
import coe_number.guess_number as gn

class TestGuessNumber(unittest.TestCase):
    @mock.patch("random.randint", return_value=5)
    def test_guess_int_stub(self, mock_randint):
        self.assertEqual(gn.guess_int(1, 10), 5)
        mock_randint.assert_called_once_with(1, 10)

    @mock.patch("random.uniform", return_value=5.5)
    def test_guess_float_stub(self, mock_uniform):
        self.assertEqual(gn.guess_float(1.0, 10.0), 5.5)
        mock_uniform.assert_called_once_with(1.0, 10.0)