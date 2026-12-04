from __future__ import annotations

from collections import (
    UserList,
    deque,
)
from collections.abc import Hashable
from typing import (
    TYPE_CHECKING,
    Never,
    assert_type,
)

import numpy as np
import pandas as pd
from pandas.api.typing import FrozenList

if TYPE_CHECKING:
    from pandas.api.typing.aliases import Dtype  # noqa: F401

from tests import (
    TYPE_CHECKING_INVALID_USAGE,
    check,
)
from tests._typing import (
    np_1darray,
    np_1darray_bool,
    np_1darray_int8,
    np_1darray_intp,
)


def test_multiindex_unique() -> None:
    mi = pd.MultiIndex.from_arrays([[1, 2, 3], [4, 5, 6]])
    check(assert_type(mi.unique(), pd.MultiIndex), pd.MultiIndex)
    check(assert_type(mi.unique(level=0), pd.Index), pd.Index)


def test_multiindex_array() -> None:
    mi = pd.MultiIndex.from_tuples([(1, "a"), (2, "b")])
    check(assert_type(mi.__array__(), np_1darray), np_1darray, tuple)
    check(assert_type(mi.__array__(dtype="O"), np_1darray), np_1darray, tuple)
    check(assert_type(mi.__array__(copy=True), np_1darray), np_1darray, tuple)


def test_multiindex_set_levels() -> None:
    mi = pd.MultiIndex.from_arrays([[1, 2, 3], [4, 5, 6]])
    res = mi.set_levels([[10, 20, 30], [40, 50, 60]])
    check(assert_type(res, pd.MultiIndex), pd.MultiIndex)
    res = mi.set_levels([10, 20, 30], level=0)
    check(assert_type(res, pd.MultiIndex), pd.MultiIndex)


def test_multiindex_codes() -> None:
    mi = pd.MultiIndex.from_arrays([[1, 2, 3], [4, 5, 6]])
    check(
        assert_type(mi.codes, FrozenList[np_1darray_int8]), FrozenList[np_1darray_int8]
    )


def test_multiindex_set_codes() -> None:
    mi = pd.MultiIndex.from_arrays([[1, 2, 3], [4, 5, 6]])
    res = mi.set_codes([[0, 1, 2], [0, 1, 2]])
    check(assert_type(res, pd.MultiIndex), pd.MultiIndex)
    res = mi.set_codes([0, 1, 2], level=0)
    check(assert_type(res, pd.MultiIndex), pd.MultiIndex)


def test_multiindex_view() -> None:
    mi = pd.MultiIndex.from_arrays([[1, 2, 3], [4, 5, 6]])
    check(assert_type(mi.view(), pd.MultiIndex), pd.MultiIndex)
    check(
        assert_type(mi.view(np.ndarray), pd.MultiIndex),  # noqa: TID251
        pd.MultiIndex,
    )


def test_multiindex_remove_unused_levels() -> None:
    mi = pd.MultiIndex.from_arrays([[1, 2, 3, 1], [4, 5, 6, 4]])
    res = mi.remove_unused_levels()
    check(assert_type(res, pd.MultiIndex), pd.MultiIndex)


def test_multiindex_levshape() -> None:
    mi = pd.MultiIndex.from_arrays([[1, 2, 3, 1], [4, 5, 6, 4]])
    ls = mi.levshape
    check(assert_type(ls, tuple[int, ...]), tuple, int)


def test_multiindex_append() -> None:
    mi = pd.MultiIndex.from_arrays([[1, 2, 3], [4, 5, 6]])
    check(assert_type(mi.append([mi]), pd.MultiIndex), pd.MultiIndex)
    check(assert_type(mi.append([pd.Index([1, 2])]), pd.Index), pd.Index)


def test_multiindex_drop() -> None:
    mi = pd.MultiIndex.from_arrays([[1, 2, 3], [4, 5, 6]])
    dropped = mi.drop([1])
    check(assert_type(dropped, pd.MultiIndex), pd.MultiIndex)


def test_multiindex_reorder_levels() -> None:
    mi = pd.MultiIndex.from_arrays([[1, 2, 3], [4, 5, 6]])
    reordered = mi.reorder_levels([1, 0])
    check(assert_type(reordered, pd.MultiIndex), pd.MultiIndex)


