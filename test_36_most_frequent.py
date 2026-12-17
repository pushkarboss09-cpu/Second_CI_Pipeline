import importlib
import pytest

module = importlib.import_module("36_most_frequent")


def test_numbers_most_frequent():
    assert module.most_frequent([1, 3, 2, 1, 4, 1]) == 1


def test_strings_most_frequent():
    assert module.most_frequent(["a", "b", "a", "c", "a"]) == "a"


def test_single_element():
    assert module.most_frequent([7]) == 7


def test_empty_raises_value_error():
    with pytest.raises(ValueError):
        module.most_frequent([])
