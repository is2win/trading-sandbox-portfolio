# Портфолио Романа для Trading Sandbox

[Открыть портфолио](https://is2win.github.io/trading-sandbox-portfolio/)

В подборке есть снимки исходных интерфейсов на публичных данных Bybit, MOEX и Polymarket. Под каждым снимком указан инструмент, период или время среза и источник данных. Автономные примеры из `demos/` используют синтетические данные.

## Проекты

[pair_trade_crypto](#pair_trade_crypto) · [bybit_stat_arb](#bybit_stat_arb) · [pair_trade_crypto_next_gen](#pair_trade_crypto_next_gen) · [trade_terminal](#trade_terminal) · [dtw](#dtw) · [predict_prices_model_v1](#predict_prices_model_v1) · [KAMA_COMPOSITES](#kama_composites) · [myrrey-math-trader](#myrrey-math-trader) · [SMC_Signal_Scanner](#smc_signal_scanner) · [avwap_bybit](#avwap_bybit) · [polymarket-spread-calc](#polymarket-spread-calc) · [funding_moex](#funding_moex)

### pair_trade_crypto

**Цель**

Проверить, как выбор центра спреда меняет сценарии возврата к среднему.

**Задачи**

- Синхронизировать свечи двух ног и оценить коэффициент хеджирования.
- Сравнить якорный AVWAP, скользящий AVWAP и KAMA на исторической точке.

**Результат**

Монитор пар Bybit и лаборатория, где можно воспроизвести ход спреда после выбранной точки и сравнить модели центра.

![Экран проекта pair_trade_crypto](screenshots/pair_trade_crypto.jpg)

Bybit USDT Perpetual. Часовые свечи ETHUSDT и SOLUSDT. График начинается 13 ноября. Оценка параметров 15–22 ноября и просмотр 22–25 ноября 2026 UTC. [Bybit Kline](https://bybit-exchange.github.io/docs/v5/market/kline)

[Скриншот](screenshots/pair_trade_crypto.jpg) · [Фрагмент исходного кода](source-excerpts/pair_trade_crypto.md) · [Пример Python](demos/pair_trade_crypto.py)

### bybit_stat_arb

**Цель**

Отбирать пары бессрочных фьючерсов для исследования возврата спреда.

**Задачи**

- Сравнивать кандидатов по коинтеграции и методу расстояния на логарифмах цен.
- Оценивать коэффициент хеджирования и z-score, отдельно считать фандинг и комиссии.

**Результат**

Сканер ранжирует пары и показывает статистику спреда и составляющие расчётного сценария сделки.

![Экран проекта bybit_stat_arb](screenshots/bybit_stat_arb.jpg)

Часовые свечи 24 бессрочных USDT-фьючерсов. Снимок тикеров с bid/ask и оценкой текущего фандинга 27 ноября в 19:48:41 МСК. При сканировании использована опубликованная история фандинга. [Bybit Kline](https://bybit-exchange.github.io/docs/v5/market/kline) · [Bybit Tickers](https://bybit-exchange.github.io/docs/v5/market/tickers) · [Bybit Funding History](https://bybit-exchange.github.io/docs/v5/market/history-fund-rate)

[Скриншот](screenshots/bybit_stat_arb.jpg) · [Фрагмент исходного кода](source-excerpts/bybit_stat_arb.md) · [Пример Python](demos/bybit_stat_arb.py)

### pair_trade_crypto_next_gen

**Цель**

Анализировать пару A/B и планировать исполнение обеих ног в одном интерфейсе.

**Задачи**

- Синхронизировать ноги и нормировать их в выбранной точке.
- Показывать отношение цен и уровни риска на одном графике.

**Результат**

Парный терминал с графиком спреда, сканером, заявкой на две ноги и бумажным режимом.

![Экран проекта pair_trade_crypto_next_gen](screenshots/pair_trade_crypto_next_gen.jpg)

Bybit USDT Perpetual. Часовые свечи HYPEUSDT и ADAUSDT с 13 по 26 ноября 2026 UTC. Якорь 20 ноября в 00:00 UTC. Баланс 10 000 USDT задан для бумажного счёта. [Bybit Kline](https://bybit-exchange.github.io/docs/v5/market/kline)

[Скриншот](screenshots/pair_trade_crypto_next_gen.jpg) · [Фрагмент исходного кода](source-excerpts/pair_trade_crypto_next_gen.md) · [Пример Python](demos/pair_trade_crypto_next_gen.py)

### trade_terminal

**Цель**

Проверять правила для бессрочных фьючерсов Bybit на истории и в бумажном режиме.

**Задачи**

- Строить графики и индикаторы, задавать правила входа и выхода.
- Прогонять стратегию и перебирать параметры, моделировать исполнение заявок.

**Результат**

Локальный терминал с конструктором стратегий, бэктестером, оптимизацией и бумажным счётом.

![Экран проекта trade_terminal](screenshots/trade_terminal.jpg)

Bybit BTCUSDT USDT Perpetual, 500 свечей по 15 минут с 21 ноября 19:00 по 26 ноября 23:45 UTC. Стартовый баланс задан в бумажном режиме. [Bybit Kline](https://bybit-exchange.github.io/docs/v5/market/kline)

[Скриншот](screenshots/trade_terminal.jpg) · [Фрагмент исходного кода](source-excerpts/trade_terminal.md) · [Пример Python](demos/trade_terminal.py)

### dtw

**Цель**

Находить похожие по форме ценовые участки и изучать, что следовало за ними.

**Задачи**

- Нормировать окна и сравнивать их с помощью DTW или DDTW.
- Отбирать неперекрывающиеся совпадения и агрегировать их продолжения.

**Результат**

Интерфейс выделяет образец на графике, показывает аналоги, среднюю траекторию и квантильный диапазон исторических продолжений.

![Экран проекта dtw](screenshots/dtw.jpg)

Bybit BTCUSDT USDT Perpetual, свечи 15 минут. Доступная история с 22 февраля по 22 мая 2026 UTC. Паттерн 22 мая, 11:00–16:45 UTC. [Bybit Kline](https://bybit-exchange.github.io/docs/v5/market/kline)

[Скриншот](screenshots/dtw.jpg) · [Фрагмент исходного кода](source-excerpts/dtw.md) · [Пример Python](demos/dtw.py)

### predict_prices_model_v1

**Цель**

Проверить, дают ли модели временных рядов и бустинг преимущество над базовыми прогнозами.

**Задачи**

- Собрать 5-минутные свечи, фандинг и признаки, подготовить разбиения по времени.
- Запускать Chronos-2 и градиентный бустинг, сравнивать метрики с базовыми моделями.

**Результат**

Исследовательский пайплайн и Streamlit для просмотра прогнозов и walk-forward проверок.

![Экран проекта predict_prices_model_v1](screenshots/predict_prices_model_v1.jpg)

Bybit BTCUSDT USDT Perpetual, свечи по 5 минут и опубликованные ставки фандинга. История с 28 сентября по 26 ноября 2026 UTC. В отдельном 12-часовом тесте на 20 окнах GBT показала 50% точности направления, сезонный ориентир — 45%. Прогон не прошёл критерий, который требует превзойти и базовую модель, и уровень случайного угадывания. [Bybit Kline](https://bybit-exchange.github.io/docs/v5/market/kline) · [Bybit Funding History](https://bybit-exchange.github.io/docs/v5/market/history-fund-rate)

[Скриншот](screenshots/predict_prices_model_v1.jpg) · [Фрагмент исходного кода](source-excerpts/predict_prices_model_v1.md) · [Пример Python](demos/predict_prices_model_v1.py)

### KAMA_COMPOSITES

**Цель**

Изучить адаптивное сглаживание и описывать режим рынка составными признаками.

**Задачи**

- Рассчитывать коэффициент эффективности и варианты адаптивной средней для разных задач.
- Строить составные индикаторы на уровнях Мюррея.

**Результат**

Модуль с шестью конфигурациями KAMA и Dash-интерфейс со свечами и индикаторами давления, тренда и импульса.

![Экран проекта KAMA_COMPOSITES](screenshots/KAMA_COMPOSITES.jpg)

Bybit BTCUSDT USDT Perpetual, свечи 15 минут. Последние 200 свечей с 20 мая 22:00 по 22 мая 23:45 UTC. [Bybit Kline](https://bybit-exchange.github.io/docs/v5/market/kline)

[Скриншот](screenshots/KAMA_COMPOSITES.jpg) · [Фрагмент исходного кода](source-excerpts/KAMA_COMPOSITES.md) · [Пример Python](demos/kama_composites.py)

### myrrey-math-trader

**Цель**

Формализовать отбой от уровней и возврат к центру ценового диапазона.

**Задачи**

- Построить классическую сетку из восьми интервалов и адаптивные варианты.
- Сравнить правила отбоя и симуляции на исторических отрезках с учётом комиссий.

**Результат**

Исследовательский Dash-интерфейс с сетками на графике, таблицами отбоев и результатами симуляций.

![Экран проекта myrrey-math-trader](screenshots/myrrey-math-trader.jpg)

Bybit BTCUSDT USDT Perpetual, часовые свечи. На графике 18–22 мая 2026 UTC. Исследовательское окно начинается 23 мая 2025. [Bybit Kline](https://bybit-exchange.github.io/docs/v5/market/kline)

[Скриншот](screenshots/myrrey-math-trader.jpg) · [Фрагмент исходного кода](source-excerpts/myrrey-math-trader.md) · [Пример Python](demos/myrrey_math_trader.py)

### SMC_Signal_Scanner

**Цель**

Формализовать ручной поиск сетапов Smart Money Concepts на нескольких таймфреймах.

**Задачи**

- Учитывать контекст H4, находить сломы структуры, блоки и ценовые разрывы.
- Объединять уровни в зоны и ранжировать сценарии по качеству и соотношению риска и цели.

**Результат**

Dash-сканер Bybit с настройками 1/5/15 минут и отдельным анализатором размеченного графика.

![Экран проекта SMC_Signal_Scanner](screenshots/SMC_Signal_Scanner.jpg)

Bybit BTCUSDT USDT Perpetual, 500 свечей по 15 минут с 17 мая 19:00 по 22 мая 23:45 UTC. [Bybit Kline](https://bybit-exchange.github.io/docs/v5/market/kline)

[Скриншот](screenshots/SMC_Signal_Scanner.jpg) · [Фрагмент исходного кода](source-excerpts/SMC_Signal_Scanner.md) · [Пример Python](demos/smc_signal_scanner.py)

### avwap_bybit

**Цель**

Измерять отклонение цены от средневзвешенной цены, рассчитанной от выбранного события.

**Задачи**

- Закреплять несколько якорей на свечах бессрочного фьючерса.
- Рассчитывать AVWAP и полосы взвешенного стандартного отклонения.

**Результат**

Интерактивный график Bybit с отдельными линиями и полосами для каждого якоря.

![Экран проекта avwap_bybit](screenshots/avwap_bybit.jpg)

Bybit BTCUSDT USDT Perpetual, 500 часовых свечей, 6 ноября 20:00 — 27 ноября 16:00 UTC по времени закрытия последней свечи. Якоря 19 ноября 13:00 и 25 ноября 14:00 UTC. [Bybit Kline](https://bybit-exchange.github.io/docs/v5/market/kline)

[Скриншот](screenshots/avwap_bybit.jpg) · [Фрагмент исходного кода](source-excerpts/avwap_bybit.md) · [Пример Python](demos/avwap_bybit.py)

### polymarket-spread-calc

**Цель**

Оценивать совместную покупку Up и Down в 15-минутном рынке на BTC.

**Задачи**

- Балансировать количество контрактов и рассчитывать порог цены второй ноги.
- Сравнивать расходы и выплаты для разных цен с учётом выбранной комиссии.

**Результат**

Веб-калькулятор показывает порог безубыточности и таблицу сценариев по двум исходам.

![Экран проекта polymarket-spread-calc](screenshots/polymarket-spread-calc.jpg)

Рынок BTC Up or Down на 27 ноября 19:45–20:00 МСК. Два лучших ask получены одним запросом стаканов около 19:46:51 МСК. Размер заявки и выбор комиссии служат параметрами расчёта. [Рынок Polymarket](https://polymarket.com/event/btc-updown-15m-1795797900) · [Стаканы Polymarket](https://docs.polymarket.com/market-data/prices-order-books)

[Скриншот](screenshots/polymarket-spread-calc.jpg) · [Фрагмент исходного кода](source-excerpts/polymarket-spread-calc.md) · [Пример Python](demos/polymarket_spread_calc.py)

### funding_moex

**Цель**

Сопоставлять связки спота, квартального и бессрочного фьючерсов на Московской бирже.

**Задачи**

- Подбирать соотношение ног с учётом лотов, номинала и гарантийного обеспечения.
- Раздельно оценивать фандинг, схождение цен и комиссии.

**Результат**

Монитор рассчитывает и ранжирует сценарии хеджирования по издержкам и требуемому капиталу.

![Экран проекта funding_moex](screenshots/funding_moex.jpg)

Срез MOEX ISS от 27 ноября 2026 года, 19:47:32 МСК. Источники FORTS, TQBR, CETS, серия ежедневных ставок фандинга и курсы ЦБ РФ. В таблице указано время обновления инструментов. [MOEX ISS FORTS](https://iss.moex.com/iss/engines/futures/markets/forts/securities.json) · [MOEX ISS TQBR](https://iss.moex.com/iss/engines/stock/markets/shares/boards/TQBR/securities.json) · [MOEX ISS CETS](https://iss.moex.com/iss/engines/currency/markets/selt/boards/CETS/securities.json) · [Курсы ЦБ РФ](https://www.cbr.ru/scripts/XML_daily.asp)

[Скриншот](screenshots/funding_moex.jpg) · [Фрагмент исходного кода](source-excerpts/funding_moex.md) · [Пример Python](demos/funding_moex.py)

## Запуск примеров

Нужен Python 3.9 или новее. Все примеры используют стандартную библиотеку и запускаются из каталога с `run.py`.

```sh
python3 -B run.py --list
python3 -B run.py dtw
python3 -B run.py
python3 -B -m unittest discover -s tests -v
```

[Оглавление фрагментов исходного кода](source-excerpts/README.md)
