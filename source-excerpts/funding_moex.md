# Стоимость пункта фьючерса в рублях

Стоимость шага делится на минимальный шаг цены. Результат переводит цену инструмента в рублёвый номинал контракта.

Проект `funding_moex`. Ревизия `3d23e46`, файл `static/app.js`, строки 168–176.

```javascript
function pointValue(f) { // ₽ за 1 пункт цены контракта; null — если ISS не отдал шаг цены
  const ms = f.MINSTEP, sp = f.STEPPRICE;
  if (!ms || !sp) return null; // не подставляем 1 ₽/пункт молча: иначе рубли искажены на порядки
  return sp / ms;
}
function notional(f, px) { // рублёвый нотионал контракта по цене px
  const pv = pointValue(f);
  return pv == null ? null : px * pv;
}
```
