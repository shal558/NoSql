#!/usr/bin/env python3
"""
benchmark.py — closed-loop benchmark для Lab 12
Вариант 01: фильтр {departmentId: 10, semester: 5}
Warm-up, 3 повтора, уровни 1 / 4 / 8 клиентов.
Результаты пишутся в results/results.csv
"""

from concurrent.futures import ThreadPoolExecutor
from time import perf_counter
import statistics
import math
import csv
import os
from datetime import datetime
from pymongo import MongoClient

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
DB_NAME = os.getenv("DB_NAME", "nosql_lab12")
COLL_NAME = os.getenv("COLLECTION", "courses")

QUERY = {"departmentId": 10, "semester": 5}
WARMUP = 40
N_QUERIES = 400
WORKERS_LIST = [1, 4, 8]
REPEATS = 3

client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=3000)
coll = client[DB_NAME][COLL_NAME]


def one():
    start = perf_counter()
    try:
        list(coll.find(QUERY).limit(100))
        return ((perf_counter() - start) * 1000, True)
    except Exception:
        return ((perf_counter() - start) * 1000, False)


def percentile(v, p):
    v = sorted(v)
    if not v:
        return float("nan")
    idx = (len(v) - 1) * p / 100
    lo, hi = math.floor(idx), math.ceil(idx)
    if lo == hi:
        return v[lo]
    return v[lo] + (v[hi] - v[lo]) * (idx - lo)


def run(workers=4, n=N_QUERIES):
    # Warm-up отдельно (не входит в измерения)
    for _ in range(WARMUP):
        one()

    t0 = perf_counter()
    with ThreadPoolExecutor(max_workers=workers) as pool:
        results = list(pool.map(lambda _: one(), range(n)))
    seconds = perf_counter() - t0

    lat = [ms for ms, ok in results if ok]
    success = len(lat)
    errors = n - success

    return {
        "workers": workers,
        "success": success,
        "errors": errors,
        "rps": round(success / seconds, 2) if seconds > 0 else 0,
        "p50": round(percentile(lat, 50), 3),
        "p95": round(percentile(lat, 95), 3),
        "p99": round(percentile(lat, 99), 3),
        "duration_s": round(seconds, 3),
    }


def create_index():
    coll.create_index([("departmentId", 1), ("semester", 1)], name="dept_sem_idx")
    print("Индекс {departmentId: 1, semester: 1} создан.")


def drop_custom_indexes():
    for idx in coll.list_indexes():
        name = idx.get("name")
        if name and name != "_id_":
            coll.drop_index(name)
    print("Составные индексы удалены (baseline).")


def run_suite(mode_name: str, writer):
    print(f"\n=== Режим: {mode_name} ===")
    for workers in WORKERS_LIST:
        for repeat in range(1, REPEATS + 1):
            res = run(workers)
            row = {
                "timestamp": datetime.utcnow().isoformat(),
                "mode": mode_name,
                "workers": workers,
                "repeat": repeat,
                **res,
            }
            writer.writerow(row)
            print(f"  workers={workers} repeat={repeat} → {res}")


def main():
    os.makedirs("results", exist_ok=True)
    out_path = "results/results.csv"

    fieldnames = [
        "timestamp", "mode", "workers", "repeat",
        "success", "errors", "rps", "p50", "p95", "p99", "duration_s"
    ]

    with open(out_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()

        # 1. Baseline (без индекса)
        drop_custom_indexes()
        run_suite("no_index", writer)

        # 2. С индексом
        create_index()
        run_suite("with_index", writer)

    print(f"\nРезультаты сохранены: {out_path}")


if __name__ == "__main__":
    main()
