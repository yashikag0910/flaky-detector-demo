"""Tests with known truth. The name says what the detector should conclude."""

import random
import time

import pytest


@pytest.mark.parametrize("n", range(5))
def test_flaky_p30(n):
    assert random.random() >= 0.30


@pytest.mark.parametrize("n", range(5))
def test_flaky_p10(n):
    assert random.random() >= 0.10


@pytest.mark.parametrize("n", range(5))
def test_flaky_p05(n):
    assert random.random() >= 0.05


def test_flaky_timing():
    """A deadline that is usually, but not always, met."""
    started = time.perf_counter()
    time.sleep(random.uniform(0.001, 0.010))
    assert time.perf_counter() - started < 0.009


@pytest.mark.parametrize("n", range(3))
def test_broken(n):
    assert n < 0, "always fails"


@pytest.mark.parametrize("n", range(30))
def test_stable(n):
    assert n >= 0
