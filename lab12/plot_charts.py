#!/usr/bin/env python3
"""
plot_charts.py — построение графиков P95 и throughput
"""

import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("charts", exist_ok=True)

df = pd.read_csv("results/results.csv")

# Медианы по повторам
med = df.groupby(["mode", "workers"]).agg({
    "rps": "median",
    "p95": "median",
    "p50": "median",
    "p99": "median"
}).reset_index()

# --- График 1: P95 ---
fig, ax = plt.subplots(figsize=(8, 5))
for mode, label, style in [
    ("no_index", "Без индекса", "o-"),
    ("with_index", "С индексом", "s--")
]:
    sub = med[med["mode"] == mode]
    ax.plot(sub["workers"], sub["p95"], style, label=label, linewidth=2, markersize=8)

ax.set_xlabel("Число клиентов (workers)")
ax.set_ylabel("P95 latency (ms)")
ax.set_title("P95 latency: до и после составного индекса")
ax.set_xticks([1, 4, 8])
ax.legend()
ax.grid(True, alpha=0.3)
fig.tight_layout()
fig.savefig("charts/p95_latency.png", dpi=150)
print("Saved charts/p95_latency.png")

# --- График 2: Throughput ---
fig, ax = plt.subplots(figsize=(8, 5))
for mode, label, style in [
    ("no_index", "Без индекса", "o-"),
    ("with_index", "С индексом", "s--")
]:
    sub = med[med["mode"] == mode]
    ax.plot(sub["workers"], sub["rps"], style, label=label, linewidth=2, markersize=8)

ax.set_xlabel("Число клиентов (workers)")
ax.set_ylabel("Throughput (RPS)")
ax.set_title("Throughput: до и после составного индекса")
ax.set_xticks([1, 4, 8])
ax.legend()
ax.grid(True, alpha=0.3)
fig.tight_layout()
fig.savefig("charts/throughput_rps.png", dpi=150)
print("Saved charts/throughput_rps.png")

print("Графики готовы.")
