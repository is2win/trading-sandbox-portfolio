# Фрактальные экстремумы

Сравнение максимумов и минимумов с соседними свечами. Пивот подтверждается только после закрытия правых свечей. Фрагмент использует pandas и тип `Pivot` из модуля.

Проект `SMC_Signal_Scanner`. Ревизия `cd5f23c`, файл `backend/app/core/structure.py`, строки 357–426.

```python
def fractal_pivots(
    df: pd.DataFrame,
    left_bars: int = 3,
    right_bars: int = 2,
    end_index: Optional[int] = None,
) -> List[Pivot]:
    """
    Ищет пивоты по фрактальному методу (N-Bar Swing).
    
    По методологии SMC из гайдов:
    - Swing High = свеча с HIGH выше, чем HIGH у N свечей слева И справа
    - Swing Low = свеча с LOW ниже, чем LOW у N свечей слева И справа
    
    Args:
        df: DataFrame с OHLCV
        left_bars: Количество свечей слева для подтверждения (обычно 2-5)
        right_bars: Количество свечей справа для подтверждения (обычно 2-5)
        end_index: Если задан, анализируется только диапазон [0, end_index]
    
    Returns:
        Список пивотов, отсортированный по индексу
    """
    if df.empty:
        return []

    df_slice = df if end_index is None else df.iloc[: end_index + 1]
    
    if len(df_slice) < left_bars + right_bars + 1:
        return []
    
    high = df_slice["high"].to_numpy()
    low = df_slice["low"].to_numpy()
    ts = df_slice["timestamp"]
    idx_map = df_slice.index.to_list()
    
    pivots: List[Pivot] = []
    
    for i in range(left_bars, len(df_slice) - right_bars):
        # Проверка Swing High: HIGH[i] > все HIGH слева И справа
        is_swing_high = True
        for j in range(1, left_bars + 1):
            if high[i] <= high[i - j]:
                is_swing_high = False
                break
        if is_swing_high:
            for j in range(1, right_bars + 1):
                if high[i] <= high[i + j]:
                    is_swing_high = False
                    break
        
        if is_swing_high:
            pivots.append(Pivot(idx_map[i], ts.iloc[i], high[i], "H"))
        
        # Проверка Swing Low: LOW[i] < все LOW слева И справа
        is_swing_low = True
        for j in range(1, left_bars + 1):
            if low[i] >= low[i - j]:
                is_swing_low = False
                break
        if is_swing_low:
            for j in range(1, right_bars + 1):
                if low[i] >= low[i + j]:
                    is_swing_low = False
                    break
        
        if is_swing_low:
            pivots.append(Pivot(idx_map[i], ts.iloc[i], low[i], "L"))
    
    # Сортировка по индексу
    return sorted(pivots, key=lambda p: p.index)
```
