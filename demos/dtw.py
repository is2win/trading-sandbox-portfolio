"""Find similar shapes in a synthetic archive using Dynamic Time Warping."""

from math import inf, sqrt
from statistics import mean, pstdev
from typing import Sequence

from .common import candles


def normalize(values: Sequence[float]) -> list[float]:
    center, scale = mean(values), pstdev(values)
    return [(value - center) / scale for value in values] if scale else [0.0] * len(values)


def distance(left: Sequence[float], right: Sequence[float]) -> float:
    if not left or not right:
        raise ValueError("DTW requires two non-empty sequences")
    previous = [0.0] + [inf] * len(right)
    for left_value in left:
        current = [inf]
        for index, right_value in enumerate(right, 1):
            alignment_cost = min(current[-1], previous[index], previous[index - 1])
            current.append((left_value - right_value) ** 2 + alignment_cost)
        previous = current
    return sqrt(previous[-1])


def demo() -> dict:
    closes = [bar.close for bar in candles(148, seed=71)]
    window, horizon, match_limit = 15, 5, 3
    query_start = len(closes) - window
    query = normalize(closes[query_start:])
    candidates = [
        (distance(query, normalize(closes[start : start + window])), start)
        for start in range(query_start - window - horizon + 1)
    ]
    matches = []
    for _, start in sorted(candidates):
        end = start + window + horizon
        if any(start < other_end and end > other_start for other_start, other_end in matches):
            continue
        matches.append((start, end))
        if len(matches) == match_limit:
            break

    paths = []
    for start, end in matches:
        window_end = start + window
        anchor = closes[window_end - 1]
        paths.append([(close / anchor - 1) * 100 for close in closes[window_end:end]])

    return {
        "query_start": query_start,
        "analogue_starts": [start for start, _ in matches],
        "mean_follow_through_pct": [round(mean(step), 4) for step in zip(*paths)],
        "min_follow_through_pct": [round(min(step), 4) for step in zip(*paths)],
        "max_follow_through_pct": [round(max(step), 4) for step in zip(*paths)],
    }
