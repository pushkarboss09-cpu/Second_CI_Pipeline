import importlib

module = importlib.import_module("35_move_zeros")


def test_mixed_zeros():
    assert module.move_zeros([0, 1, 0, 3, 12]) == [1, 3, 12, 0, 0]


def test_all_zeros():
    assert module.move_zeros([0, 0, 0]) == [0, 0, 0]


def test_no_zeros():
    assert module.move_zeros([1, 2, 3]) == [1, 2, 3]


def test_empty_and_preserves_original():
    original = [0, 5, 0, 2]
    assert module.move_zeros(original) == [5, 2, 0, 0]
    assert original == [0, 5, 0, 2]
    assert module.move_zeros([]) == []
