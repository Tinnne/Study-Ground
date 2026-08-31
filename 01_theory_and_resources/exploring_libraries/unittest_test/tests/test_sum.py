"""  """
import unittest
from fractions import Fraction

from my_sum import sum


class TestSum(unittest.TestCase):
    def test_list_int(self):
        """ Test sum a list of integers. """

        data = [1, 2, 3]
        result = sum(data)
        self.assertEqual(result, 6)

    def test_negative_sum(self):
        """ Test negative inputs. """
        data = [-1, 1, -2]
        result = sum(data)
        self.assertEqual(result, -2)

    def test_sum(self):
        """ Test sum results. """
        data = [1, 2, 3, 4, 4]
        result = sum(data)
        self.assertEqual(result, 14)

    def test_list_fraction(self):
        """ Test sum a list of fractions """
        data = [Fraction(1, 4), Fraction(1, 4), Fraction(2, 5), Fraction(1, 10)]
        result = sum(data)
        self.assertEqual(result, 1)

    def test_bad_type(self):
        data = "12, 12"
        with self.assertRaises(TypeError):
            result = sum(data)

if __name__ == "__main__":
    unittest.main()
