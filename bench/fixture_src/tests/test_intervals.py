import pytest

from intervals import merge_intervals


def test_empty_input():
    assert merge_intervals([]) == []


def test_single_interval():
    assert merge_intervals([(1, 4)]) == [(1, 4)]


def test_separate_intervals_stay_separate():
    assert merge_intervals([(1, 2), (3, 4)]) == [(1, 2), (3, 4)]


def test_overlapping_intervals():
    assert merge_intervals([(1, 4), (3, 6)]) == [(1, 6)]


def test_touching_intervals():
    assert merge_intervals([(1, 3), (3, 5)]) == [(1, 5)]


def test_nested_interval():
    assert merge_intervals([(1, 10), (3, 4), (5, 6)]) == [(1, 10)]


def test_unsorted_input():
    assert merge_intervals([(8, 9), (1, 3), (2, 5)]) == [(1, 5), (8, 9)]


def test_negative_numbers():
    assert merge_intervals([(-5, -2), (-3, 1), (4, 6)]) == [(-5, 1), (4, 6)]


def test_duplicates():
    assert merge_intervals([(2, 3), (2, 3), (2, 3)]) == [(2, 3)]


def test_zero_length_interval():
    assert merge_intervals([(5, 5), (1, 2)]) == [(1, 2), (5, 5)]


def test_input_is_not_modified_and_tuples_are_returned():
    data = [[4, 6], [1, 5]]
    assert merge_intervals(data) == [(1, 6)]
    assert data == [[4, 6], [1, 5]]


def test_reversed_interval_is_rejected():
    with pytest.raises(ValueError):
        merge_intervals([(1, 2), (6, 3)])
