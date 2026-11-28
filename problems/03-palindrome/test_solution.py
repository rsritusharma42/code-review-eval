import unittest
from impl import is_palindrome


class Tests(unittest.TestCase):
    def test_sentence(self):
        self.assertTrue(is_palindrome("A man, a plan, a canal: Panama"))

    def test_digits_count(self):
        self.assertFalse(is_palindrome("1a2"))
        self.assertTrue(is_palindrome("12321"))
        self.assertFalse(is_palindrome("123"))

    def test_empty(self):
        self.assertTrue(is_palindrome(""))