def test_multiindex_get_locs() -> None:
    mi = pd.MultiIndex.from_arrays([[1, 2, 3, 1], [4, 5, 6, 4]])
    locs = mi.get_locs([1, 4])
    check(assert_type(locs, np_1darray_intp), np_1darray_intp)


def test_multiindex_get_loc_level() -> None:
    mi = pd.MultiIndex.from_arrays([[1, 2, 3, 1], [4, 5, 6, 4]])
    res_0, res_1 = mi.get_loc_level(1, level=0)
    check(assert_type(res_0, int | slice | np_1darray_bool), np_1darray_bool)
    check(assert_type(res_1, pd.Index), pd.Index)


def test_multiindex_to_list() -> None:
    mi = pd.MultiIndex.from_arrays([[1, 2, 3], [4, 5, 6]])
    check(assert_type(mi.to_list(), list[tuple[Hashable, ...]]), list, tuple)


def test_multiindex_get_level_values() -> None:
    mi = pd.MultiIndex.from_product([["a", "b"], ["c", "d"]], names=["ab", "cd"])
    i1 = mi.get_level_values("ab")
    check(assert_type(i1, pd.Index), pd.Index)


def test_multiindex_constructors() -> None:
    check(
        assert_type(
            pd.MultiIndex([[1], [4]], codes=[[0], [0]], names=["a", "b"]), pd.MultiIndex
        ),
        pd.MultiIndex,
    )
    check(
        assert_type(
            pd.MultiIndex(
                [[1], [4]],
                codes=[[0], [0]],
                names=["a", "b"],
                sortorder=0,
                copy=True,
                verify_integrity=True,
            ),
            pd.MultiIndex,
        ),
        pd.MultiIndex,
    )
    check(
        assert_type(pd.MultiIndex.from_arrays([[1], [4]]), pd.MultiIndex), pd.MultiIndex
    )
    check(
        assert_type(
            pd.MultiIndex.from_arrays([np.arange(3), np.arange(3)]), pd.MultiIndex
        ),
        pd.MultiIndex,
    )
    check(
        assert_type(pd.MultiIndex.from_tuples(zip([1, 2], [3, 4])), pd.MultiIndex),
        pd.MultiIndex,
    )
    check(
        assert_type(pd.MultiIndex.from_tuples([(1, 3), (2, 4)]), pd.MultiIndex),
        pd.MultiIndex,
    )
    check(
        assert_type(pd.MultiIndex.from_frame(pd.DataFrame({"a": [1]})), pd.MultiIndex),
        pd.MultiIndex,
    )

    check(
        assert_type(
            pd.MultiIndex(levels=[[1, 2, 3], [4, 5, 6]], codes=[[0, 1, 2], [0, 1, 2]]),
            pd.MultiIndex,
        ),
        pd.MultiIndex,
    )
    check(
        assert_type(
            pd.MultiIndex(levels=UserList([[1, 2], [4, 5]]), codes=[[0, 1], [0, 1]]),
            pd.MultiIndex,
        ),
        pd.MultiIndex,
    )
    check(
        assert_type(
            pd.MultiIndex(
                # TODO: zubanls/zuban#707
                levels=UserList(
                    [UserList([1, 2]), UserList([4, 5])]  # zuban: ignore[list-item]
                ),
                codes=[[0, 1], [0, 1]],
            ),
            pd.MultiIndex,
        ),
        pd.MultiIndex,
    )

    if TYPE_CHECKING_INVALID_USAGE:
        pd.MultiIndex()  # type: ignore[call-arg] # pyrefly: ignore[missing-argument] # pyright: ignore[reportCallIssue] # ty: ignore[missing-argument]

        data = [(1,), (2,)]
        pd.MultiIndex(data)  # type: ignore[call-arg] # pyrefly: ignore[missing-argument] # pyright: ignore[reportCallIssue] # ty: ignore[missing-argument]
        pd.MultiIndex(UserList(data))  # type: ignore[call-arg] # pyrefly: ignore[missing-argument] # pyright: ignore[reportCallIssue] # ty: ignore[missing-argument]
        pd.MultiIndex(deque(data))  # type: ignore[call-arg] # pyrefly: ignore[missing-argument] # pyright: ignore[reportCallIssue] # ty: ignore[missing-argument]

        pd.MultiIndex(UserList([[1, 2, 3], [4, 5, 6]]))  # type: ignore[call-arg] # pyrefly: ignore[missing-argument] # pyright: ignore[reportCallIssue] # ty: ignore[missing-argument]
        # TODO: zubanls/zuban#707
        pd.MultiIndex(UserList([UserList([1, 2, 3]), UserList([4, 5, 6])]))  # type: ignore[call-arg] # pyrefly: ignore[missing-argument] # pyright: ignore[reportCallIssue] # ty: ignore[missing-argument] # zuban: ignore[list-item]

        pd.MultiIndex("12345", "abcde")  # type: ignore[arg-type] # pyright: ignore[reportArgumentType] # pyrefly: ignore[bad-argument-type] # ty: ignore[invalid-argument-type]
        pd.MultiIndex([[1, 2, 3], [4, 5, 6]], "abcdef")  # type: ignore[arg-type] # pyright: ignore[reportArgumentType] # pyrefly: ignore[bad-argument-type] # ty: ignore[invalid-argument-type]
        pd.MultiIndex("abcdef", [[1, 2, 3], [4, 5, 6]])  # type: ignore[arg-type] # pyright: ignore[reportArgumentType] # pyrefly: ignore[bad-argument-type] # ty: ignore[invalid-argument-type]
        pd.MultiIndex(["abcdef"], [[1, 2, 3], [4, 5, 6]])  # type: ignore[list-item] # pyright: ignore[reportArgumentType] # pyrefly: ignore[bad-argument-type] # ty: ignore[invalid-argument-type]
        pd.MultiIndex([[1], [4]], codes=[["b"], ["a"]])  # type: ignore[list-item] # pyright: ignore[reportArgumentType] # pyrefly: ignore[bad-argument-type] # ty: ignore[invalid-argument-type]


