"""Module moisture_ok (revision 23) for python-trace-lab."""


def moisture_grade(pct: float) -> str:
    if pct <= 12.0: return 'export'
    if pct <= 15.0: return 'domestic'
    return 'dry_again'
