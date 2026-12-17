import importlib

module = importlib.import_module("37_rotate_string")


def test_rotate_right():
    assert module.rotate_string("abcdef", 2) == "efabcd"


def test_rotate_k_larger_than_length():
    assert module.rotate_string("abcdef", 8) == "efabcd"


def test_rotate_negative_left():
    assert module.rotate_string("abcdef", -1) == "bcdefa"


def test_empty_and_zero():
    assert module.rotate_string("", 3) == ""
    assert module.rotate_string("abc", 0) == "abc"
