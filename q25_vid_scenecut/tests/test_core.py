import math
import time

import pytest

import q25_vid_scenecut
from q25_vid_scenecut import SceneCutDetector

_A = [0.5, 0.5, 0.0, 0.0]
_B = [0.0, 0.0, 0.5, 0.5]


def _raises(fn, exc=ValueError):
    try:
        fn()
    except exc:
        return True
    return False


def _d(bins=4, window=8, threshold=3.0):
    return SceneCutDetector(bins, window, threshold)


def _run(fn, *args):
    return fn(_d(*args))


def _under(fn, limit):
    t = time.perf_counter()
    fn()
    return time.perf_counter() - t < limit


def _bench():
    d = SceneCutDetector(4, 256, 3.0)
    for i in range(60000):
        d.push([0.1 + ((i + k) % 7) * 0.01 for k in range(4)])


CASES = [
    ("first_frame", lambda: _run(lambda d: (d.push(_A), d.last_score(), d.cuts())[1:]) == (0.0, 0)),
    ("steady_stream", lambda: _run(lambda d: ([d.push(_A) for _ in range(20)], d.cuts())[1]) == 0),
    ("cut_detected", lambda: _run(lambda d: ([d.push(_A) for _ in range(10)], d.push(_B))[1]) is True),
    ("cut_calms", lambda: _run(lambda d: ([d.push(_A) for _ in range(10)], d.push(_B), d.push(_B), d.push(_B))[3]) is False),
    ("mean_zero", lambda: _run(lambda d: ([d.push(_A) for _ in range(20)], d.mean_score())[1]) == 0.0),
    ("cuts_one", lambda: _run(lambda d: ([d.push(_A) for _ in range(10)], d.push(_B), d.cuts())[2]) == 1),
    ("last_score_high", lambda: _run(lambda d: ([d.push(_A) for _ in range(10)], d.push(_B), d.last_score())[2]) > 0.5),
    ("two_cuts", lambda: _run(lambda d: ([d.push(_A) for _ in range(10)], d.push(_B), [d.push(_B) for _ in range(10)], d.push(_A), d.cuts())[4]) == 2),
    ("window_not_full", lambda: _run(lambda d: any([d.push(_A) for _ in range(5)]), 4, 6) is False),
    ("bad_window", lambda: (_d(), _raises(lambda: SceneCutDetector(4, 1, 3.0)), _raises(lambda: SceneCutDetector(4, True, 3.0)), _raises(lambda: SceneCutDetector(0, 4, 3.0)))[1:] == (True, True, True)),
    ("bad_threshold", lambda: (_d(), _raises(lambda: SceneCutDetector(4, 4, -1.0)), _raises(lambda: SceneCutDetector(4, 4, math.nan)))[1:] == (True, True)),
    ("bad_hist_length", lambda: _run(lambda d: (_raises(lambda: d.push([])), _raises(lambda: d.push([1.0])))[0:2]) == (True, True)),
    ("bad_bin_values", lambda: _run(lambda d: (_raises(lambda: d.push([-1.0, 0.0, 0.0, 0.0])), _raises(lambda: d.push([math.nan, 0.0, 0.0, 0.0])), _raises(lambda: d.push([math.inf, 0.0, 0.0, 0.0])), _raises(lambda: d.push([True, 0.0, 0.0, 0.0])))[0:4]) == (True, True, True, True)),
    ("zero_frames", lambda: _run(lambda d: (d.push([0.0, 0.0, 0.0, 0.0]), d.push([0.0, 0.0, 0.0, 0.0]), d.last_score())[2]) == 0.0),
    ("perf_60k", lambda: _under(_bench, 1.2)),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
