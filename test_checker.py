import unittest
from palindrome_anagram import is_palindrome, is_anagram


class TestPalindrome(unittest.TestCase):
    def test_simple_palindrome(self):
        self.assertTrue(is_palindrome("racecar"))

    def test_phrase_with_punctuation(self):
        self.assertTrue(is_palindrome("A man, a plan, a canal: Panama"))

    def test_not_palindrome(self):
        self.assertFalse(is_palindrome("hello"))

    def test_single_letter_edge_case(self):
        self.assertTrue(is_palindrome("a"))


class TestAnagram(unittest.TestCase):
    def test_basic_anagram(self):
        self.assertTrue(is_anagram("listen", "silent"))

    def test_case_and_spaces_ignored(self):
        self.assertTrue(is_anagram("Dormitory", "Dirty room"))

    def test_not_anagram(self):
        self.assertFalse(is_anagram("hello", "world"))

    def test_same_letters_different_counts(self):
        self.assertFalse(is_anagram("aab", "abb"))


if __name__ == "__main__":
    unittest.main()