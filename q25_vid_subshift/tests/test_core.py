import math
import time

import pytest

import q25_vid_subshift
from q25_vid_subshift import SubtitleShift

def _raises(fn, exc=ValueError):
    try:
        fn()
    except exc:
        return True
    return False


def _s():
    return SubtitleShift()


def _o():
    return SubtitleShift(1.5)


def _sc():
    return SubtitleShift(0.0, 2.0)


def _md():
    return SubtitleShift(0.0, 1.0, 0.5)


def _neg():
    return SubtitleShift(-0.5)


def _run(fn, make=None):
    return fn(_s() if make is None else make())


def _under(fn, limit):
    t = time.perf_counter()
    fn()
    return time.perf_counter() - t < limit


def _bench():
    s = SubtitleShift(0.0, 1.0, 0.0)
    cues = [(i * 1.0, i * 1.0 + 0.5, "c%d" % i) for i in range(50000)]
    s.apply(cues)
    s.overlaps(cues)


CASES = [
    ("remap_identity", lambda: _s().remap(3.0) == 3.0),
    ("remap_offset", lambda: _o().remap(2.0) == 3.5),
    ("remap_scale", lambda: _sc().remap(4.0) == 8.0),
    ("remap_clamp", lambda: _s().remap(-100.0) == 0.0),
    ("apply_basic", lambda: _o().apply([(0.0, 1.0, 'a')]) == [(1.5, 2.5, 'a')]),
    ("apply_sorted", lambda: _s().apply([(5.0, 6.0, 'b'), (0.0, 1.0, 'a')]) == [(0.0, 1.0, 'a'), (5.0, 6.0, 'b')]),
    ("apply_drop", lambda: _s().apply([(0.0, 0.0, 'x'), (1.0, 2.0, 'y')]) == [(1.0, 2.0, 'y')]),
    ("apply_min_duration", lambda: abs(_md().apply([(0.0, 0.1, 'a')])[0][1] - 0.5) < 1e-9),
    ("apply_clamp", lambda: _neg().apply([(0.0, 1.0, 'a')]) == [(0.0, 0.5, 'a')]),
    ("overlaps_basic", lambda: _s().overlaps([(0.0, 2.0, 'a'), (1.0, 3.0, 'b'), (3.0, 4.0, 'c')]) == 1),
    ("empty_input", lambda: (_s().apply([]), _s().overlaps([]), _s().span([])) == ([], 0, None)),
    ("span_pair", lambda: _s().span([(0.0, 2.0, 'a'), (3.0, 4.0, 'b')]) == (0.0, 4.0)),
    ("bad_ctor", lambda: (_s(), _raises(lambda: SubtitleShift(math.nan)), _raises(lambda: SubtitleShift(0.0, 0.0)), _raises(lambda: SubtitleShift(0.0, -1.0)), _raises(lambda: SubtitleShift(0.0, True)), _raises(lambda: SubtitleShift(0.0, 1.0, -1.0)))[1:] == (True, True, True, True, True)),
    ("bad_cues", lambda: _s() and (_raises(lambda: _s().apply([(2.0, 1.0, 'a')])), _raises(lambda: _s().apply([(math.nan, 1.0, 'a')])), _raises(lambda: _s().apply([(0.0, 1.0, '')])), _raises(lambda: _s().apply([(0.0, 1.0, 5)])), _raises(lambda: _s().apply([(0.0, 1.0)]))) == (True, True, True, True, True)),
    ("perf_50k", lambda: _under(_bench, 1.2)),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
