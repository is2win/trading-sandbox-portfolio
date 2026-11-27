# RSI со сглаживанием Уайлдера

После стартового окна новые изменения обновляют сглаженные средние роста и падения. Код отдельно обрабатывает плоский ряд.

Проект `trade_terminal`. Ревизия `738abdf`, файл `web/js/indicators.js`, строки 133–145.

```javascript
/** RSI Уайлдера: первые N изменений — простое среднее, дальше сглаживание 1/N. */
export function rsi(vals, n) {
  const out = new Array(vals.length).fill(null);
  let ag = 0, al = 0;
  for (let i = 1; i < vals.length; i++) {
    const ch = vals[i] - vals[i - 1];
    const g = ch > 0 ? ch : 0, l = ch < 0 ? -ch : 0;
    if (i <= n) { ag += g / n; al += l / n; }
    else { ag = (ag * (n - 1) + g) / n; al = (al * (n - 1) + l) / n; }
    if (i >= n) out[i] = al === 0 ? (ag === 0 ? 50 : 100) : 100 - 100 / (1 + ag / al);
  }
  return out;
}
```
