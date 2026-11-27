"""Show two normalized legs and an anchor-relative spread."""

from typing import Sequence


def anchored_spread(
    first: Sequence[float], second: Sequence[float], anchor: int
) -> tuple[list[float], list[float], list[float]]:
    if not 0 <= anchor < len(first) or len(first) != len(second):
        raise ValueError("Expected aligned series and a valid anchor")
    if any(value <= 0 for series in (first, second) for value in series):
        raise ValueError("Anchored ratios require positive prices")
    leg_a = [value / first[anchor] for value in first[anchor:]]
    leg_b = [value / second[anchor] for value in second[anchor:]]
    return leg_a, leg_b, [left / right for left, right in zip(leg_a, leg_b)]


def demo() -> dict:
    first = [100, 102, 104, 105, 103, 106, 102, 101, 100]
    second = [100, 101, 103, 104, 103, 103, 104, 103, 102]
    anchor = 2
    leg_a, leg_b, spread = anchored_spread(first, second, anchor)
    lower_level, upper_level = 0.98, 1.015
    touches = [
        {"bar": anchor + index, "side": "upper" if value >= upper_level else "lower"}
        for index, value in enumerate(spread)
        if value <= lower_level or value >= upper_level
    ]
    return {
        "anchor_bar": anchor,
        "normalized_leg_a": [round(value, 5) for value in leg_a],
        "normalized_leg_b": [round(value, 5) for value in leg_b],
        "anchored_spread": [round(value, 5) for value in spread],
        "chart_levels": [lower_level, upper_level],
        "level_touches": touches,
    }
