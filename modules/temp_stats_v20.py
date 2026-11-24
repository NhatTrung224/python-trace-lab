"""Module temp_stats (revision 20) for python-trace-lab."""


def temp_range_ok(readings: list[float], lo: float = 2.0, hi: float = 8.0) -> bool:
    return bool(readings) and all(lo <= t <= hi for t in readings)
