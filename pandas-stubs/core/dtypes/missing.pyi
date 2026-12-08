from typing import (
    Any,
    TypeAlias,
    overload,
)

from pandas import (
    DataFrame,
    Index,
    Series,
)
from pandas._stubs_only import SupportsArray
from pandas.core.arrays import ExtensionArray
from typing_extensions import (
    TypeIs,
    TypeVar,
)

from pandas._libs.missing import NAType
from pandas._libs.tslibs import NaTType
from pandas._typing import (
    Scalar,
    ScalarT,
    ScalarT0,
    ShapeT,
    np_1darray_bool,
    np_ndarray,
    np_ndarray_bool,
)

_Arrays: TypeAlias = Index | ExtensionArray | np_ndarray | list[Any]
_Scalars: TypeAlias = Scalar | NaTType | NAType | tuple[Any, ...] | None

# Bind the input type to preserve mypy's ndarray overload selection with Any.
_ArraysT = TypeVar("_ArraysT", bound=_Arrays)
_DataFrameSeriesT = TypeVar("_DataFrameSeriesT", bound=DataFrame | Series)
_DataFrameArraysT = TypeVar("_DataFrameArraysT", bound=DataFrame | _Arrays)
_SeriesArraysT = TypeVar("_SeriesArraysT", bound=Series | _Arrays)
_DataFrameScalarT = TypeVar("_DataFrameScalarT", bound=DataFrame | _Scalars)
_SeriesScalarT = TypeVar("_SeriesScalarT", bound=Series | _Scalars)
_ArraysScalarT = TypeVar("_ArraysScalarT", bound=_Arrays | _Scalars)
_DataFrameSeriesArraysT = TypeVar(
    "_DataFrameSeriesArraysT", bound=DataFrame | Series | _Arrays
)
_DataFrameSeriesScalarT = TypeVar(
    "_DataFrameSeriesScalarT", bound=DataFrame | Series | _Scalars
)
_DataFrameArraysScalarT = TypeVar(
    "_DataFrameArraysScalarT", bound=DataFrame | _Arrays | _Scalars
)
_SeriesArraysScalarT = TypeVar(
    "_SeriesArraysScalarT", bound=Series | _Arrays | _Scalars
)
_DataFrameSeriesArraysScalarT = TypeVar(
    "_DataFrameSeriesArraysScalarT", bound=DataFrame | Series | _Arrays | _Scalars
)
_SupportsArrayT = TypeVar("_SupportsArrayT", bound=SupportsArray)
_ObjectT = TypeVar("_ObjectT", bound=object)

@overload
def isna(obj: DataFrame) -> DataFrame: ...  # type: ignore[overload-overlap] # pyright: ignore[reportOverlappingOverload]
@overload
def isna(obj: Series) -> Series[bool]: ...  # type: ignore[overload-overlap]
@overload
def isna(obj: Index | ExtensionArray | list[ScalarT]) -> np_1darray_bool: ...  # type: ignore[overload-overlap]
@overload
def isna(obj: np_ndarray[ShapeT]) -> np_ndarray_bool[ShapeT]: ...  # type: ignore[overload-overlap]
@overload
def isna(obj: list[Any]) -> np_ndarray_bool: ...  # type: ignore[overload-overlap]
@overload
def isna(obj: tuple[Any, ...]) -> bool: ...
@overload
def isna(obj: Scalar | NaTType | NAType | None) -> TypeIs[NaTType | NAType | None]: ...
@overload
def isna(obj: _ArraysT) -> np_ndarray_bool: ...  # type: ignore[overload-overlap] # pyright: ignore[reportInvalidTypeVarUse]
@overload
def isna(obj: _DataFrameSeriesT) -> DataFrame | Series[bool]: ...  # type: ignore[overload-overlap] # pyright: ignore[reportInvalidTypeVarUse]
@overload
def isna(obj: _DataFrameArraysT) -> DataFrame | np_ndarray_bool: ...  # type: ignore[overload-overlap] # pyright: ignore[reportInvalidTypeVarUse]
@overload
def isna(obj: _SeriesArraysT) -> Series[bool] | np_ndarray_bool: ...  # type: ignore[overload-overlap] # pyright: ignore[reportInvalidTypeVarUse]
@overload
def isna(obj: _DataFrameScalarT) -> DataFrame | bool: ...  # type: ignore[overload-overlap] # pyright: ignore[reportInvalidTypeVarUse]
@overload
def isna(obj: _SeriesScalarT) -> Series[bool] | bool: ...  # type: ignore[overload-overlap] # pyright: ignore[reportInvalidTypeVarUse]
@overload
def isna(obj: _ArraysScalarT) -> np_ndarray_bool | bool: ...  # type: ignore[overload-overlap] # pyright: ignore[reportInvalidTypeVarUse]
@overload
def isna(obj: _DataFrameSeriesArraysT) -> DataFrame | Series[bool] | np_ndarray_bool: ...  # type: ignore[overload-overlap] # pyright: ignore[reportInvalidTypeVarUse]
@overload
def isna(obj: _DataFrameSeriesScalarT) -> DataFrame | Series[bool] | bool: ...  # type: ignore[overload-overlap] # pyright: ignore[reportInvalidTypeVarUse]
@overload
def isna(obj: _DataFrameArraysScalarT) -> DataFrame | np_ndarray_bool | bool: ...  # type: ignore[overload-overlap] # pyright: ignore[reportInvalidTypeVarUse]
@overload
def isna(obj: _SeriesArraysScalarT) -> Series[bool] | np_ndarray_bool | bool: ...  # type: ignore[overload-overlap] # pyright: ignore[reportInvalidTypeVarUse]
@overload
def isna(obj: _DataFrameSeriesArraysScalarT) -> DataFrame | Series[bool] | np_ndarray_bool | bool: ...  # type: ignore[overload-overlap] # pyright: ignore[reportInvalidTypeVarUse]
@overload
def isna(obj: _SupportsArrayT) -> np_ndarray_bool: ...  # type: ignore[overload-overlap] # pyright: ignore[reportInvalidTypeVarUse]
@overload
def isna(
    obj: _ObjectT,  # pyright: ignore[reportInvalidTypeVarUse]
) -> bool: ...

