import unittest
from fractions import Fraction
from attestation import REGISTER, SCHEDULE, approved, diagnose, enumerate_cases, produce
from notation import normalize
from prm_audit import deduplicate, weights
from packing.audit import score, UNIT
from selection import AUDIT, BANK, SUITES, replay, select


class Selection(unittest.TestCase):
    def test_notation(self):
        self.assertEqual(normalize(r"$\frac 59$"), normalize("5/9"))
        self.assertEqual(normalize(r"-\frac{4}{8}"), normalize("-.50"))
        self.assertEqual(normalize(".35625"), normalize("0.35625"))
        self.assertNotEqual(normalize("3 m"), normalize("3"))
        self.assertNotEqual(normalize("1, 2"), normalize("2, 1"))
        self.assertEqual(normalize("1/0"), "1/0")
        self.assertEqual(normalize("2**3"), "2**3")

    def test_coverage(self):
        for n in (1, 3, 5):
            coverage, stats = replay(n)
            self.assertEqual(coverage, 1 - Fraction(5, 7)**n)
            for win, loss, abstain in stats.values():
                self.assertEqual(win + loss + abstain, 1)
                self.assertLessEqual(win, coverage)
            self.assertEqual(stats["boundary"][0], coverage)
            self.assertEqual(stats["boundary"][1], 0)

    def test_tie_and_empty(self):
        self.assertEqual(select(["b", "a"], {"a", "b"}), "b")
        self.assertIsNone(select(BANK, set()))

    def test_no_leak(self):
        for cases in SUITES.values():
            self.assertTrue(set(AUDIT).isdisjoint(cases))

    def test_annotation_conflict(self):
        def row(reason, score):
            q = dict(problem="p", pre_generated_steps=["x"], pre_generated_answer="a",
                     pre_generated_verifier_score=score)
            return dict(question=q, label=dict(finish_reason=reason))
        rows = [row("give_up", 0), row("solution", 1)]
        [(q, label)] = deduplicate(rows)
        self.assertEqual(label, "solution")
        self.assertEqual(q["pre_generated_verifier_score"], 0.5)
        with self.assertRaises(ValueError):
            list(deduplicate(rows + [row("found_error", 0)]))

    def test_blind_tie_breaking(self):
        pool = [(dict(pre_generated_answer=a, pre_generated_verifier_score=s), label)
                for a, s, label in [("a", 1, "solution"), ("a", 0, "give_up"),
                                    ("b", 1, "found_error")]]
        self.assertEqual(weights(pool, "plurality"), [0.5, 0.5, 0])
        self.assertEqual(weights(pool, "verifier"), [0.5, 0, 0.5])


class Attestation(unittest.TestCase):
    def test_independent_manifest(self):
        cases = list(enumerate_cases())
        self.assertEqual(len(cases), 32)
        for faults, case in cases:
            self.assertEqual(approved(case, "independent"), not faults)

    def test_indistinguishable_evidence(self):
        scope = produce({"scope"})
        retrieval = produce({"retrieval"})
        self.assertEqual(scope.retrieved, retrieval.retrieved)
        self.assertEqual(scope.citations, retrieval.citations)
        self.assertEqual(scope.caveat, retrieval.caveat)
        self.assertEqual(diagnose(scope, REGISTER), {"scope"})
        self.assertEqual(diagnose(retrieval, REGISTER), {"retrieval"})
        self.assertFalse(diagnose(scope, REGISTER - {SCHEDULE}))

    def test_masked_fault(self):
        self.assertEqual(produce({"scope"}), produce({"scope", "inference"}))
        self.assertNotEqual(produce(set()), produce({"inference"}))


class DiskChecks(unittest.TestCase):
    def test_tangency(self):
        r = UNIT // 4
        self.assertEqual(score([[r, r, r], [3*r, r, r]]), 2*r)

    def test_invalid_disks(self):
        for disks in ([[2, 2, 3]], [[5, 5, 0]], [[3, 3, 2], [6, 3, 2]], [[2, 2, 1.0]]):
            with self.assertRaises(ValueError):
                score(disks)


if __name__ == "__main__":
    unittest.main()
