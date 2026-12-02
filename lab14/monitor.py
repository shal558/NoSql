"""
Лабораторная работа №14. Вариант 8 — Медиатека.
Сбор 120 клиентских измерений за один запуск.
Запуск: python monitor.py --run-id run1
Требуется: pip install pymongo
MONGO_URI задаётся через переменную окружения.
"""
import os
import csv
import time
import random
import argparse
from datetime import datetime, timezone
from pymongo import MongoClient

parser = argparse.ArgumentParser()
parser.add_argument("--run-id", default="run1")
args = parser.parse_args()

URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
client = MongoClient(URI, serverSelectionTimeoutMS=3000)
client.admin.command("ping")

db = client["lab14_monitoring"]
coll = db["videos"]

# Удаляются только документы, созданные этой лабораторной.
coll.delete_many({"source": "lab14_variant8"})
coll.insert_many([
    {
        "source": "lab14_variant8",
        "video_id": i,
        "title": f"Учебное видео {i}",
        "category": ["лекция", "практика", "обзор"][i % 3],
        "views": i * 7,
        "duration_min": 5 + (i % 55)
    }
    for i in range(300)
])

random.seed(14)
measurements = []
run_started = time.perf_counter()

for _ in range(120):
    video_id = random.randrange(300)
    started = time.perf_counter()
    success = 1
    try:
        coll.find_one({
            "source": "lab14_variant8",
            "video_id": video_id
        })
    except Exception as exc:
        success = 0
        print(f"Ошибка чтения video_id={video_id}: {exc}")
    latency_ms = (time.perf_counter() - started) * 1000
    measurements.append({
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "run_id": args.run_id,
        "video_id": video_id,
        "latency_ms": round(latency_ms, 3),
        "success": success
    })

run_duration_ms = (time.perf_counter() - run_started) * 1000
file_exists = os.path.exists("metrics.csv")
with open("metrics.csv", "a", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=[
        "timestamp", "run_id", "video_id", "latency_ms",
        "success", "run_duration_ms"
    ])
    if not file_exists:
        writer.writeheader()
    for row in measurements:
        row["run_duration_ms"] = round(run_duration_ms, 3)
        writer.writerow(row)

print(f"Запуск {args.run_id}: измерений={len(measurements)}, "
      f"длительность={run_duration_ms:.3f} мс")
client.close()
