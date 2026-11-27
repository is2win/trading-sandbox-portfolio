"""Compute anchored OHLC4 volume-weighted means and deviation bands."""

from math import sqrt
from typing import Optional, Sequence

from .common import Candle, candles


def anchored_vwap(bars: Sequence[Candle], anchor: int) -> list[Optional[tuple[float, float]]]:
    if not 0 <= anchor < len(bars):
        raise ValueError("The anchor must point to an existing candle")

    volume = 0
    average, squared_error = 0.0, 0.0
    result = [None] * anchor
    for bar in bars[anchor:]:
        if bar.volume < 0:
            raise ValueError("Volume must be non-negative")
        price = (bar.open + bar.high + bar.low + bar.close) / 4
        new_volume = volume + bar.volume
        if new_volume:
            difference = price - average
            average += difference * bar.volume / new_volume
            squared_error += bar.volume * difference * (price - average)
        volume = new_volume
        result.append((average, sqrt(max(0, squared_error / volume))) if volume else None)
    return result


def demo() -> dict:
    history = candles(60, seed=23)
    profiles = []
    for anchor in (10, 29):
        points = anchored_vwap(history, anchor)
        mean, deviation = points[-1]
        profiles.append({
            "anchor_bar": anchor,
            "last_avwap": round(mean, 4),
            "last_lower_2sigma": round(mean - 2 * deviation, 4),
            "last_upper_2sigma": round(mean + 2 * deviation, 4),
        })
    return {"last_close": round(history[-1].close, 4), "profiles": profiles}
