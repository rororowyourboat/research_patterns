"""Synthetic tests of observable handoffs in Unified v3's contract example."""
from dataclasses import dataclass
from itertools import product

# Deliberately artificial facts. This toy has no natural-language legal reasoning.
MASTER = "master"
AMENDMENT = "amendment"
SCHEDULE = "sow-4"
REGISTER = frozenset((MASTER, AMENDMENT, SCHEDULE))
INTENT = "breach"
STAGES = ("intent", "scope", "retrieval", "inference", "format")


@dataclass(frozen=True)
class Case:
    route: str
    planned: frozenset[str]
    retrieved: frozenset[str]
    caveat: bool
    citations: frozenset[str]


def produce(faults):
    """I chooses a route. II lists records. III fetches them. IV infers. V cites."""
    route = "convenience" if "intent" in faults else INTENT
    planned = REGISTER - {SCHEDULE} if "scope" in faults else REGISTER
    retrieved = planned - {SCHEDULE} if "retrieval" in faults else planned
    caveat = SCHEDULE in retrieved and "inference" not in faults
    citations = frozenset() if "format" in faults else retrieved
    return Case(route, planned, retrieved, caveat, citations)


def diagnose(case, manifest):
    """Check only available artifacts. The injection labels are never passed here."""
    failures = set()
    if case.route != INTENT:
        failures.add("intent")
    if not manifest.issubset(case.planned):
        failures.add("scope")
    if not case.planned.issubset(case.retrieved):
        failures.add("retrieval")
    if (SCHEDULE in case.retrieved) != case.caveat:
        failures.add("inference")
    if not case.citations or case.citations != case.retrieved:
        failures.add("format")
    return failures


def approved(case, policy):
    manifest = REGISTER if policy == "independent" else case.planned
    issues = diagnose(case, manifest)
    if policy == "schema":
        return "format" not in issues
    if policy not in ("local", "independent"):
        raise ValueError(policy)
    return not issues


def enumerate_cases():
    for bits in product((False, True), repeat=len(STAGES)):
        faults = {stage for stage, on in zip(STAGES, bits) if on}
        yield faults, produce(faults)


if __name__ == "__main__":
    cases = list(enumerate_cases())
    print("Accepted cases out of 32 synthetic configurations")
    for policy in ("schema", "local", "independent"):
        accepted = [sorted(f) for f, c in cases if approved(c, policy)]
        print(policy, len(accepted), "with faults", sum(bool(f) for f in accepted))
    for stage in STAGES:
        c = produce({stage})
        print(stage, "passes", [p for p in ("schema", "local", "independent")
                               if approved(c, p)])
