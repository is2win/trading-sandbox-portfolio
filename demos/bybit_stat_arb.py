"""Fit a log-price hedge on one window and score a later residual."""

from math import log
from statistics import mean
from typing import Sequence

from .common import paired_prices, previous_z


def fit_hedge(dependent: Sequence[float], explanatory: Sequence[float]) -> tuple[float, float]:
    if len(dependent) != len(explanatory) or len(explanatory) < 2:
        raise ValueError("The fit requires two aligned series")
    center_x, center_y = mean(explanatory), mean(dependent)
    sum_squares = sum((value - center_x) ** 2 for value in explanatory)
    if sum_squares == 0:
        raise ValueError("Cannot fit a hedge to a constant series")
    slope = sum((x - center_x) * (y - center_y) for x, y in zip(explanatory, dependent)) / sum_squares
    return center_y - slope * center_x, slope


def demo() -> dict:
    first, second, _ = paired_prices()
    log_a = [log(value) for value in first]
    log_b = [log(value) for value in second]
    train_end, observation = 80, 100
    alpha, beta = fit_hedge(log_a[:train_end], log_b[:train_end])
    residual = [left - alpha - beta * right for left, right in zip(log_a, log_b)]
    residual_z = previous_z(residual[observation], residual[train_end:observation])
    distance = [
        (log_a[index] - log_a[index - 1]) - (log_b[index] - log_b[index - 1])
        for index in range(1, len(log_a))
    ]
    return {
        "fit_bars": train_end,
        "scored_bar": observation,
        "alpha": round(alpha, 6),
        "beta": round(beta, 6),
        "residual_z": round(residual_z, 4) if residual_z is not None else None,
        "one_bar_distance": round(distance[observation - 1], 6),
    }
