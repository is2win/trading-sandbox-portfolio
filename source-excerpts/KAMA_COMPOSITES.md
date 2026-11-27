# Коэффициент сглаживания Кауфмана

Отношение направленного изменения к сумме абсолютных изменений задаёт скорость реакции средней. Фрагмент методов класса использует pandas и `_safe_divide` из модуля.

Проект `KAMA_COMPOSITES`. Ревизия `1406d07`, файл `indicator/kama_system.py`, строки 407–434.

```python
    @staticmethod
    def efficiency_ratio(close: pd.Series, period: int) -> pd.Series:
        """
        Calculate Efficiency Ratio (ER) - NON-REPAINTING.
        
        ER = |Change| / Sum(|Changes|)
        Range: [0, 1]
        - 1 = perfect trend (no noise)
        - 0 = pure noise (no trend)
        
        Uses only past data, so closed bar values never change.
        """
        change = (close - close.shift(period)).abs()
        volatility = (close - close.shift(1)).abs().rolling(window=period, min_periods=1).sum()
        er = _safe_divide(change, volatility, 0.0)
        return er.clip(0, 1).fillna(0)
    
    @staticmethod
    def smoothing_constant(er: pd.Series, fast: int, slow: int) -> pd.Series:
        """
        Calculate adaptive Smoothing Constant (SC).
        
        SC = (ER * (fast_sc - slow_sc) + slow_sc)^2
        """
        fast_sc = 2 / (fast + 1)
        slow_sc = 2 / (slow + 1)
        sc = (er * (fast_sc - slow_sc) + slow_sc) ** 2
        return sc
```
