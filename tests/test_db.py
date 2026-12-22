import os

import pytest

pytestmark = pytest.mark.skipif("DATABASE_URL" not in os.environ, reason="DATABASE_URL not set")


@pytest.mark.parametrize("n", range(5))
def test_query(n):
    assert os.environ["DATABASE_URL"]
