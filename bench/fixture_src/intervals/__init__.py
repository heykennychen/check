"""Helpers for numeric intervals."""


def merge_intervals(intervals):
    """Merge overlapping or touching closed intervals.

    Args:
        intervals: an iterable of (start, end) pairs of numbers. Order does not matter.

    Returns:
        A list of (start, end) tuples sorted by start, in which no two intervals
        overlap or touch. Intervals touch when one ends exactly where another starts,
        so (1, 3) and (3, 5) become (1, 5), while (1, 2) and (3, 4) stay separate.

    Raises:
        ValueError: if any interval has start > end.

    The input must not be modified.
    """
    raise NotImplementedError
