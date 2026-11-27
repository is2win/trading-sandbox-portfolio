"""Use two Kaufman Adaptive Moving Averages to show the smoothing effect."""

from typing import Sequence

from .common import candles


def kama(close: Sequence[float], period: int, fast: int, slow: int) -> list[float]:
    """Seed with the first close and adapt after a full efficiency window."""
    if not close or period < 1 or not 0 < fast < slow:
        raise ValueError("Expected prices, a positive period and 0 < fast < slow")
    curve = [close[0]]
    fast_weight, slow_weight = 2 / (fast + 1), 2 / (slow + 1)
    for index, price in enumerate(close[1:], 1):
        start = max(0, index - period)
        movement = abs(price - close[start])
        path_length = sum(abs(close[step] - close[step - 1]) for step in range(start + 1, index + 1))
        ratio = movement / path_length if path_length and index >= period else 0.0
        weight = (slow_weight + ratio * (fast_weight - slow_weight)) ** 2
        curve.append(curve[-1] + weight * (price - curve[-1]))
    return curve


def demo() -> dict:
    close = [bar.close for bar in candles(seed=59)]
    trend = kama(close, period=20, fast=6, slow=45)
    signal = kama(close, period=10, fast=2, slow=30)
    return {
        "last_close": round(close[-1], 4),
        "last_kama_trend": round(trend[-1], 4),
        "last_kama_signal": round(signal[-1], 4),
        "latest_signal_vs_trend": "above" if signal[-1] > trend[-1] else "at_or_below",
    }
