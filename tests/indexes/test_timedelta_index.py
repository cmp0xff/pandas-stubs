from __future__ import annotations

from typing import assert_type

import pandas as pd

from tests import check


def test_timedeltaindex_shift() -> None:
    ind = pd.date_range("1/1/2021", "1/5/2021") - pd.Timestamp("1/3/2019")
    check(assert_type(ind.shift(1), pd.TimedeltaIndex), pd.TimedeltaIndex)
