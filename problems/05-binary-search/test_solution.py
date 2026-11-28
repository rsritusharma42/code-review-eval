import unittest
from impl import binary_search


class Tests(unittest.TestCase):
    def test_found_middle(self):
        self.assertEqual(binary_search([1, 3, 5, 7, 9], 5), 2)

    def test_found_last(self):
        self.assertEqual(binary_search([1, 3, 5], 5), 2)

    def test_single_element(self):
        self.assertEqual(binary_search([7], 7), 0)

    def test_missing(self):
        self.assertEqual(binary_search([1, 3, 5], 4), -1)
        self.assertEqual(binary_search([], 1), -1)
