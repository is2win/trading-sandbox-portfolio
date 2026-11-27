"""Compare ways of estimating the center of a synthetic pair spread."""

from math import log
from typing import Sequence

from .common import candles, paired_prices
from .kama_composites import kama


def weighted_center(spread: Sequence[float], weights: Sequence[int]) -> float:
    total_weight = sum(weights)
    if len(spread) != len(weights) or any(weight < 0 for weight in weights) or total_weight == 0:
        raise ValueError("Expected aligned data and non-negative weights of positive total")
    return sum(value * weight for value, weight in zip(spread, weights)) / total_weight


def demo() -> dict:
    first, second, _ = paired_prices()
    spread = [log(a / b) for a, b in zip(first, second)]
    weights = [bar.volume for bar in candles(len(spread), seed=103)]
    observation, anchor, window = 100, 65, 15
    rolling_start = observation - window
    # Use only earlier bars to establish the comparison lines.
    centers = {
        "anchored_volume_weighted": weighted_center(spread[anchor:observation], weights[anchor:observation]),
        "rolling_volume_weighted": weighted_center(spread[rolling_start:observation], weights[rolling_start:observation]),
        "kama": kama(spread[:observation], period=15, fast=3, slow=25)[-1],
    }
    return {
        "scored_bar": observation,
        "anchor_bar": anchor,
        "rolling_window_bars": window,
        "log_spread": round(spread[observation], 6),
        "centers": {
            name: {"value": round(center, 6), "deviation": round(spread[observation] - center, 6)}
            for name, center in centers.items()
        },
    }
