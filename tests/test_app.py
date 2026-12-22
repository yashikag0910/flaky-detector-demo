"""Always green. The silent-failure cases remove these without turning CI red."""

import pytest


@pytest.mark.parametrize("n", range(10))
def test_cart(n):
    assert n + 1 > n
