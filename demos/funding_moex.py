"""Compare costs and carry on an explicitly synthetic quote sheet."""

from decimal import Decimal
from typing import Sequence


def decompose(
    spot_ask: Decimal,
    quarterly_bid: Decimal,
    quarterly_ask: Decimal,
    perpetual_bid: Decimal,
    hypothetical_daily_funding: Sequence[Decimal],
    round_trip_fee: Decimal,
) -> dict:
    funding = sum(hypothetical_daily_funding, Decimal(0))
    scenarios = (
        ("long_spot_short_quarterly", quarterly_bid - spot_ask, Decimal(0)),
        ("long_spot_short_perpetual", perpetual_bid - spot_ask, funding),
        ("long_quarterly_short_perpetual", perpetual_bid - quarterly_ask, funding),
    )
    return {
        "assumption": "matched units and equal closing prices",
        "scenarios": {
            name: {
                "entry_basis_per_unit": str(basis),
                "funding_per_unit": str(scenario_funding),
                "round_trip_fee_per_unit": str(round_trip_fee),
                "hypothetical_net_per_unit": str(basis + scenario_funding - round_trip_fee),
            }
            for name, basis, scenario_funding in scenarios
        },
    }


def demo() -> dict:
    return decompose(
        spot_ask=Decimal("100.35"),
        quarterly_bid=Decimal("100.81"),
        quarterly_ask=Decimal("100.90"),
        perpetual_bid=Decimal("100.41"),
        hypothetical_daily_funding=list(map(Decimal, ("0.12", "-0.03", "0.14", "0.22", "0.09"))),
        round_trip_fee=Decimal("0.16"),
    )