isnull = isna

@overload
def notna(obj: DataFrame) -> DataFrame: ...  # type: ignore[overload-overlap] # pyright: ignore[reportOverlappingOverload]
@overload
def notna(obj: Series) -> Series[bool]: ...  # type: ignore[overload-overlap]
@overload
def notna(obj: Index | ExtensionArray | list[ScalarT]) -> np_1darray_bool: ...  # type: ignore[overload-overlap]
@overload
def notna(obj: np_ndarray[ShapeT]) -> np_ndarray_bool[ShapeT]: ...  # type: ignore[overload-overlap]
@overload
def notna(obj: list[Any]) -> np_ndarray_bool: ...  # type: ignore[overload-overlap]
@overload
def notna(obj: tuple[Any, ...]) -> bool: ...
@overload
def notna(obj: ScalarT0 | NaTType | NAType | None) -> TypeIs[ScalarT0]: ...
@overload
def notna(obj: _ArraysT) -> np_ndarray_bool: ...  # type: ignore[overload-overlap] # pyright: ignore[reportInvalidTypeVarUse]
@overload
def notna(obj: _DataFrameSeriesT) -> DataFrame | Series[bool]: ...  # type: ignore[overload-overlap] # pyright: ignore[reportInvalidTypeVarUse]
@overload
def notna(obj: _DataFrameArraysT) -> DataFrame | np_ndarray_bool: ...  # type: ignore[overload-overlap] # pyright: ignore[reportInvalidTypeVarUse]
@overload
def notna(obj: _SeriesArraysT) -> Series[bool] | np_ndarray_bool: ...  # type: ignore[overload-overlap] # pyright: ignore[reportInvalidTypeVarUse]
@overload
def notna(obj: _DataFrameScalarT) -> DataFrame | bool: ...  # type: ignore[overload-overlap] # pyright: ignore[reportInvalidTypeVarUse]
@overload
def notna(obj: _SeriesScalarT) -> Series[bool] | bool: ...  # type: ignore[overload-overlap] # pyright: ignore[reportInvalidTypeVarUse]
@overload
def notna(obj: _ArraysScalarT) -> np_ndarray_bool | bool: ...  # type: ignore[overload-overlap] # pyright: ignore[reportInvalidTypeVarUse]
@overload
def notna(obj: _DataFrameSeriesArraysT) -> DataFrame | Series[bool] | np_ndarray_bool: ...  # type: ignore[overload-overlap] # pyright: ignore[reportInvalidTypeVarUse]
@overload
def notna(obj: _DataFrameSeriesScalarT) -> DataFrame | Series[bool] | bool: ...  # type: ignore[overload-overlap] # pyright: ignore[reportInvalidTypeVarUse]
@overload
def notna(obj: _DataFrameArraysScalarT) -> DataFrame | np_ndarray_bool | bool: ...  # type: ignore[overload-overlap] # pyright: ignore[reportInvalidTypeVarUse]
@overload
def notna(obj: _SeriesArraysScalarT) -> Series[bool] | np_ndarray_bool | bool: ...  # type: ignore[overload-overlap] # pyright: ignore[reportInvalidTypeVarUse]
@overload
def notna(obj: _DataFrameSeriesArraysScalarT) -> DataFrame | Series[bool] | np_ndarray_bool | bool: ...  # type: ignore[overload-overlap] # pyright: ignore[reportInvalidTypeVarUse]
@overload
def notna(obj: _SupportsArrayT) -> np_ndarray_bool: ...  # type: ignore[overload-overlap] # pyright: ignore[reportInvalidTypeVarUse]
@overload
def notna(
    obj: _ObjectT,  # pyright: ignore[reportInvalidTypeVarUse]
) -> bool: ...

notnull = notna
