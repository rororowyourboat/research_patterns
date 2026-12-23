"""Replay selectors over all ordered samples from a hand-written patch bank."""
from collections import Counter
from itertools import product
from fractions import Fraction

# Multiplicity represents repeated proposals. It is an assumption, not model data.
BANK = ("floor", "floor", "floor", "correct", "correct", "special", "shift")
PATCHES = {
    "floor": lambda n: n // 2,
    "correct": lambda n: (n + 1) // 2,
    "special": lambda n: n // 2 + (n == 3),
    "shift": lambda n: n // 2 + 1,
}
SUITES = {
    "vote": (),
    "even": (0, 2, 4),
    "bug": (0, 2, 4, 3),
    "boundary": (0, 2, 4, 3, 1),
}
AUDIT = tuple(range(5, 32))


def passes(name, cases):
    return all(PATCHES[name](n) == len(range(1, n + 1, 2)) for n in cases)


def select(bank, eligible):
    # Counter breaks ties by first appearance. Empty survivor sets abstain.
    counts = Counter(name for name in bank if name in eligible)
    return counts.most_common(1)[0][0] if counts else None


def replay(n, bank=BANK):
    if n < 1 or not bank:
        raise ValueError("Need at least one draw and one candidate")
    valid = {name for name in bank if passes(name, AUDIT)}
    allowed = {label: {name for name in bank if passes(name, suite)}
               for label, suite in SUITES.items()}
    tallies = {key: Counter() for key in allowed}
    covered = 0
    for sample in product(bank, repeat=n):
        covered += bool(valid.intersection(sample))
        for label, eligible in allowed.items():
            chosen = select(sample, eligible)
            outcome = "skip" if chosen is None else "win" if chosen in valid else "loss"
            tallies[label][outcome] += 1
    total = len(bank) ** n
    return Fraction(covered, total), {
        key: tuple(Fraction(counts[outcome], total) for outcome in ("win", "loss", "skip"))
        for key, counts in tallies.items()
    }


if __name__ == "__main__":
    print(" N  coverage  selector     correct    wrong  abstain")
    for n in (1, 3, 5):
        coverage, stats = replay(n)
        for label, values in stats.items():
            print(f"{n:2} {float(coverage):9.2%}  {label:10}",
                  " ".join(f"{float(x):8.2%}" for x in values))
