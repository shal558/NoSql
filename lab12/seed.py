#!/usr/bin/env python3
"""
seed.py — подготовка синтетических данных для Lab 12
Вариант 01: Каталог курсов (departmentId + semester)
Seed зафиксирован: 42
"""

from pymongo import MongoClient
import random
import os

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
DB_NAME = os.getenv("DB_NAME", "nosql_lab12")
COLL_NAME = os.getenv("COLLECTION", "courses")

random.seed(42)

def main():
    client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=3000)
    db = client[DB_NAME]
    coll = db[COLL_NAME]

    # Только учебная коллекция!
    coll.drop()

    rows = [
        {
            "departmentId": random.randint(1, 20),
            "semester": random.randint(1, 8),
            "title": f"Course {i}",
            "credits": random.randint(2, 6),
            "teacherId": random.randint(1, 150),
        }
        for i in range(5000)
    ]

    coll.insert_many(rows)

    # Удаляем возможный индекс от предыдущих запусков (baseline)
    for idx in coll.list_indexes():
        name = idx.get("name")
        if name and name != "_id_":
            coll.drop_index(name)

    count = coll.count_documents({})
    print(f"Документов: {count}")
    print(f"Индексы: {list(coll.list_indexes())}")
    print("Seed=42, коллекция готова (без составного индекса).")

if __name__ == "__main__":
    main()
