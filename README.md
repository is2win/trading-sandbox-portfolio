# Портфолио Романа для Trading Sandbox

В подборке собраны снимки интерфейсов, фрагменты исходных расчётов и автономные примеры на Python. Для снимков в зависимости от проекта использовались исторические или локальные демонстрационные данные. Примеры из `demos/` работают на синтетических данных и выводят JSON.

## Проекты

| Тема | Проекты |
| --- | --- |
| Статистический арбитраж и исполнение | [bybit_stat_arb](#bybit_stat_arb), [pair_trade_crypto](#pair_trade_crypto), [pair_trade_crypto_next_gen](#pair_trade_crypto_next_gen), [trade_terminal](#trade_terminal) |
| Поиск аналогов и прогнозирование | [dtw](#dtw), [predict_prices_model_v1](#predict_prices_model_v1) |
| Рыночная структура и возврат к среднему | [SMC_Signal_Scanner](#smc_signal_scanner), [KAMA_COMPOSITES](#kama_composites), [myrrey-math-trader](#myrrey-math-trader), [avwap_bybit](#avwap_bybit) |
| Анализ издержек и двухсторонних сделок | [polymarket-spread-calc](#polymarket-spread-calc), [funding_moex](#funding_moex) |

### bybit_stat_arb

**Цель** — отбирать пары бессрочных фьючерсов Bybit и оценивать условия возврата спреда к среднему.

**Результат** — сканер с моделями коинтеграции и distance. Он оценивает коэффициент хеджирования и z-score, а в сценарии сделки отдельно показывает вклад схождения спреда, фандинга и комиссий.

![Интерфейс или результат bybit_stat_arb](screenshots/bybit_stat_arb.jpg)

[Скриншот](screenshots/bybit_stat_arb.jpg) · [Фрагмент кода](source-excerpts/bybit_stat_arb.md) · [Пример Python](demos/bybit_stat_arb.py)

### pair_trade_crypto

**Цель** — проверить, как определение центра спреда меняет сигнал возврата к среднему.

**Результат** — монитор пар Bybit и лаборатория исторического воспроизведения, где на одном спреде можно сравнить якорный AVWAP, скользящий AVWAP и KAMA.

![Интерфейс или результат pair_trade_crypto](screenshots/pair_trade_crypto.png)

[Скриншот](screenshots/pair_trade_crypto.png) · [Фрагмент кода](source-excerpts/pair_trade_crypto.md) · [Пример Python](demos/pair_trade_crypto.py)

### pair_trade_crypto_next_gen

**Цель** — в одном рабочем пространстве анализировать пару, выставлять уровни риска и проверять исполнение двух ног.

**Результат** — прототип терминала с графиком A/B, нормированными к якорю ногами, сканером пар, уровнями на графике спреда и бумажным исполнением.

![Интерфейс или результат pair_trade_crypto_next_gen](screenshots/pair_trade_crypto_next_gen.jpg)

[Скриншот](screenshots/pair_trade_crypto_next_gen.jpg) · [Фрагмент кода](source-excerpts/pair_trade_crypto_next_gen.md) · [Пример Python](demos/pair_trade_crypto_next_gen.py)

### trade_terminal

**Цель** — пройти путь от гипотезы до прогона стратегии на истории в одном локальном интерфейсе.

**Результат** — график бессрочных фьючерсов Bybit, конструктор правил, бэктестер, перебор параметров и бумажное исполнение.

![Интерфейс или результат trade_terminal](screenshots/trade_terminal.jpg)

[Скриншот](screenshots/trade_terminal.jpg) · [Фрагмент кода](source-excerpts/trade_terminal.md) · [Пример Python](demos/trade_terminal.py)

### dtw

**Цель** — найти в истории фрагменты, похожие на выбранный участок цены по форме и допускающие сдвиги по времени.

**Результат** — интерфейс выбора участка и поиск непересекающихся аналогов по Dynamic Time Warping. Из движения после найденных аналогов строятся средняя траектория и диапазон квантилей.

![Интерфейс или результат dtw](screenshots/dtw.jpg)

[Скриншот](screenshots/dtw.jpg) · [Фрагмент кода](source-excerpts/dtw.md) · [Пример Python](demos/dtw.py)

### predict_prices_model_v1

**Цель** — исследовать прогноз траекторий криптофьючерсов на пятиминутных свечах.

**Результат** — пайплайн сравнения Chronos-2 и градиентного бустинга, интерфейс Streamlit для просмотра прогнозов и хронологическая проверка на отложенных данных. На скриншоте GBT не превзошла сезонный базовый прогноз в одном контрольном прогоне по BTCUSDT.

![Интерфейс или результат predict_prices_model_v1](screenshots/predict_prices_model_v1.jpg)

[Скриншот](screenshots/predict_prices_model_v1.jpg) · [Фрагмент кода](source-excerpts/predict_prices_model_v1.md) · [Пример Python](demos/predict_prices_model_v1.py)

### SMC_Signal_Scanner

**Цель** — формализовать разметку структуры рынка и поиск сетапов на нескольких таймфреймах.

**Результат** — сканер Bybit связывает контекст H4 с сигналами на 1, 5 и 15 минутах, отмечает сломы структуры и ценовые зоны, ранжирует кандидатов по совпадению признаков.

![Интерфейс или результат SMC_Signal_Scanner](screenshots/SMC_Signal_Scanner.jpg)

[Скриншот](screenshots/SMC_Signal_Scanner.jpg) · [Фрагмент кода](source-excerpts/SMC_Signal_Scanner.md) · [Пример Python](demos/smc_signal_scanner.py)

### KAMA_COMPOSITES

**Цель** — исследовать, как адаптивные средние Кауфмана могут выделять тренд, локальные движения и смену режима.

**Результат** — дашборд с шестью вариантами KAMA для разных задач и составными индикаторами на основе уровней Мюррея.

![Интерфейс или результат KAMA_COMPOSITES](screenshots/KAMA_COMPOSITES.jpg)

[Скриншот](screenshots/KAMA_COMPOSITES.jpg) · [Фрагмент кода](source-excerpts/KAMA_COMPOSITES.md) · [Пример Python](demos/kama_composites.py)

### myrrey-math-trader

**Цель** — проверить идеи возврата цены внутрь диапазона после выхода за край сетки Мюррея.

**Результат** — лаборатория классических и адаптивных сеток, с бэктестами и последовательной проверкой правил на более поздних временных отрезках.

![Интерфейс или результат myrrey-math-trader](screenshots/myrrey-math-trader.png)

[Скриншот](screenshots/myrrey-math-trader.png) · [Фрагмент кода](source-excerpts/myrrey-math-trader.md) · [Пример Python](demos/myrrey_math_trader.py)

### avwap_bybit

**Цель** — отслеживать средневзвешенную по объёму цену от нескольких выбранных событий или экстремумов.

**Результат** — интерактивный график бессрочных фьючерсов Bybit, где клик по свече ставит якорь AVWAP, а вокруг линии можно вывести полосы взвешенного стандартного отклонения.

![Интерфейс или результат avwap_bybit](screenshots/avwap_bybit.jpg)

[Скриншот](screenshots/avwap_bybit.jpg) · [Фрагмент кода](source-excerpts/avwap_bybit.md) · [Пример Python](demos/avwap_bybit.py)

### polymarket-spread-calc

**Цель** — оценивать стоимость и выплаты двух дополняющих друг друга позиций UP и DOWN для 15-минутных рынков BTC.

**Результат** — веб-калькулятор подбирает равный объём обеих ног, определяет цену безубыточности второй покупки и показывает выплаты по исходам с учётом заданной комиссии.

![Интерфейс или результат polymarket-spread-calc](screenshots/polymarket-spread-calc.jpg)

[Скриншот](screenshots/polymarket-spread-calc.jpg) · [Фрагмент кода](source-excerpts/polymarket-spread-calc.md) · [Пример Python](demos/polymarket_spread_calc.py)

### funding_moex

**Цель** — сравнивать связки спота, вечных и квартальных фьючерсов на Московской бирже.

**Результат** — монитор на данных MOEX ISS считает вклад базиса и фандинга, комиссии, подходящее соотношение ног и требования к капиталу для трёх типов связок.

![Интерфейс или результат funding_moex](screenshots/funding_moex.jpg)

[Скриншот](screenshots/funding_moex.jpg) · [Фрагмент кода](source-excerpts/funding_moex.md) · [Пример Python](demos/funding_moex.py)

## Запуск примеров

Нужен Python 3.9 или новее. Все примеры используют стандартную библиотеку и запускаются из каталога с `run.py`.

```sh
python3 -B run.py --list
python3 -B run.py dtw
python3 -B run.py
python3 -B -m unittest discover -s tests -v
```

Первая команда показывает названия, вторая запускает один пример, третья запускает все 12. [Оглавление фрагментов исходного кода](source-excerpts/README.md)
