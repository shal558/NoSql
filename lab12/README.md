# Лабораторная работа №12  
## Разработка и запуск воспроизводимого benchmark-сценария

**Дисциплина:** Проектирование и применение NoSQL-технологий  
**Вариант:** 01 — Каталог курсов (фильтр `departmentId + semester`)

### Цель
Разработать воспроизводимый эксперимент производительности MongoDB: измерить latency (P50/P95/P99), throughput (RPS) и ошибки, сравнить baseline и конфигурацию с составным индексом.

### Структура репозитория
```
lab12-benchmark/
├── README.md
├── requirements.txt
├── .env.example
├── seed.py                 # генерация 5000 документов (seed=42)
├── benchmark.py            # closed-loop тест (warm-up + 3 повтора)
├── explain_helper.py       # explain("executionStats") до/после
├── plot_charts.py          # графики P95 и RPS
├── results/
│   └── results.csv
├── charts/
│   ├── p95_latency.png
│   └── throughput_rps.png
├── json/
│   ├── access_patterns.json
│   ├── explain_summary.json
│   └── summary_stats.json
└── report/
    └── Lab12_Report.docx
```

### Быстрый старт
```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# 1. Данные
python seed.py

# 2. Explain (опционально)
python explain_helper.py

# 3. Benchmark (без индекса → с индексом)
python benchmark.py

# 4. Графики
python plot_charts.py
```

### Гипотеза
Составной индекс `{departmentId: 1, semester: 1}` уменьшит число просмотренных документов (`totalDocsExamined`) и P95 latency при данном распределении данных.

### Важно
- Используйте только собственный локальный стенд.
- Пароли/URI не коммитьте (`.env` в `.gitignore`).
- В `results.csv` и отчёте должны быть **ваши** измерения. Примерные числа в репозитории — шаблон.

### Критерии (100 баллов)
| Критерий | Баллы |
|----------|-------|
| Гипотеза, workload, SLO | 15 |
| Воспроизводимые данные и стенд | 15 |
| Рабочий benchmark, warm-up, повторы | 25 |
| Анализ explain и сравнение | 15 |
| Графики, таблицы, выводы | 20 |
| GitHub, README, защита | 10 |
