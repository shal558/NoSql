# Лабораторная работа №14 — вариант 8 (Медиатека)

## Состав
- `monitor.py` — создаёт 300 синтетических карточек видео и измеряет 120 чтений.
- `dashboard.py` — рассчитывает P50/P95/P99, Error Rate, Throughput и строит 3 графика.
- `diagnostics.js` — команды проверки MongoDB и сравнения плана запроса до/после индекса.
- `metrics.csv` — демонстрационный набор данных для проверки построения отчёта.
- `report.pdf` — отчёт по лабораторной.
- `charts/` — графики, построенные по демонстрационному CSV.

## Установка
1. Установить Python 3.10+ и MongoDB Community Server.
2. Установить библиотеки:
   `pip install pymongo matplotlib`
3. Убедиться, что локальный MongoDB запущен.
4. При необходимости задать `MONGO_URI`:
   - Windows PowerShell: `$env:MONGO_URI="mongodb://localhost:27017"`
   - Linux/macOS: `export MONGO_URI="mongodb://localhost:27017"`

## Запуск реального эксперимента
Выполнить три запуска, чтобы получить три серии измерений:
`python monitor.py --run-id run1`
`python monitor.py --run-id run2`
`python monitor.py --run-id run3`

Затем построить графики и расчёты:
`python dashboard.py`

Каждый запуск заново создаёт только учебные документы с `source=lab14_variant8` в базе `lab14_monitoring`. Не запускайте скрипт на производственной базе.

## Диагностика индекса
Открыть `mongosh`, выполнить содержимое `diagnostics.js`. Сравнить `executionStats.totalDocsExamined`, `totalKeysExamined` и `executionStages.stage` до/после индекса.

## Важное замечание о приложенных результатах
Приложенный `metrics.csv` и графики — демонстрационные данные, чтобы показать формат результата и проверить построение дашборда без подключения к MongoDB. Для сдачи фактических измерений запустите `monitor.py` три раза на своём стенде и повторно выполните `dashboard.py`. Не выдавайте демонстрационные значения за результаты реального запуска.
