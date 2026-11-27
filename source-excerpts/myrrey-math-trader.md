# Классическая сетка уровней Мюррея

Диапазон между минимумом и максимумом делится на восемь равных интервалов. По краям добавляются продолжения сетки. Фрагмент использует `dataclass` и NumPy.

Проект `myrrey-math-trader`. Ревизия `9fd1a41`, файл `src/classic_murrey.py`, строки 25–45.

```python
@dataclass
class ClassicLevels:
    range_size: float
    octave: float
    levels: dict[str, float]


def compute_classic(highs: np.ndarray, lows: np.ndarray) -> ClassicLevels:
    hh = float(np.max(highs))
    ll = float(np.min(lows))
    rng = hh - ll
    if rng <= 0:
        # Degenerate; fall back to a tiny synthetic range
        rng = max(hh * 1e-4, 1e-6)
    octave = rng / 8.0
    base = {f"M{i}": ll + i * octave for i in range(9)}
    base["M-1"] = base["M0"] - octave
    base["M-2"] = base["M0"] - 2 * octave
    base["M+1"] = base["M8"] + octave
    base["M+2"] = base["M8"] + 2 * octave
    return ClassicLevels(range_size=rng, octave=octave, levels=base)
```
