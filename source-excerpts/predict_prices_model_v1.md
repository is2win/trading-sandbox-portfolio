# Функция потерь для квантильного прогноза

Функция усредняет асимметричный штраф по шагам прогноза и квантилям. Фрагмент использует NumPy.

Проект `predict_prices_model_v1`. Ревизия `d249aec`, файл `src/eval/metrics.py`, строки 50–58.

```python
def pinball_loss(y_true: np.ndarray, q_preds: np.ndarray, quantiles: np.ndarray) -> float:
    """Mean pinball loss across horizon × quantile grid.

    ``q_preds`` shape (n_horizon, n_quantiles), ``quantiles`` shape (n_quantiles,).
    """
    y = y_true[:, None]
    diff = y - q_preds
    loss = np.maximum(quantiles * diff, (quantiles - 1.0) * diff)
    return float(loss.mean())
```
