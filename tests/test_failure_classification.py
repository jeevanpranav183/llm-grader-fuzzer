from hypothesis import given, strategies as st
from llm_grader_fuzzer.graders import (
    decimal_aware_numeric_grader,
    naive_numeric_grader,
    strict_string_grader,
)
from llm_grader_fuzzer.invariants import evaluate_pair
from llm_grader_fuzzer.mutators import add_thousands_commas, flip_sign, shift_decimal


def test_classifies_strict_grader_comma_rejection_as_false_negative():
    mutated = add_thousands_commas("10000")
    outcome = evaluate_pair(
        "thousands_comma_equivalence",
        strict_string_grader,
        "10000",
        mutated,
        should_match=True,
    )
    assert outcome.kind == "false_negative"
    assert outcome.is_bug is True


@given(st.integers(min_value=1, max_value=10_000_000))
def test_classifies_naive_grader_sign_flip_as_false_positive(n: int):
    pos = str(n)
    neg = flip_sign(pos)
    outcome = evaluate_pair(
        "sign_sensitivity",
        naive_numeric_grader,
        pos,
        neg,
        should_match=False,
    )
    assert outcome.kind == "false_positive"
    assert outcome.is_bug is True

def test_decimal_shift_is_rejected_by_both_numeric_graders():
    shifted = shift_decimal("1.8", places=1)
    naive_outcome = evaluate_pair(
        "decimal_magnitude_sensitivity",
        naive_numeric_grader,
        "1.8",
        shifted,
        should_match=False,
    )
    assert naive_outcome.kind == "ok"
    assert decimal_aware_numeric_grader("1.8", shifted) is False