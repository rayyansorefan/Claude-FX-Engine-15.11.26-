from types import SimpleNamespace
import numpy as np
import pandas as pd
from fxengine.backtest import run_exits as RX

N = 300
OT = pd.date_range("2026-12-01", periods=N, freq="5min", tz="UTC")
ARR = (OT, None, None, None, np.full(N, 1.1), None)


class Trade:
    def __init__(self, direction="long", stop=1.099, mfe=0.1):
        self.s = SimpleNamespace(direction=direction, risk=0.001)
        self.fill, self.stop, self.mfe, self.active = 1.1, stop, mfe, True
        self.adjusted = []

    def adjust(self, ts, stop, detail):
        self.adjusted.append(stop)
        self.stop = stop


def _run(t, bars, rule="D1_stall_3h_cut_to_0.5R", mfe_after=None):
    hook = RX.exit_hook(rule, ARR)
    for j in range(bars):
        if mfe_after and j >= mfe_after[0]:
            t.mfe = mfe_after[1]
        hook(t, j)
    return t


def test_stalled_long_is_cut_to_half_r_after_3h():
    t = _run(Trade(), 40)
    assert len(t.adjusted) == 1 and abs(t.stop - 1.0995) < 1e-9


def test_trade_that_reached_profit_is_left_alone():
    t = _run(Trade(), 40, mfe_after=(10, 0.3))
    assert t.adjusted == []


def test_nothing_happens_before_the_time_limit():
    t = _run(Trade(), 36)
    assert t.adjusted == []


def test_stalled_short_is_cut_to_half_r():
    t = _run(Trade("short", stop=1.101), 40)
    assert abs(t.stop - 1.1005) < 1e-9


def test_stall_rule_never_loosens_a_tighter_stop():
    t = _run(Trade(stop=1.0996), 40)
    assert t.adjusted == []


def test_six_hour_rule_waits_longer():
    assert _run(Trade(), 40, rule="D2_stall_6h_cut_to_0.5R").adjusted == []
    assert len(_run(Trade(), 73, rule="D2_stall_6h_cut_to_0.5R").adjusted) == 1
