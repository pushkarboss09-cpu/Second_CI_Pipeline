import importlib

module = importlib.import_module("34_check_sorted")


def test_sorted_list():
    assert module.is_sorted([1, 2, 3, 4]) is True


def test_sorted_with_duplicates():
    assert module.is_sorted([1, 2, 2, 5]) is True


def test_unsorted_list():
    assert module.is_sorted([1, 3, 2]) is False


def test_empty_and_single():
    assert module.is_sorted([]) is True
    assert module.is_sorted([42]) is True
