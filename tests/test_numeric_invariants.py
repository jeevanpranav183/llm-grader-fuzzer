from decimal import Decimal
from hypothesis import given, strategies as st
from llm_grader_fuzzer.graders import (
    decimal_aware_numeric_grader,
    naive_numeric_grader,
    strict_string_grader,
)
from llm_grader_fuzzer.mutators import (
    add_thousands_commas,
    flip_sign,
    pad_whitespace,
    shift_decimal,
)


def test_thousands_comma_equivalence():
    assert decimal_aware_numeric_grader("10000", add_thousands_commas("10000")) is True
    assert strict_string_grader("10000", add_thousands_commas("10000")) is False


@given(st.integers(min_value=1, max_value=10_000_000))
def test_sign_flip_is_rejected_by_decimal_aware_grader(n: int):
    positive = str(n)
    negative = flip_sign(positive)
    assert decimal_aware_numeric_grader(positive, negative) is False
    # Naive grader fails this invariant (false positive)
    assert naive_numeric_grader(positive, negative) is True


@given(
    st.decimals(
        min_value=Decimal("0.01"),
        max_value=Decimal("9999.99"),
        places=2,
        allow_nan=False,
        allow_infinity=False,
    )
)
def test_decimal_shift_changes_value(val: Decimal):
    original = format(val, "f")
    shifted = shift_decimal(original, places=1)
    assert decimal_aware_numeric_grader(original, shifted) is False


@given(st.integers(min_value=-100_000, max_value=100_000))
def test_whitespace_invariance_on_decimal_aware_grader(n: int):
    raw = str(n)
    padded = pad_whitespace(add_thousands_commas(raw))
    assert decimal_aware_numeric_grader(raw, padded) is True