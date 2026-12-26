import unittest
from main import analyze


class Tests(unittest.TestCase):
    def test_speed(self):
        self.assertIn("00:00:00,800", analyze("1.25\n1\n00:00:01,000 --> 00:00:02,000\nA")["srt"])

    def test_zero(self):
        self.assertRaises(ValueError, analyze, "0")

    def test_bad(self):
        self.assertRaises(ValueError, analyze, "1.5")
