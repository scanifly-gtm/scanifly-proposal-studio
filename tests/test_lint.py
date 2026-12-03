"""Regression tests for scripts/lint_page.py. Run: python3 -m unittest discover tests"""
import subprocess
import sys
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINT = ROOT / "skills" / "scanifly-proposal-studio" / "scripts" / "lint_page.py"
FIX = Path(__file__).resolve().parent / "fixtures"


def run(fixture, *extra):
    out = subprocess.run([sys.executable, "-I", str(LINT), str(FIX / fixture), "--json", *extra],
                         capture_output=True, text=True)
    findings = json.loads(out.stdout)[str(FIX / fixture)]
    return out.returncode, {f["rule"] for f in findings}, findings


class LintTests(unittest.TestCase):
    def test_slop_page_is_blocked(self):
        code, rules, _ = run("slop.html")
        self.assertEqual(code, 1)
        for rule in ["svg-stripped", "style-block", "gradient-text", "emoji-icon", "banned-claim",
                     "missing-unit", "tiny-text", "low-contrast", "gray-on-color", "side-tab",
                     "glow", "card-grid", "eyebrow-labels", "cliche", "stock-photo"]:
            self.assertIn(rule, rules, rule)

    def test_clean_page_passes(self):
        code, rules, findings = run("clean.html", "--palette", "#1f4fa3,#f2c230,#1d2433,#d9d6cf,#fbfaf7",
                                    "--fonts", "Archivo")
        self.assertEqual(code, 0, findings)
        self.assertNotIn("missing-unit", rules)
        self.assertNotIn("overused-font", rules)

    def test_regressions_from_live_build(self):
        code, rules, findings = run("regressions.html", "--brand-file", str(FIX / "brand.md"))
        self.assertEqual(code, 1)
        self.assertIn("external-css", rules)
        self.assertIn("iframe", rules)
        self.assertIn("brand-never-word", rules)
        no_default = [f for f in findings if f["rule"] == "css-token-no-default"]
        self.assertEqual(len(no_default), 1, no_default)  # only the bar without a default
        self.assertNotIn("missing-unit", rules)  # unit sits in the next span


if __name__ == "__main__":
    unittest.main()
