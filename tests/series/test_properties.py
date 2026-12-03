# mypy: disable-error-code=type-arg
# pyright: reportMissingTypeArgument=false
# ty: ignore[missing-type-argument,unused-ignore-comment,unused-ignore-comment]
from typing import (
    TYPE_CHECKING,
    Any,
    assert_type,
)

import numpy as np
from pandas.core.arrays import DatetimeArray
from pandas.core.arrays.base import ExtensionArray
from pandas.core.arrays.categorical import Categorical
from pandas.core.arrays.interval import IntervalArray
from pandas.core.arrays.timedeltas import TimedeltaArray
from pandas.core.frame import DataFrame
from pandas.core.indexes.accessors import (
    DatetimeProperties,
    PeriodProperties,
    TimedeltaProperties,
)
from pandas.core.indexes.interval import interval_range
from pandas.core.indexes.period import period_range
from pandas.core.series import Series

from pandas._libs.interval import Interval
from pandas._libs.tslibs.offsets import BaseOffset
from pandas._libs.tslibs.timedeltas import Timedelta
from pandas._libs.tslibs.timestamps import Timestamp

from tests import (
    TYPE_CHECKING_INVALID_USAGE,
    check,
)

if TYPE_CHECKING:
    from pandas.core.indexes.accessors import SeriesDtProperties  # noqa: F401

    from pandas._libs.tslibs.period import Period  # noqa: F401


def test_property_dt() -> None:
    """Test the Series.dt property"""
    check(
        assert_type(
            Series([Timestamp(2025, 9, 28)]).dt, "SeriesDtProperties[Timestamp]"
        ),
        DatetimeProperties,
    )
    check(
        assert_type(Series([Timedelta(1, "s")]).dt, "SeriesDtProperties[Timedelta]"),
        TimedeltaProperties,
    )
    check(
        assert_type(
            period_range(start="2022-06-01", periods=10).to_series().dt,
            "SeriesDtProperties[Period]",
        ),
        PeriodProperties,
    )

    df = DataFrame({"ts": [Timestamp(2025, 12, 6)], "td": [Timedelta(1, "s")]})
    check(
        assert_type(df["ts"].dt, "SeriesDtProperties[Any]"),
        DatetimeProperties,
    )
    check(
        assert_type(df["td"].dt, "SeriesDtProperties[Any]"),
        TimedeltaProperties,
    )

    check(
        assert_type(df["ts"].dt.year, "Series[int]"),
        Series,
        np.integer,
    )
    check(
        assert_type(df["td"].dt.total_seconds(), "Series[float]"),
        Series,
        np.floating,
    )
    check(
        assert_type(df["ts"].dt.ceil("D"), "Series[Any]"),
        Series,
        Timestamp,
    )
    df_p = DataFrame({"p": period_range(start="2022-06-01", periods=2)})
    check(assert_type(df_p["p"].dt.freq, Any), BaseOffset)

    if TYPE_CHECKING_INVALID_USAGE:
        _0 = Series([1]).dt  # type: ignore[type-var] # pyright: ignore[reportAttributeAccessIssue,reportUnknownMemberType,reportUnknownVariableType] # pyrefly: ignore[bad-specialization] # ty: ignore[invalid-attribute-access]
        _1 = Series(["2025-01-01"]).dt  # type: ignore[type-var] # pyright: ignore[reportAttributeAccessIssue,reportUnknownMemberType,reportUnknownVariableType] # pyrefly: ignore[bad-specialization] # ty: ignore[invalid-attribute-access]
        _2 = Series([Timedelta(1, "s")]).dt.year  # type: ignore[misc] # pyright: ignore[reportAttributeAccessIssue,reportUnknownMemberType,reportUnknownVariableType] # pyrefly: ignore[bad-argument-type] # ty: ignore[invalid-attribute-access]
        _3 = Series([Timestamp(2025, 9, 28)]).dt.total_seconds()  # type: ignore[misc] # pyright: ignore[reportAttributeAccessIssue,reportUnknownMemberType,reportUnknownVariableType] # pyrefly: ignore[bad-argument-type] # ty: ignore[invalid-argument-type]
        _4 = period_range(start="2022-06-01", periods=10).to_series().dt.ceil("D")  # type: ignore[misc] # pyright: ignore[reportAttributeAccessIssue,reportUnknownMemberType,reportUnknownVariableType] # pyrefly: ignore[bad-argument-type] # ty: ignore[invalid-argument-type]


def test_property_array() -> None:
    """Test that Series.array returns ExtensionArray and its subclasses"""
    sr = Series([1], dtype="category")
    check(assert_type(sr.array, "Categorical[int]"), Categorical, int)
    check(
        assert_type(Series(interval_range(0, 1)).array, IntervalArray),
        IntervalArray,
        Interval,
    )
    check(
        assert_type(Series([Timestamp(2025, 9, 28)]).array, DatetimeArray),
        DatetimeArray,
        Timestamp,
    )
    check(
        assert_type(Series([Timedelta(1, "s")]).array, TimedeltaArray),
        TimedeltaArray,
        Timedelta,
    )
    check(assert_type(Series([1]).array, ExtensionArray), ExtensionArray, np.integer)
    # python/mypy#19952: mypy believes ExtensionArray and its subclasses have a
    # conflict and gives Any for s.array
    check(assert_type(Series([1, "s"]).array, ExtensionArray), ExtensionArray)  # type: ignore[assert-type]
