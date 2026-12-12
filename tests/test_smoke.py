from hypothesis import given, strategies as st
from llm_grader_fuzzer.graders import naive_numeric_grader
from llm_grader_fuzzer.mutators import flip_sign


def test_comma_equivalence_smoke():
    assert naive_numeric_grader("10000", "10,000") is True


@given(st.integers(min_value=1, max_value=1000))
def test_sign_flip_property_smoke(n: int):
    expected = f"-{n}"
    flipped = flip_sign(expected)
    # Naive numeric grader wrongly treats flipped sign as matching
    assert naive_numeric_grader(expected, flipped) is True