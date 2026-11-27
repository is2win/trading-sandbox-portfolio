# Выплата при двух исходах

Из выплаты каждой стороны вычитаются общие затраты. `qty_1` и `q2a` задают число долей, `spent_1` и `s2a` задают стоимость двух покупок.

Проект `polymarket-spread-calc`. Ревизия `2ae5b37`, файл `app.py`, строки 142–147.

```python
        total_a = spent_1 + s2a
        # If side1 wins: payout = qty_1
        # If side2 wins: payout = q2a
        profit_side1_wins = qty_1 - total_a
        profit_side2_wins = q2a - total_a
        min_profit = min(profit_side1_wins, profit_side2_wins)
```
