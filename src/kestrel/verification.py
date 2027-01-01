"""Finding verification threshold and state helpers."""

MIN_REPRODUCTIONS_FOR_REPRODUCED = 2

def can_mark_reproduced(successful_reproduction_count: int) -> bool:
    """Count gate only; full implementation must validate ordered evidence records."""
    return successful_reproduction_count >= MIN_REPRODUCTIONS_FOR_REPRODUCED
