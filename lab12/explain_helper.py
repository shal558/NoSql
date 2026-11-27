#!/usr/bin/env python3
"""
explain_helper.py — фиксация explain("executionStats") до и после индекса
"""

from pymongo import MongoClient
import json
import os

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=3000)
coll = client.nosql_lab12.courses

QUERY = {"departmentId": 10, "semester": 5}


def get_stats(label: str):
    exp = coll.find(QUERY).limit(100).explain("executionStats")
    stats = exp.get("executionStats", {})
    plan = exp.get("queryPlanner", {}).get("winningPlan", {})

    summary = {
        "label": label,
        "winningPlan_stage": plan.get("stage"),
        "inputStage": plan.get("inputStage", {}).get("stage") if plan.get("inputStage") else None,
        "totalDocsExamined": stats.get("totalDocsExamined"),
        "totalKeysExamined": stats.get("totalKeysExamined"),
        "nReturned": stats.get("nReturned"),
        "executionTimeMillis": stats.get("executionTimeMillis"),
        "executionTimeMillisEstimate": stats.get("executionTimeMillisEstimate"),
    }
    return summary, exp


def main():
    os.makedirs("json", exist_ok=True)

    # Baseline
    for idx in coll.list_indexes():
        name = idx.get("name")
        if name and name != "_id_":
            coll.drop_index(name)

    base_sum, base_full = get_stats("no_index")
    print("Baseline:", base_sum)

    # Index
    coll.create_index([("departmentId", 1), ("semester", 1)], name="dept_sem_idx")
    idx_sum, idx_full = get_stats("with_index")
    print("With index:", idx_sum)

    with open("json/explain_summary.json", "w", encoding="utf-8") as f:
        json.dump([base_sum, idx_sum], f, indent=2, ensure_ascii=False)

    with open("json/explain_full_no_index.json", "w", encoding="utf-8") as f:
        json.dump(base_full, f, indent=2, default=str)

    with open("json/explain_full_with_index.json", "w", encoding="utf-8") as f:
        json.dump(idx_full, f, indent=2, default=str)

    print("Explain сохранён в json/")


if __name__ == "__main__":
    main()
