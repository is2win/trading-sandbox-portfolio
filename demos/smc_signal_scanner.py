"""Mark three-candle fair value gaps and close-confirmed structural breaks."""

from typing import Sequence

from .common import Candle


def value_gaps(bars: Sequence[Candle]) -> list[dict]:
    zones = []
    for index in range(2, len(bars)):
        before, current = bars[index - 2], bars[index]
        if current.low > before.high:
            zones.append({"confirmed_bar": index, "side": "up", "zone": [before.high, current.low]})
        elif current.high < before.low:
            zones.append({"confirmed_bar": index, "side": "down", "zone": [current.high, before.low]})
    return zones


def first_close_above(bars: Sequence[Candle], level: float) -> int:
    return next((index for index, bar in enumerate(bars) if bar.close > level), -1)


def demo() -> dict:
    bars = [
        Candle(99.3, 100.4, 98.9, 100.1, 207),
        Candle(100.1, 101.4, 99.9, 101.1, 265),
        Candle(101.1, 103.1, 100.8, 102.6, 310),
        Candle(102.6, 103.8, 102.0, 103.5, 251),
        Candle(103.5, 104.0, 102.9, 103.2, 207),
    ]
    known_swing_high = 103.3
    return {
        "previous_structure_high": known_swing_high,
        "first_close_above_bar": first_close_above(bars, known_swing_high),
        "confirmed_fair_value_gaps": value_gaps(bars),
    }
