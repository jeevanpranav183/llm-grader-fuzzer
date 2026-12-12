def add_thousands_commas(value: str) -> str:
    return value.replace(",", "") if "," in value else (
        f"{int(value):,}" if value.strip().lstrip("-").isdigit() else value
    )


def flip_sign(value: str) -> str:
    s = value.strip()
    if s.startswith("-"):
        return s[1:]
    if s.startswith("+"):
        return "-" + s[1:]
    return "-" + s