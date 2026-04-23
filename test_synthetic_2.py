"""Regression test for replace function - items after matches are dropped."""
import more_itertools as mi


def test_replace_basic_removal():
    """Replacing matched items with empty substitutes should yield only
    non-matching items, but after upgrading, non-matching items adjacent
    to matches are silently dropped."""
    iterable = range(10)
    pred = lambda x: x % 2 == 0
    substitutes = []
    actual = list(mi.replace(iterable, pred, substitutes))
    expected = [1, 3, 5, 7, 9]
    assert actual == expected, f"Expected {expected}, got {actual}"
