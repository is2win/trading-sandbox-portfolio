"""Illustrate a reversal around an octave edge built from completed candles."""

from typing import Sequence

from .common import Candle, candles


def octave(history: Sequence[Candle]) -> list[float]:
    floor = min(bar.low for bar in history)
    ceiling = max(bar.high for bar in history)
    step = (ceiling - floor) / 8
    return [floor + index * step for index in range(9)]


def edge_rebound(bar: Candle, levels: Sequence[float]) -> str:
    inside = levels[0] < bar.close < levels[-1]
    if not inside:
        return "none"
    below, above = bar.low < levels[0], bar.high > levels[-1]
    if below and above:
        return "ambiguous"
    if below:
        return "back_inside_from_below"
    if above:
        return "back_inside_from_above"
    return "none"


def demo() -> dict:
    history = candles(48, seed=47)
    levels = octave(history)
    step = levels[1] - levels[0]
    probe = Candle(levels[8] - step, levels[8] + step / 2, levels[7], levels[8] - step / 3, 140)
    return {
        "levels": {f"{index}/8": round(value, 4) for index, value in enumerate(levels)},
        "probe_high": round(probe.high, 4),
        "probe_close": round(probe.close, 4),
        "rebound": edge_rebound(probe, levels),
    }
