import math
import time

import pytest

import q25_vid_keyseek
from q25_vid_keyseek import KeyframeIndex

def _raises(fn, exc=ValueError):
    try:
        fn()
    except exc:
        return True
    return False


def _k():
    return KeyframeIndex([0, 50, 100, 150])


def _run(fn):
    return fn(_k())


def _under(fn, limit):
    t = time.perf_counter()
    fn()
    return time.perf_counter() - t < limit


def _bench():
    idx = KeyframeIndex(range(0, 200000, 2))
    for i in range(100000):
        idx.seek(i % 200000)
        idx.span(i % 1000, 50000 + (i % 1000))


CASES = [
    ("count_empty", lambda: KeyframeIndex([]).count() == 0),
    ("seek_empty", lambda: (KeyframeIndex([]).count(), _raises(lambda: KeyframeIndex([]).seek(0)))[1]),
    ("seek_exact", lambda: _k().seek(100) == 100),
    ("seek_between", lambda: _k().seek(120) == 100),
    ("seek_beyond", lambda: _k().seek(1000000) == 150),
    ("seek_below_first", lambda: (_k(), _raises(lambda: KeyframeIndex([50, 100]).seek(10)))[1]),
    ("dedupe_sort", lambda: _run(lambda i: (i.count(), i.seek(120))[0:2]) == (4, 100) and KeyframeIndex([150, 0, 100, 100, 50]).count() == 4),
    ("span_range", lambda: KeyframeIndex([0, 50, 100, 150, 200]).span(50, 150) == 2),
    ("span_empty_range", lambda: _k().span(60, 60) == 0),
    ("span_clamp", lambda: _k().span(0, 1000000000) == 4),
    ("gaps_basic", lambda: KeyframeIndex([0, 100, 150, 400], 120).gaps() == [(150, 400)]),
    ("gaps_none", lambda: (_k(), _raises(lambda: _k().gaps()))[1]),
    ("bad_frame", lambda: (_k(), _raises(lambda: _k().seek(-1)), _raises(lambda: _k().seek(True)), _raises(lambda: _k().seek(1.5)))[1:] == (True, True, True)),
    ("bad_input", lambda: (_k(), _raises(lambda: KeyframeIndex([-1])), _raises(lambda: KeyframeIndex([True])), _raises(lambda: KeyframeIndex([1.5])), _raises(lambda: KeyframeIndex([0], 0)), _raises(lambda: _k().span(5, 2)), _raises(lambda: _k().span(-1, 2)))[1:] == (True, True, True, True, True, True)),
    ("perf_200k", lambda: _under(_bench, 1.2)),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
