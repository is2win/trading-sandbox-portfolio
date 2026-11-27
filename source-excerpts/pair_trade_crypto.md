# Взвешенный центр спреда

Вес свечи ограничивает оборот менее ликвидной ноги с учётом коэффициента хеджа. Бегущее среднее отклонений обновляется по мере добавления свечей. Фрагмент использует NumPy.

Проект `pair_trade_crypto`. Ревизия `bbf36bf`, файл `reversion.py`, строки 26–45.

```python
def weights(close_y, close_x, volume_y, volume_x, beta):
    """Веса v5 по закрытым свечам; бар без объёма любой ноги весит ноль."""
    y, x = np.asarray(close_y, float), np.asarray(close_x, float)
    vy, vx = np.asarray(volume_y, float), np.asarray(volume_x, float)
    if not (np.isfinite(beta) and beta > 0):
        raise ValueError('AVWAP weights require positive beta')
    with np.errstate(invalid='ignore'):
        w = np.minimum(y*vy, x*vx/beta)
    return np.where(np.isfinite(w) & (w > 0), w, 0.)


def avwap_center(z, w):
    """Причинный центр: бегущее взвешенное среднее z; NaN до первого объёма."""
    z, w = np.asarray(z, float), np.asarray(w, float)
    if z.shape != w.shape or z.ndim != 1:
        raise ValueError('center requires one z per weight')
    total = np.cumsum(w)
    with np.errstate(invalid='ignore', divide='ignore'):
        center = np.cumsum(w*z)/total
    return np.where(total > 0, center, np.nan)
```
