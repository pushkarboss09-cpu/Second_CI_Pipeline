import importlib

module = importlib.import_module("32_count_words")


def test_normal_sentence():
    assert module.count_words("Hello world from Python") == 4


def test_extra_spaces():
    assert module.count_words("   multiple   spaces   here  ") == 3


def test_single_word():
    assert module.count_words("Python") == 1


def test_empty_string():
    assert module.count_words("") == 0
    assert module.count_words("   ") == 0
