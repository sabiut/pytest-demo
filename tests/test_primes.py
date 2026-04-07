"""Tests for is_prime — one is a real failing test (the bug in core.py)."""

import pytest

from calculator import is_prime


def test_one_is_not_prime():
    assert is_prime(1) is False


def test_two_is_prime():
    # This will FAIL because of the bug in calculator/core.py
    # — perfect candidate for trying ✨ Fix with AI on a failing test.
    assert is_prime(2) is True


def test_three_is_prime():
    assert is_prime(3) is True


def test_four_is_not_prime():
    assert is_prime(4) is False


def test_seventeen_is_prime():
    assert is_prime(17) is True


@pytest.mark.parametrize("n", [9, 15, 21, 25, 27])
def test_known_composites(n):
    assert is_prime(n) is False


@pytest.mark.parametrize("n", [5, 7, 11, 13, 19, 23])
def test_known_primes(n):
    assert is_prime(n) is True
