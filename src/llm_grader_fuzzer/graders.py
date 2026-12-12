def strict_string_grader(expected: str, candidate: str) -> bool:
    return expected.strip() == candidate.strip()


def naive_numeric_grader(expected: str, candidate: str) -> bool:
    """Intentionally flawed sample grader to test fuzzing invariants."""
    clean_exp = expected.replace(",", "").lstrip("-+").strip()
    clean_cand = candidate.replace(",", "").lstrip("-+").strip()
    return clean_exp == clean_cand