def test_multiindex_dtypes() -> None:
    # GH-597
    mi = pd.MultiIndex.from_tuples([(1, 2.0), (2, 3.0)], names=["foo", "bar"])
    check(assert_type(mi.dtypes, "pd.Series[Dtype]"), pd.Series)


def test_multiindex_range() -> None:
    """Test using range in `MultiIndex.from_product` GH1285."""
    midx = pd.MultiIndex.from_product(
        [range(3), range(5)],
    )
    check(assert_type(midx, pd.MultiIndex), pd.MultiIndex)

    midx_mixed_types = pd.MultiIndex.from_product(
        [range(3), pd.Series([2, 3, 5])],
    )
    check(assert_type(midx_mixed_types, pd.MultiIndex), pd.MultiIndex)


def test_multiindex_from_product_with_sets() -> None:
    """Test using sets in `MultiIndex.from_product` GH1637."""
    midx = pd.MultiIndex.from_product([{1, 2, 3}, {"a", "b", "c"}])
    check(assert_type(midx, pd.MultiIndex), pd.MultiIndex)


def test_multiindex_from_product_with_iterables() -> None:
    """Test using genuinely iterable inputs in `MultiIndex.from_product` GH1637."""
    # Test with generator expressions
    midx = pd.MultiIndex.from_product([iter([1, 2, 3]), iter(["a", "b", "c"])])
    check(assert_type(midx, pd.MultiIndex), pd.MultiIndex)

    # Test with map object (iterator)
    midx2 = pd.MultiIndex.from_product([map(str, [1, 2, 3]), iter(["x", "y"])])
    check(assert_type(midx2, pd.MultiIndex), pd.MultiIndex)


def test_multiindex_from_product_forbid_strings() -> None:
    """Test that passing strings directly to `MultiIndex.from_product` is forbidden."""
    if TYPE_CHECKING_INVALID_USAGE:

        def _0() -> None:  # pyright: ignore[reportUnusedFunction]
            assert_type(pd.MultiIndex.from_product(["12", "34"]), Never)


def test_multiindex_swaplevel() -> None:
    """Test that MultiIndex.swaplevel returns MultiIndex"""
    mi = pd.MultiIndex.from_product([["a", "b"], [1, 2]], names=["let", "num"])
    check(assert_type(mi.swaplevel(0, 1), "pd.MultiIndex"), pd.MultiIndex)


def test_multiindex_replace_unsupported() -> None:
    if TYPE_CHECKING_INVALID_USAGE:

        def _0() -> None:  # pyright: ignore[reportUnusedFunction]
            assert_type(pd.MultiIndex.from_tuples([(1, 2)]).replace(1, 3), Never)
