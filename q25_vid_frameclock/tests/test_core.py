import math
import time

import pytest

import q25_vid_frameclock
from q25_vid_frameclock import FrameClock

def _raises(fn, exc=ValueError):
    try:
        fn()
    except exc:
        return True
    return False


def _c():
    return FrameClock(30000, 1001)


def _run(fn):
    return fn(_c())


def _under(fn, limit):
    t = time.perf_counter()
    fn()
    return time.perf_counter() - t < limit


def _bench():
    c = FrameClock(30000, 1001)
    for _ in range(400000):
        c.advance(1)


CASES = [
    ("time_zero", lambda: _c().time_of(0) == 0.0),
    ("time_ntsc", lambda: _c().time_of(30000) == 1001.0),
    ("time_ratio", lambda: FrameClock(25, 1).time_of(50) == 2.0),
    ("frame_at_floor", lambda: FrameClock(25, 1).frame_at(1.99) == 49),
    ("frame_at_zero", lambda: _c().frame_at(0.0) == 0),
    ("advance_one", lambda: _c().advance(1001) == 1),
    ("advance_zero", lambda: _c().advance(0) == 0),
    ("advance_partial", lambda: _run(lambda c: (c.advance(1000), c.remainder())[1]) == 1000),
    ("advance_carry", lambda: _run(lambda c: (c.advance(1000), c.advance(1000), c.remainder())[1:]) == (1, 999)),
    ("drift_free", lambda: _run(lambda c: ([c.advance(1001) for _ in range(1000)], c.frame_index(), c.remainder())[1:]) == (1000, 0)),
    ("bad_fps", lambda: (_c(), _raises(lambda: FrameClock(0, 1)), _raises(lambda: FrameClock(-25, 1)), _raises(lambda: FrameClock(25, True)), _raises(lambda: FrameClock(25.0, 1)))[1:] == (True, True, True, True)),
    ("bad_frame", lambda: _c() and (_raises(lambda: _c().time_of(-1)), _raises(lambda: _c().time_of(True)), _raises(lambda: _c().time_of(1.5))) == (True, True, True)),
    ("bad_seconds", lambda: (_c(), _raises(lambda: _c().frame_at(-0.5)), _raises(lambda: _c().frame_at(math.nan)), _raises(lambda: _c().frame_at(math.inf)), _raises(lambda: _c().frame_at(True)))[1:] == (True, True, True, True)),
    ("bad_ticks", lambda: _run(lambda c: (_raises(lambda: c.advance(-1)), _raises(lambda: c.advance(True)), _raises(lambda: c.advance(2.5)))[0:3]) == (True, True, True)),
    ("perf_400k", lambda: _under(_bench, 1.0)),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
