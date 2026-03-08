from coe_number.number_utils import is_prime_list
import unittest

class PrimeListTest(unittest.TestCase):
    def test_give_1_2_3_is_prime(self):
        prime_list = [1, 2, 3]
        is_prime = is_prime_list(prime_list)
        self.assertFalse(is_prime)

    def test_give_prime_numbers(self):
        self.assertTrue(is_prime_list([2, 3, 5, 7, 11]))

    def test_give_non_prime_mixed(self):
        self.assertFalse(is_prime_list([2, 4, 5]))

    def test_give_large_prime(self):
        self.assertTrue(is_prime_list([13, 17, 19]))

    def test_empty_list(self):
        self.assertTrue(is_prime_list([]))