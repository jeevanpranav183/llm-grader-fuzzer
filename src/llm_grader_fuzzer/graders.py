from decimal import Decimal, InvalidOperation


def strict_string_grader(expected: str, candidate: str) -> bool:
    return expected.strip() == candidate.strip()


def naive_numeric_grader(expected: str, candidate: str) -> bool:
    """Intentionally flawed grader: strips commas, signs, and whitespace naively."""
    clean_exp = expected.replace(",", "").lstrip("-+").strip()
    clean_cand = candidate.replace(",", "").lstrip("-+").strip()
    return clean_exp == clean_cand


def decimal_aware_numeric_grader(expected: str, candidate: str) -> bool:
    """Reference numeric grader that preserves sign and decimal value."""
    try:
        exp_val = Decimal(expected.replace(",", "").strip())
        cand_val = Decimal(candidate.replace(",", "").strip())
    except InvalidOperation:
        return False
    return exp_val == cand_val