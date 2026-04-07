"""Class-grouped tests so the test explorer's class nesting is visible."""

import pytest

from calculator import add, multiply


class TestAdd:
    """Grouped addition tests."""

    def test_zero(self):
        assert add(0, 0) == 0

    def test_with_floats(self):
        assert add(0.1, 0.2) == pytest.approx(0.3)

    def test_large_numbers(self):
        assert add(10**6, 10**6) == 2 * 10**6


class TestMultiply:
    """Grouped multiplication tests."""

    def test_zero_multiplied(self):
        assert multiply(0, 99) == 0

    def test_negative(self):
        assert multiply(-3, 4) == -12

    @pytest.mark.skip(reason="Demo: skipped tests show as a grey dot")
    def test_skipped_demo(self):
        assert multiply(2, 2) == 4
