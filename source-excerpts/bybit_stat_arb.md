# Остаток линейной регрессии

Метод объекта оценивает наклон и свободный член, возвращает остатки и R². Остатки служат основой спреда в коинтеграционной ветке.

Проект `bybit_stat_arb`. Ревизия `9e2ebe9`, файл `js/quant.js`, строки 102–120.

```javascript
  // простая OLS y = a + b·x
  ols(x, y) {
    const n = x.length;
    let sx = 0, sy = 0;
    for (let i = 0; i < n; i++) { sx += x[i]; sy += y[i]; }
    const mx = sx / n, my = sy / n;
    let cxy = 0, cxx = 0;
    for (let i = 0; i < n; i++) { const d = x[i] - mx; cxy += d * (y[i] - my); cxx += d * d; }
    const b = cxx > 0 ? cxy / cxx : 0;
    const a = my - b * mx;
    const resid = new Float64Array(n);
    let sse = 0, sst = 0;
    for (let i = 0; i < n; i++) {
      resid[i] = y[i] - a - b * x[i];
      sse += resid[i] * resid[i];
      const d = y[i] - my; sst += d * d;
    }
    return { a, b, resid, r2: sst > 0 ? 1 - sse / sst : 0 };
  },
```
