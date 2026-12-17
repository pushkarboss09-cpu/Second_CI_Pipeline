import importlib

module = importlib.import_module("40_gcd")


def test_common_divisor():
    assert module.gcd(48, 18) == 6


def test_coprime_numbers():
    assert module.gcd(17, 13) == 1


def test_with_zero():
    assert module.gcd(0, 5) == 5
    assert module.gcd(0, 0) == 0


def test_negative_numbers():
    assert module.gcd(-24, 36) == 12
