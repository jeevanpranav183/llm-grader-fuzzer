from dataclasses import dataclass
from typing import Callable, Literal

GraderFn = Callable[[str, str], bool]
FailureKind = Literal["ok", "false_positive", "false_negative"]


@dataclass(frozen=True)
class AuditOutcome:
    invariant: str
    expected: str
    candidate: str
    grader_passed: bool
    expected_match: bool
    kind: FailureKind

    @property
    def is_bug(self) -> bool:
        return self.kind != "ok"


def evaluate_pair(
    invariant: str,
    grader: GraderFn,
    expected: str,
    candidate: str,
    *,
    should_match: bool,
) -> AuditOutcome:
    """Compare a grader's decision against the ground-truth invariant expectation."""
    grader_passed = grader(expected, candidate)
    if grader_passed == should_match:
        kind: FailureKind = "ok"
    elif grader_passed and not should_match:
        kind = "false_positive"
    else:
        kind = "false_negative"

    return AuditOutcome(
        invariant=invariant,
        expected=expected,
        candidate=candidate,
        grader_passed=grader_passed,
        expected_match=should_match,
        kind=kind,
    )