"""Tests for the safe counterpart in app.py. Run: python -m unittest -v"""

import unittest

from app import add, greet


class TestAdd(unittest.TestCase):
    def test_adds_numbers(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(1.5, 2.5), 4.0)
        self.assertEqual(add(-1, 1), 0)

    def test_rejects_booleans(self):
        with self.assertRaises(TypeError):
            add(True, 1)

    def test_rejects_non_numbers(self):
        with self.assertRaises(TypeError):
            add("1", 2)
        with self.assertRaises(TypeError):
            add(1, None)


class TestGreet(unittest.TestCase):
    def test_greets_by_name(self):
        self.assertEqual(greet("Ada"), "Hello, Ada")

    def test_strips_surrounding_whitespace(self):
        self.assertEqual(greet("  Ada  Lovelace "), "Hello, Ada Lovelace")

    def test_rejects_empty_name(self):
        with self.assertRaises(ValueError):
            greet("   ")

    def test_rejects_non_string(self):
        with self.assertRaises(TypeError):
            greet(None)
        with self.assertRaises(TypeError):
            greet(42)


if __name__ == "__main__":
    unittest.main()
