from typing import assert_type

import numpy as np
import pandas as pd
import pytest

from tests import check


@pytest.fixture
def left() -> "pd.Series[bool]":
    """Left operand"""
    lo = pd.Series([True, False, True])
    return check(assert_type(lo, "pd.Series[bool]"), pd.Series, np.bool_)


def test_floordiv_pd_index(left: "pd.Series[bool]") -> None:
    """Test pd.Series[bool] // pandas float Index"""
    f = pd.Index([1.0, 2.0, 3.0])

    check(assert_type(left // f, "pd.Series[float]"), pd.Series, np.floating)
    check(assert_type(left.floordiv(f), "pd.Series[float]"), pd.Series, np.floating)


def test_floordiv_pd_series(left: "pd.Series[bool]") -> None:
    """Test pd.Series[bool] // pandas float Series"""
    f = pd.Series([1.0, 2.0, 3.0])

    check(assert_type(left // f, "pd.Series[float]"), pd.Series, np.floating)
    check(assert_type(left.floordiv(f), "pd.Series[float]"), pd.Series, np.floating)
