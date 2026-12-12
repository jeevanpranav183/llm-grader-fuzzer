from decimal import Decimal, InvalidOperation


def add_thousands_commas(value: str) -> str:
    stripped = value.strip()
    if "," in stripped:
        return stripped.replace(",", "")
    sign = ""
    body = stripped
    if body.startswith(("+", "-")):
        sign, body = body[0], body[1:]
    if "." in body:
        whole, frac = body.split(".", 1)
        if whole.isdigit():
            return f"{sign}{int(whole):,}.{frac}"
        return value
    if body.isdigit():
        return f"{sign}{int(body):,}"
    return value


def flip_sign(value: str) -> str:
    s = value.strip()
    if not s:
        return s
    if s.startswith("-"):
        return s[1:]
    if s.startswith("+"):
        return "-" + s[1:]
    return "-" + s


def shift_decimal(value: str, places: int = 1) -> str:
    s = value.strip()
    try:
        dec = Decimal(s.replace(",", ""))
    except InvalidOperation:
        return value
    shifted = dec.scaleb(places)
    return format(shifted, "f")


def pad_whitespace(value: str, prefix: str = "  ", suffix: str = " \n") -> str:
    return f"{prefix}{value}{suffix}"