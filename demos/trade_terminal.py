"""Demonstrate next-open execution and a small grid of rule parameters."""

from statistics import mean
from typing import Sequence

from .common import Candle, candles


def backtest(bars: Sequence[Candle], period: int, fee_bps: int) -> dict:
    if period < 1 or len(bars) < period + 1 or fee_bps < 0:
        raise ValueError("Expected a full lookback, an execution bar and non-negative fees")
    close = [bar.close for bar in bars]
    fee = fee_bps / 10_000
    position_price = None
    equity = 1000.0
    ledger = []
    for index in range(period, len(bars)):
        known_prices = close[index - period : index]
        long_signal = known_prices[-1] > mean(known_prices)
        if long_signal and position_price is None:
            fill = bars[index].open
            position_price = fill * (1 + fee)
            ledger.append({"bar": index, "action": "buy", "fill_price": round(fill, 4)})
        elif not long_signal and position_price is not None:
            fill = bars[index].open
            equity *= fill * (1 - fee) / position_price
            position_price = None
            ledger.append({"bar": index, "action": "sell", "fill_price": round(fill, 4)})

    if position_price is not None:
        fill = close[-1]
        equity *= fill * (1 - fee) / position_price
        ledger.append({"bar": len(bars) - 1, "action": "settle_at_close", "fill_price": round(fill, 4)})

    return {"sma_period": period, "fee_bps_per_fill": fee_bps, "final_units": round(equity, 4), "fills": ledger}


def demo() -> dict:
    bars = candles(95, seed=37)
    results = [backtest(bars, period, fee_bps=9) for period in (8, 13, 21)]
    grid = [
        {"sma_period": result["sma_period"], "simulated_fills": len(result["fills"]), "final_units": result["final_units"]}
        for result in results
    ]
    return {"parameter_grid": grid, "example_ledger": results[1]["fills"]}
