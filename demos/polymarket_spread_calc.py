"""Illustrate execution cost for complementary binary outcomes."""

from decimal import Decimal


def settle_pair(
    up_price: Decimal,
    down_price: Decimal,
    quantity: int,
    fee_per_contract: Decimal,
) -> dict:
    if not 0 <= up_price <= 1 or not 0 <= down_price <= 1 or quantity < 1:
        raise ValueError("Expected prices between 0 and 1 and a positive quantity")
    if fee_per_contract < 0:
        raise ValueError("The example assumes a non-negative flat fee")
    cost = quantity * (up_price + down_price + 2 * fee_per_contract)
    return {
        "quantity_each_leg": quantity,
        "pair_cost_usd": str(cost),
        "payout_for_either_resolution_usd": str(Decimal(quantity)),
        "illustrative_net_usd": str(Decimal(quantity) - cost),
        "break_even_down_price_usd": str(1 - up_price - 2 * fee_per_contract),
    }


def demo() -> dict:
    return settle_pair(Decimal("0.43"), Decimal("0.54"), 20, Decimal("0.01"))
