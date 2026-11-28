import unittest
from impl import moving_average


class Tests(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(moving_average([1, 2, 3, 4], 2), [1.5, 2.5, 3.5])

    def test_window_equals_length(self):
        self.assertEqual(moving_average([2, 4, 6], 3), [4.0])

    def test_window_longer_than_list(self):
        self.assertEqual(moving_average([1, 2], 3), [])

    def test_invalid_k(self):
        with self.assertRaises(ValueError):
            moving_average([1, 2], 0)
