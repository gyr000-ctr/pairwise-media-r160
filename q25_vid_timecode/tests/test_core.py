import math
import time

import pytest

import q25_vid_timecode
from q25_vid_timecode import SmpteTimecode

def _raises(fn, exc=ValueError):
    try:
        fn()
    except exc:
        return True
    return False


def _t(num=25, den=1):
    return SmpteTimecode(num, den)


def _run(fn):
    return fn(_t())


def _under(fn, limit):
    t = time.perf_counter()
    fn()
    return time.perf_counter() - t < limit


def _bench():
    tc = SmpteTimecode(30000, 1001)
    for i in range(60000):
        tc.to_frames(tc.to_timecode(i * 7))


CASES = [
    ("tc_zero", lambda: _t().to_timecode(0) == '00:00:00:00'),
    ("tc_second", lambda: _t().to_timecode(25) == '00:00:01:00'),
    ("tc_minute", lambda: _t().to_timecode(1500) == '00:01:00:00'),
    ("perf_60k", lambda: _under(_bench, 1.2)),
    ("back_frames", lambda: _t().to_frames('00:01:00:00') == 1500),
    ("roundtrip", lambda: _t(30000, 1001).to_frames(_t(30000, 1001).to_timecode(123456)) == 123456),
    ("drop_true", lambda: _t(30000, 1001).drop_frame() is True),
    ("drop_false", lambda: _t().drop_frame() is False),
    ("df_skip", lambda: (_t(30000, 1001).to_timecode(1799), _t(30000, 1001).to_timecode(1800)) == ('00:00:59;29', '00:01:00;02')),
    ("df_ten_minutes", lambda: _t(30000, 1001).to_timecode(17982) == '00:10:00;00'),
    ("df_back", lambda: _t(30000, 1001).to_frames('00:01:00;02') == 1800),
    ("df_invalid_label", lambda: (_t().to_timecode(0), _raises(lambda: _t(30000, 1001).to_frames('00:01:00;00')))[1]),
    ("rate_value", lambda: abs(_t(30000, 1001).rate() - 29.97002997002997) < 1e-9),
    ("bad_rate", lambda: (_t(), _raises(lambda: SmpteTimecode(23, 1)), _raises(lambda: SmpteTimecode(0, 1)), _raises(lambda: SmpteTimecode(25, True)), _raises(lambda: SmpteTimecode(24000, 1001)))[1:] == (True, True, True, True)),
    ("bad_code", lambda: _t() and (_raises(lambda: _t().to_timecode(-1)), _raises(lambda: _t().to_timecode(True)), _raises(lambda: _t().to_timecode(1.5)), _raises(lambda: _t().to_frames('00:00:00')), _raises(lambda: _t().to_frames('00-00-00:00')), _raises(lambda: _t().to_frames('00:00:00;25')), _raises(lambda: _t().to_frames('00:60:00:00'))) == (True, True, True, True, True, True, True)),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
