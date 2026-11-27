"""Run any of the offline case studies and emit reproducible JSON."""

import argparse
import json

from demos import (
    avwap_bybit,
    bybit_stat_arb,
    dtw,
    funding_moex,
    kama_composites,
    myrrey_math_trader,
    pair_trade_crypto,
    pair_trade_crypto_next_gen,
    polymarket_spread_calc,
    predict_prices_model_v1,
    smc_signal_scanner,
    trade_terminal,
)


DEMOS = {
    "SMC_Signal_Scanner": smc_signal_scanner.demo,
    "dtw": dtw.demo,
    "polymarket-spread-calc": polymarket_spread_calc.demo,
    "KAMA_COMPOSITES": kama_composites.demo,
    "bybit_stat_arb": bybit_stat_arb.demo,
    "pair_trade_crypto": pair_trade_crypto.demo,
    "pair_trade_crypto_next_gen": pair_trade_crypto_next_gen.demo,
    "trade_terminal": trade_terminal.demo,
    "predict_prices_model_v1": predict_prices_model_v1.demo,
    "myrrey-math-trader": myrrey_math_trader.demo,
    "funding_moex": funding_moex.demo,
    "avwap_bybit": avwap_bybit.demo,
}


def main() -> None:
    parser = argparse.ArgumentParser(description="Автономные примеры на синтетических данных")
    parser.add_argument("case", nargs="?", default="all", choices=("all", *DEMOS))
    parser.add_argument("--list", action="store_true", help="показать названия примеров")
    args = parser.parse_args()
    if args.list:
        print("\n".join(DEMOS))
        return

    selected = DEMOS if args.case == "all" else {args.case: DEMOS[args.case]}
    output = {"data": "synthetic", "examples": {name: run() for name, run in selected.items()}}
    print(json.dumps(output, indent=2, ensure_ascii=False, allow_nan=False))


if __name__ == "__main__":
    main()
