"""
Benchmark & Analytical Chart Generator for Case Study No. 7
Measures wall-clock runtime (ms) and peak auxiliary memory (KB) across
input sizes and cycle positions for Visited-Address Set vs Floyd's Algorithm.
"""

import csv
import os
import sys
import time
import tracemalloc

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from sensor_log_cycle import (
    build_sensor_log_chain,
    detect_cycle_visited_set,
    detect_cycle_floyd,
)

# Use a writable Matplotlib config directory to avoid permission warnings
os.environ.setdefault("MPLCONFIGDIR", "/tmp/mpl_config")
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


SIZES = [100, 500, 1000, 5000, 10000, 25000, 50000]
REPEATS = 5


def measure_runtime_ms(func, head, repeats=REPEATS):
    """Measure average runtime in milliseconds using perf_counter."""
    func(head)  # warmup
    start = time.perf_counter()
    for _ in range(repeats):
        func(head)
    elapsed = (time.perf_counter() - start) / repeats
    return elapsed * 1000.0


def measure_peak_memory_kb(func, head):
    """Measure peak auxiliary memory in KB using tracemalloc."""
    tracemalloc.start()
    func(head)
    _, peak_bytes = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return peak_bytes / 1024.0


def run_benchmarks():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    deliv_dir = os.path.join(base_dir, "deliverables")
    charts_dir = os.path.join(deliv_dir, "charts")
    os.makedirs(charts_dir, exist_ok=True)

    rows = []

    print("=" * 96)
    print("CASE STUDY NO. 7 — BENCHMARK RESULTS (Runtime in ms, Peak Auxiliary Memory in KB)")
    print("=" * 96)
    header = (
        f"{'n':>7} | {'Pattern':<11} | "
        f"{'Visited (ms)':>12} | {'Floyd (ms)':>10} | "
        f"{'Visited (KB)':>12} | {'Floyd (KB)':>10}"
    )
    print(header)
    print("-" * 96)

    for n in SIZES:
        patterns = [
            ("acyclic", None),
            ("cycle_head", 0),
            ("cycle_mid", n // 2),
            ("cycle_tail", max(0, n - 5)),
        ]
        ids = list(range(1, n + 1))

        for pattern_name, entry_idx in patterns:
            head = build_sensor_log_chain(ids, entry_idx)

            v_ms = measure_runtime_ms(detect_cycle_visited_set, head)
            f_ms = measure_runtime_ms(detect_cycle_floyd, head)

            v_kb = measure_peak_memory_kb(detect_cycle_visited_set, head)
            f_kb = measure_peak_memory_kb(detect_cycle_floyd, head)

            rows.append(
                {
                    "n": n,
                    "pattern": pattern_name,
                    "visited_ms": round(v_ms, 4),
                    "floyd_ms": round(f_ms, 4),
                    "visited_kb": round(v_kb, 2),
                    "floyd_kb": round(f_kb, 2),
                }
            )

            if pattern_name in ("acyclic", "cycle_mid") or n == 25000:
                print(
                    f"{n:>7} | {pattern_name:<11} | "
                    f"{v_ms:>12.4f} | {f_ms:>10.4f} | "
                    f"{v_kb:>12.2f} | {f_kb:>10.2f}"
                )

    print("-" * 96)

    csv_path = os.path.join(deliv_dir, "benchmark_results.csv")
    with open(csv_path, "w", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["n", "pattern", "visited_ms", "floyd_ms", "visited_kb", "floyd_kb"],
        )
        writer.writeheader()
        writer.writerows(rows)

    print(f"Saved CSV: {csv_path}")
    generate_charts(rows, charts_dir)
    print(f"Saved charts in: {charts_dir}")
    print("=" * 96)


def generate_charts(rows, charts_dir):
    plt.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": ["Helvetica Neue", "Arial", "DejaVu Sans"],
            "axes.edgecolor": "#CBD5E1",
            "axes.linewidth": 1.0,
        }
    )

    COLOR_VISITED = "#2563EB"  # Royal Blue
    COLOR_FLOYD = "#059669"    # Emerald Green
    COLOR_ACCENT = "#F59E0B"   # Amber

    acyclic = [r for r in rows if r["pattern"] == "acyclic"]
    n_vals = [r["n"] for r in acyclic]

    # ---------------------------------------------------------
    # Chart 1: Runtime Comparison (Acyclic & Cycle Middle)
    # ---------------------------------------------------------
    fig, ax = plt.subplots(figsize=(8.2, 4.8), dpi=300)
    ax.plot(
        n_vals,
        [r["visited_ms"] for r in acyclic],
        marker="o",
        linewidth=2.4,
        color=COLOR_VISITED,
        label="Visited-Address Set (Acyclic)",
    )
    ax.plot(
        n_vals,
        [r["floyd_ms"] for r in acyclic],
        marker="s",
        linewidth=2.4,
        color=COLOR_FLOYD,
        label="Floyd's Slow/Fast Pointer (Acyclic)",
    )

    cycle_mid = [r for r in rows if r["pattern"] == "cycle_mid"]
    ax.plot(
        n_vals,
        [r["visited_ms"] for r in cycle_mid],
        marker="^",
        linestyle="--",
        linewidth=2.0,
        color="#60A5FA",
        label="Visited-Address Set (Cycle @ Mid)",
    )
    ax.plot(
        n_vals,
        [r["floyd_ms"] for r in cycle_mid],
        marker="D",
        linestyle="--",
        linewidth=2.0,
        color="#34D399",
        label="Floyd's Pointer (Cycle @ Mid)",
    )

    ax.set_title("Runtime Scalability: Visited Set vs. Floyd's Algorithm", fontsize=13, fontweight="bold", pad=12, color="#0F172A")
    ax.set_xlabel("Sensor Log Chain Size (n nodes)", fontsize=11, color="#334155")
    ax.set_ylabel("Average Execution Time (ms)", fontsize=11, color="#334155")
    ax.grid(True, linestyle=":", alpha=0.6, color="#94A3B8")
    ax.legend(frameon=True, facecolor="white", edgecolor="#E2E8F0", fontsize=9.5)
    fig.tight_layout()
    fig.savefig(os.path.join(charts_dir, "chart1_runtime_comparison.png"), dpi=300)
    plt.close(fig)

    # ---------------------------------------------------------
    # Chart 2: Peak Auxiliary Memory Comparison
    # ---------------------------------------------------------
    fig, ax = plt.subplots(figsize=(8.2, 4.8), dpi=300)
    ax.plot(
        n_vals,
        [r["visited_kb"] for r in acyclic],
        marker="o",
        linewidth=2.6,
        color="#DC2626",
        label="Visited-Address Set — O(n) Space",
    )
    ax.fill_between(
        n_vals,
        [r["visited_kb"] for r in acyclic],
        color="#FCA5A5",
        alpha=0.25,
    )
    ax.plot(
        n_vals,
        [r["floyd_kb"] for r in acyclic],
        marker="s",
        linewidth=2.6,
        color=COLOR_FLOYD,
        label="Floyd's Slow/Fast Pointer — O(1) Space",
    )

    # Annotate the n=50,000 point
    last_v = acyclic[-1]["visited_kb"]
    last_f = acyclic[-1]["floyd_kb"]
    ax.annotate(
        f"{last_v:,.0f} KB",
        xy=(n_vals[-1], last_v),
        xytext=(n_vals[-1] - 11000, last_v * 0.88),
        fontsize=9.5,
        fontweight="bold",
        color="#B91C1C",
        arrowprops=dict(arrowstyle="->", color="#B91C1C"),
    )
    ax.annotate(
        f"{last_f:.2f} KB (Constant)",
        xy=(n_vals[-1], last_f),
        xytext=(n_vals[-1] - 16000, max(last_v * 0.12, 180)),
        fontsize=9.5,
        fontweight="bold",
        color="#047857",
        arrowprops=dict(arrowstyle="->", color="#047857"),
    )

    ax.set_title("Peak Auxiliary Memory Usage: O(n) vs. O(1)", fontsize=13, fontweight="bold", pad=12, color="#0F172A")
    ax.set_xlabel("Sensor Log Chain Size (n nodes)", fontsize=11, color="#334155")
    ax.set_ylabel("Peak Auxiliary Memory (KB)", fontsize=11, color="#334155")
    ax.grid(True, linestyle=":", alpha=0.6, color="#94A3B8")
    ax.legend(frameon=True, facecolor="white", edgecolor="#E2E8F0", fontsize=10)
    fig.tight_layout()
    fig.savefig(os.path.join(charts_dir, "chart2_memory_comparison.png"), dpi=300)
    plt.close(fig)

    # ---------------------------------------------------------
    # Chart 3: Cycle Position Impact at n = 25,000
    # ---------------------------------------------------------
    n_target = 25000
    subset = [r for r in rows if r["n"] == n_target]
    order = ["acyclic", "cycle_head", "cycle_mid", "cycle_tail"]
    labels = ["No Cycle\n(Acyclic)", "Cycle at Head\n(idx = 0)", "Cycle at Mid\n(idx = n/2)", "Cycle Near Tail\n(idx = n-5)"]
    subset_map = {r["pattern"]: r for r in subset}

    v_times = [subset_map[p]["visited_ms"] for p in order]
    f_times = [subset_map[p]["floyd_ms"] for p in order]

    x = np.arange(len(labels))
    width = 0.35

    fig, ax = plt.subplots(figsize=(8.2, 4.6), dpi=300)
    bars1 = ax.bar(x - width / 2, v_times, width, label="Visited-Address Set", color=COLOR_VISITED, edgecolor="white")
    bars2 = ax.bar(x + width / 2, f_times, width, label="Floyd's Pointer", color=COLOR_FLOYD, edgecolor="white")

    for bar in bars1 + bars2:
        h = bar.get_height()
        ax.annotate(
            f"{h:.2f}",
            xy=(bar.get_x() + bar.get_width() / 2, h),
            xytext=(0, 3),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=8.5,
            color="#1E293B",
        )

    ax.set_title(f"Impact of Cycle Entry Position on Runtime (n = {n_target:,})", fontsize=13, fontweight="bold", pad=12, color="#0F172A")
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=10, color="#334155")
    ax.set_ylabel("Average Execution Time (ms)", fontsize=11, color="#334155")
    ax.grid(True, axis="y", linestyle=":", alpha=0.6, color="#94A3B8")
    ax.legend(frameon=True, facecolor="white", edgecolor="#E2E8F0", fontsize=10)
    fig.tight_layout()
    fig.savefig(os.path.join(charts_dir, "chart3_cycle_position_impact.png"), dpi=300)
    plt.close(fig)


if __name__ == "__main__":
    run_benchmarks()
