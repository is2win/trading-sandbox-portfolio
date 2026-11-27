# Накопительная AVWAP и полосы отклонения

Цикл от выбранной свечи накапливает объём и первые два взвешенных момента цены. Фрагмент читает свечи из `state.candles` и использует функцию `typicalPrice`.

Проект `avwap_bybit`. Ревизия `1109d53`, файл `frontend/app.js`, строки 243–279.

```javascript
/* Core: cumulative Anchored VWAP + volume-weighted std-dev bands. */
function computeAVWAP(anchorIndex, mode, withBands) {
  let cumPV = 0, cumV = 0, cumP2V = 0;
  const vwap = [];
  const bands = { u1: [], l1: [], u2: [], l2: [], u3: [], l3: [] };

  for (let i = anchorIndex; i < state.candles.length; i++) {
    const bar = state.candles[i];
    const tp = typicalPrice(bar, mode);
    const v = bar.volume > 0 ? bar.volume : 0;
    cumPV += tp * v;
    cumV += v;
    cumP2V += tp * tp * v;

    const w = cumV > 0 ? cumPV / cumV : tp;
    vwap.push({ time: bar.time, value: w });

    if (withBands) {
      const variance = cumV > 0 ? Math.max(0, cumP2V / cumV - w * w) : 0;
      const sd = Math.sqrt(variance);
      bands.u1.push({ time: bar.time, value: w + sd });
      bands.l1.push({ time: bar.time, value: w - sd });
      bands.u2.push({ time: bar.time, value: w + 2 * sd });
      bands.l2.push({ time: bar.time, value: w - 2 * sd });
      bands.u3.push({ time: bar.time, value: w + 3 * sd });
      bands.l3.push({ time: bar.time, value: w - 3 * sd });
    }
  }
  // Final value + σ at the latest bar — used by the market-control panel even
  // when the visible bands are switched off.
  let last = null;
  if (cumV > 0) {
    const value = cumPV / cumV;
    last = { value, sigma: Math.sqrt(Math.max(0, cumP2V / cumV - value * value)) };
  }
  return { vwap, bands, last };
}
```
