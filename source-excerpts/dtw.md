# Расстояние Dynamic Time Warping

Матрица динамического программирования ищет маршрут с минимальной суммой квадратов отклонений. На вход поступают уже нормализованные последовательности.

Проект `dtw`. Ревизия `2d7fd05`, файл `backend/app/core/dtw.py`, строки 170–197.

```python
def dtw_distance_python(seq1: list[float], seq2: list[float]) -> float:
    """
    Pure Python DTW implementation as fallback.
    
    Args:
        seq1: First sequence (normalized)
        seq2: Second sequence (normalized)
        
    Returns:
        DTW distance (cumulative squared distance)
    """
    m, n = len(seq1), len(seq2)
    
    # Initialize DP table
    dtw = [[float('inf')] * (n + 1) for _ in range(m + 1)]
    dtw[0][0] = 0.0
    
    # Fill the table
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            cost = (seq1[i - 1] - seq2[j - 1]) ** 2
            dtw[i][j] = cost + min(
                dtw[i - 1][j],      # insertion
                dtw[i][j - 1],      # deletion
                dtw[i - 1][j - 1],  # match
            )
    
    return dtw[m][n]
```
