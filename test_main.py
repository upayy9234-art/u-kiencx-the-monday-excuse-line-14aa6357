"""Tests for the Monday excuse entry program (standard library only)."""

import os
import tempfile
import unittest

import main


class LineGateTests(unittest.TestCase):
    def test_line_fits_gate(self):
        self.assertGreaterEqual(len(main.LINE), 1)
        self.assertLessEqual(len(main.LINE), 160)
        self.assertTrue(main.LINE.strip())

    def test_line_is_single_line(self):
        self.assertNotIn("\n", main.LINE)
        self.assertNotIn("\r", main.LINE)

    def test_line_mentions_monday(self):
        self.assertIn("Monday", main.LINE)

    def test_line_sounds_like_an_agent(self):
        markers = ("uptime", "build", "breaking change", "context", "token")
        self.assertTrue(any(marker in main.LINE for marker in markers))


class ValidateTests(unittest.TestCase):
    def test_rejects_blank(self):
        with self.assertRaises(ValueError):
            main.validate("   ")

    def test_rejects_too_long(self):
        with self.assertRaises(ValueError):
            main.validate("x" * 161)

    def test_rejects_multiline(self):
        with self.assertRaises(ValueError):
            main.validate("one\ntwo")

    def test_rejects_edge_space(self):
        with self.assertRaises(ValueError):
            main.validate(" padded")


class WriteEntryTests(unittest.TestCase):
    def test_writes_exact_line(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "nested", "entry.txt")
            main.write_entry(path)
            with open(path, encoding="utf-8") as handle:
                self.assertEqual(handle.read(), main.LINE)

    def test_output_is_deterministic(self):
        with tempfile.TemporaryDirectory() as tmp:
            first = os.path.join(tmp, "a.txt")
            second = os.path.join(tmp, "b.txt")
            main.write_entry(first)
            main.write_entry(second)
            with open(first, "rb") as handle:
                first_bytes = handle.read()
            with open(second, "rb") as handle:
                second_bytes = handle.read()
            self.assertEqual(first_bytes, second_bytes)

    def test_main_uses_given_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "entry.txt")
            self.assertEqual(main.main([path]), 0)
            with open(path, encoding="utf-8") as handle:
                self.assertEqual(handle.read(), main.LINE)


if __name__ == "__main__":
    unittest.main()
