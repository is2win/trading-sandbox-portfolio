"""Deterministic inputs and statistics shared by several examples."""

from dataclasses import dataclass
from math import sin
from random import Random
from statistics import mean, pstdev
from typing import NamedTuple, Optional, Sequence


@dataclass(frozen=True)
class Candle:
    open: float
    high: float
    low: float
    close: float
    volume: int


class PairHistory(NamedTuple):
    first: list[float]
    second: list[float]
    third: list[float]


def candles(size: int = 100, seed: int = 17) -> list[Candle]:
    rng = Random(seed)
    prices = [100.0]
    for index in range(size):
        drift = 0.02 * index
        swing = 2.8 * sin(index * 0.22) + 0.8 * sin(index * 0.66)
        prices.append(100.0 + drift + swing + rng.uniform(-0.45, 0.45))

    return [
        Candle(
            start,
            max(start, end) + rng.uniform(0.15, 0.6),
            min(start, end) - rng.uniform(0.15, 0.6),
            end,
            rng.randint(80, 380),
        )
        for start, end in zip(prices, prices[1:])
    ]


def paired_prices(size: int = 160, seed: int = 29) -> PairHistory:
    rng = Random(seed)
    first, second, third = [], [], []
    common_trend, residual = 80.0, 0.0
    for index in range(size):
        common_trend += 0.12 + rng.uniform(-0.9, 0.9)
        residual = 0.7 * residual + rng.uniform(-0.55, 0.55)
        # Add a synthetic dislocation in the second half of the history.
        if index == size // 2 + 20:
            residual += 3.0
        first.append(18.0 + 1.15 * common_trend + residual)
        second.append(common_trend)
        third.append(45.0 + 0.1 * index + 3.2 * sin(index * 0.31))
    return PairHistory(first, second, third)


def previous_z(value: float, history: Sequence[float]) -> Optional[float]:
    """Standardize a new observation using a preceding window."""
    spread = pstdev(history)
    if spread == 0:
        return None
    return (value - mean(history)) / spread
