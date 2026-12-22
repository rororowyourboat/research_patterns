"""Sensitivity analysis for simple rational and formatting differences."""
from fractions import Fraction
from pathlib import Path
import re
import sys

from prm_audit import compare, deduplicate, read


def normalize(text):
    """Conservative syntax rules only. No eval, unit inference or symbolic solver."""
    s = text.strip()
    if s.startswith("$") and s.endswith("$") and s.count("$") == 2:
        s = s[1:-1].strip()
    # Accept common one-token and braced signed integer TeX fractions.
    tex = re.fullmatch(
        r"([+-]?)\\(?:d|t)?frac\s*(?:\{(-?[0-9]+)\}|([0-9]))\s*"
        r"(?:\{(-?[0-9]+)\}|([0-9]))", s)
    if tex:
        sign, a, b, c, d = tex.groups()
        if int(c or d):
            factor = -1 if sign == "-" else 1
            return Fraction(factor * int(a or b), int(c or d))
    if re.fullmatch(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+|[0-9]+/[0-9]+)", s):
        try:
            return Fraction(s)
        except (ValueError, ZeroDivisionError):
            pass
    return s


def normalized(items, vote=True, grade=True):
    # Keep exactly the original candidate bank, including distinct raw expressions.
    for question, label in items:
        q = question.copy()
        answer = q["pre_generated_answer"]
        truth = q["ground_truth_answer"]
        q["vote_key"] = normalize(answer) if vote else answer
        q["grade_key"] = (normalize(answer) == normalize(truth)) if grade else answer == truth
        yield q, label


if __name__ == "__main__":
    items = list(deduplicate(read(Path(sys.argv[1]))))
    for change_vote, change_grade in [(False, True), (True, True)]:
        print("Normalized grading, normalized vote" if change_vote
              else "Normalized grading, literal vote")
        bank = list(normalized(items, change_vote, change_grade))
        print("Additional matches", sum(q["grade_key"] and
              q["pre_generated_answer"] != q["ground_truth_answer"] for q, _ in bank))
        compare(bank)
