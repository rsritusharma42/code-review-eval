import unittest
from impl import word_freq


class Tests(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(word_freq("The cat the"), {"the": 2, "cat": 1})

    def test_calls_are_independent(self):
        word_freq("one two")
        self.assertEqual(word_freq("three"), {"three": 1})
