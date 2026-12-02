from typing import (
    Any,
    Self,
    final,
    overload,
)

from pandas._stubs_only import (
    Incomplete,
    KeysArgType,
    ListLikeHashable,
)
from pandas.core.resample import TimeGrouper
from typing_extensions import override

from pandas._libs.lib import NoDefault
from pandas._typing import (
    Axis,
    Frequency,
    Level,
)

class Grouper:
    key: KeysArgType | None
    level: Level | ListLikeHashable[Level] | None
    freq: Frequency | None
    axis: Axis
    sort: bool
    dropna: bool
    binner: Incomplete
    @overload
    def __new__(
        cls,
        key: KeysArgType | None = ...,
        level: Level | ListLikeHashable[Level] | None = ...,
        axis: Axis | NoDefault = ...,
        sort: bool = ...,
        dropna: bool = ...,
    ) -> Self: ...
    @overload
    def __new__(cls, *args: Any, freq: Frequency, **kwargs: Any) -> TimeGrouper: ...
    @final
    @override
    def __repr__(self) -> str: ...  # noqa: PYI029 __repr__ here is final
