import unittest
from impl import merge_intervals


class Tests(unittest.TestCase):
    def test_sorted_input(self):
        self.assertEqual(merge_intervals([[1, 3], [2, 4], [6, 7]]), [[1, 4], [6, 7]])

    def test_unsorted_input(self):
        self.assertEqual(merge_intervals([[5, 6], [1, 3], [2, 4]]), [[1, 4], [5, 6]])

    def test_touching(self):
        self.assertEqual(merge_intervals([[1, 2], [2, 3]]), [[1, 3]])

    def test_empty(self):
        self.assertEqual(merge_intervals([]), [])
