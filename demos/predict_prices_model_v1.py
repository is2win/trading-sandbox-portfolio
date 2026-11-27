"""Show a chronological forecast evaluation against a flat-price baseline."""

from statistics import mean, median
from typing import Sequence

from .common import candles


def forecast(history: Sequence[float], horizon: int, lookback: int) -> list[float]:
    if horizon < 1 or lookback < 1 or len(history) <= lookback:
        raise ValueError("Expected historical data, a positive lookback and forecast horizon")
    drift = (history[-1] - history[-1 - lookback]) / lookback
    return [history[-1] + drift * step for step in range(1, horizon + 1)]


def demo() -> dict:
    prices = [bar.close for bar in candles(120, seed=91)]
    horizon, lookback, split = 5, 8, 72
    known_errors = [
        abs(prediction - observed)
        for cutoff in range(lookback + 1, split - horizon + 1, horizon)
        for prediction, observed in zip(forecast(prices[:cutoff], horizon, lookback), prices[cutoff:cutoff + horizon])
    ]
    calibration_error = median(known_errors)
    predictions, observations, baseline = [], [], []
    for cutoff in range(split, len(prices) - horizon + 1, horizon):
        predictions.extend(forecast(prices[:cutoff], horizon, lookback))
        observations.extend(prices[cutoff:cutoff + horizon])
        baseline.extend([prices[cutoff - 1]] * horizon)

    return {
        "model": "local linear drift",
        "first_test_bar": split,
        "forecast_horizon": horizon,
        "test_observations": len(observations),
        "test_mae_model": round(mean(abs(estimate - actual) for estimate, actual in zip(predictions, observations)), 4),
        "test_mae_flat": round(mean(abs(estimate - actual) for estimate, actual in zip(baseline, observations)), 4),
        "last_forecast": [round(value, 4) for value in predictions[-horizon:]],
        "last_actual": [round(value, 4) for value in observations[-horizon:]],
        "calibration_median_abs_error": round(calibration_error, 4),
    }
