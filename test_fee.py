import unittest

from fee import calculate_fee


class TestFee(unittest.TestCase):
    def test_express_fee(self):
        self.assertEqual(calculate_fee("express", 2), 400)

    def test_standard_fee(self):
        self.assertEqual(calculate_fee("standard", 3), 300)


    def test_invalid_input_raises(self):
        with self.assertRaises(ValueError):
            calculate_fee("unknown", 1)
        with self.assertRaises(ValueError):
            calculate_fee("standard", -1)

    def test_zero_quantity(self):
        self.assertEqual(calculate_fee("standard", 0), 0)

if __name__ == "__main__":
    unittest.main()
