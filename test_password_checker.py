"""
Tests for PasswordChecker — unittest compatible.
Run: python -m unittest discover tests/
"""
import sys, os, tempfile, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from modules.password_checker import PasswordChecker

class TestPasswordChecker(unittest.TestCase):

    def setUp(self):
        self.c = PasswordChecker()

    def test_charset_lowercase(self):
        self.assertEqual(self.c._charset_size("abc"), 26)

    def test_charset_uppercase(self):
        self.assertEqual(self.c._charset_size("ABC"), 26)

    def test_charset_digits(self):
        self.assertEqual(self.c._charset_size("123"), 10)

    def test_charset_full(self):
        self.assertEqual(self.c._charset_size("Abc1!"), 94)

    def test_entropy_longer_is_higher(self):
        self.assertGreater(self.c._entropy("abcdef", 26), self.c._entropy("abc", 26))

    def test_entropy_wider_charset_is_higher(self):
        self.assertGreater(self.c._entropy("abc", 94), self.c._entropy("abc", 26))

    def test_strong_password_all_checks_pass(self):
        ch = self.c._checks("Tr0ub4dor&3_secureX!")
        for key in ["length_8","length_12","uppercase","lowercase","digits","symbols","no_common","no_repeat"]:
            self.assertTrue(ch[key], f"Check failed: {key}")

    def test_common_password_flagged(self):
        self.assertFalse(self.c._checks("password")["no_common"])

    def test_sequence_detected(self):
        self.assertFalse(self.c._checks("abc12345")["no_sequence"])

    def test_repeat_detected(self):
        self.assertFalse(self.c._checks("aaabbb")["no_repeat"])

    def test_short_password_flags_length(self):
        ch = self.c._checks("Hi1!")
        self.assertFalse(ch["length_8"])
        self.assertFalse(ch["length_12"])

    def test_strong_score_above_80(self):
        ch = self.c._checks("Tr0ub4dor&3_secureX!")
        ent = self.c._entropy("Tr0ub4dor&3_secureX!", 94)
        score, grade, _ = self.c._score(ch, ent)
        self.assertGreaterEqual(score, 80)
        self.assertIn("STRONG", grade)

    def test_weak_score_below_50(self):
        ch = self.c._checks("abc")
        ent = self.c._entropy("abc", 26)
        score, _, _ = self.c._score(ch, ent)
        self.assertLess(score, 50)

    def test_human_time_instant(self):
        self.assertEqual(self.c._human_time(0.1), "< 1 second")

    def test_human_time_seconds(self):
        self.assertIn("second", self.c._human_time(30))

    def test_human_time_minutes(self):
        self.assertIn("minute", self.c._human_time(120))

    def test_human_time_centuries(self):
        self.assertIn("centur", self.c._human_time(1e15))

    def test_output_file(self):
        with tempfile.TemporaryDirectory() as d:
            out = os.path.join(d, "pwd_report.txt")
            self.c.analyse("Tr0ub4dor&3!", output_file=out)
            self.assertTrue(os.path.exists(out))
            self.assertIn("score", open(out).read().lower())

if __name__ == "__main__":
    unittest.main()
