"""
Расчёт SLI и построение трёх графиков по metrics.csv.
Запуск: python dashboard.py
Требуется: pip install matplotlib
"""
import csv
import statistics
from pathlib import Path
import matplotlib.pyplot as plt

with open("metrics.csv", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

if not rows:
    raise SystemExit("metrics.csv не содержит измерений")

latencies = [float(r["latency_ms"]) for r in rows if r["success"] == "1"]
errors = sum(r["success"] != "1" for r in rows)
total = len(rows)

def percentile(values, q):
    """Линейная интерполяция процентиля."""
    if not values:
        return None
    values = sorted(values)
    pos = (len(values) - 1) * q
    low = int(pos)
    high = min(low + 1, len(values) - 1)
    return values[low] + (values[high] - values[low]) * (pos - low)

error_rate = errors / total * 100
duration_ms = max(float(r["run_duration_ms"]) for r in rows)
# При нескольких запусках throughput рассчитывается отдельно по каждому запуску.
print(f"Всего запросов: {total}; ошибок: {errors}")
print(f"P50={percentile(latencies, .50):.3f} ms")
print(f"P95={percentile(latencies, .95):.3f} ms")
print(f"P99={percentile(latencies, .99):.3f} ms")
print(f"Error rate={error_rate:.3f}%")

print("\\nМетрики по запускам:")
for run_id in sorted(set(r["run_id"] for r in rows)):
    subset = [r for r in rows if r["run_id"] == run_id]
    good = [float(r["latency_ms"]) for r in subset if r["success"] == "1"]
    bad = sum(r["success"] != "1" for r in subset)
    elapsed = max(float(r["run_duration_ms"]) for r in subset) / 1000
    throughput = len(subset) / elapsed if elapsed > 0 else 0
    print(f"{run_id}: n={len(subset)}, errors={bad}, "
          f"P50={percentile(good,.50):.3f} ms, "
          f"P95={percentile(good,.95):.3f} ms, "
          f"P99={percentile(good,.99):.3f} ms, "
          f"throughput={throughput:.2f} req/s")

Path("charts").mkdir(exist_ok=True)

plt.figure(figsize=(8, 4))
plt.plot(range(1, len(latencies) + 1), latencies)
plt.xlabel("Номер успешного запроса")
plt.ylabel("Latency, мс")
plt.title("Задержка чтения карточки видео")
plt.tight_layout()
plt.savefig("charts/latency.png", dpi=160)
plt.close()

plt.figure(figsize=(8, 4))
plt.hist(latencies, bins=15)
plt.xlabel("Latency, мс")
plt.ylabel("Количество запросов")
plt.title("Распределение задержек")
plt.tight_layout()
plt.savefig("charts/histogram.png", dpi=160)
plt.close()

plt.figure(figsize=(6, 4))
plt.bar(["Успех", "Ошибка"], [total - errors, errors])
plt.ylabel("Количество запросов")
plt.title("Успешные и ошибочные запросы")
plt.tight_layout()
plt.savefig("charts/results.png", dpi=160)
plt.close()
print("Графики сохранены в каталоге charts/")
