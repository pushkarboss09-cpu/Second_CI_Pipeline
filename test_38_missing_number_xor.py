import importlib

module = importlib.import_module("38_missing_number_xor")


def test_missing_in_middle():
    assert module.find_missing_number([3, 0, 1]) == 2


def test_missing_at_end():
    assert module.find_missing_number([0, 1]) == 2


def test_missing_zero():
    assert module.find_missing_number([1]) == 0


def test_larger_list():
    assert module.find_missing_number([9, 6, 4, 2, 3, 5, 7, 0, 1]) == 8
