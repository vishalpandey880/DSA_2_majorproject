# Case Study No. 7: Detecting a Loop in Sensor Logs

**Topic:** Linked Lists & Cycle Detection  
**Submitted By:** Vishal Pandey  
**Roll Number:** `150096725178`

---

## Problem Statement

A sensor telemetry pipeline stores sequential readings as a singly linked list (`LogNode`). Due to a pointer-linking bug, the tail node's `next` pointer may accidentally loop back to an earlier node, causing infinite processing or duplicate alerts.

This repository investigates, implements, validates, and benchmarks two cycle-detection algorithms:
1. **Visited-Address Set** — $O(n)$ time, $O(n)$ auxiliary space
2. **Floyd's Slow/Fast Pointer (Tortoise & Hare)** — $O(n)$ time, $O(1)$ auxiliary space

---

## Key Results at a Glance

| Metric | Visited-Address Set | Floyd's Slow/Fast Pointer |
| :--- | :--- | :--- |
| **Time Complexity** | $O(n)$ | $O(n)$ |
| **Auxiliary Space** | $O(n)$ | $O(1)$ |
| **Runtime ($n = 50{,}000$, Acyclic)** | `2.7360 ms` | **`0.4768 ms`** (**5.74× faster**) |
| **Peak Aux Memory ($n = 50{,}000$)** | `3,610.80 KB` | **`0.06 KB`** (**99.998% less**) |
| **Validation Suite** | `14 / 14 PASS` | `14 / 14 PASS` |

---

## Validation & Terminal Screenshots

### 1. Automated Test Suite (14/14 PASS)
![Terminal Test Cases](deliverables/screenshots/terminal_test_cases.png)

### 2. Benchmark Execution ($n = 100$ to $50{,}000$)
![Terminal Benchmark](deliverables/screenshots/terminal_benchmark.png)

---

## Analytical Charts

| Runtime Scalability | Peak Auxiliary Memory |
| :---: | :---: |
| ![Runtime Comparison](deliverables/charts/chart1_runtime_comparison.png) | ![Memory Comparison](deliverables/charts/chart2_memory_comparison.png) |

<p align="center">
  <img src="deliverables/charts/chart3_cycle_position_impact.png" alt="Cycle Position Impact" width="75%" />
</p>

---

## Quick Start

### Python
```bash
# Run 14-case validation suite
python3 src/test_cases.py

# Run benchmarks and regenerate CSV + charts
python3 src/benchmark.py
```

### C++ (C++17)
```bash
g++ -std=c++17 src/sensor_log_cycle.cpp -o sensor_cycle && ./sensor_cycle
```

---

## Repository Structure

```text
.
├── README.md
├── .gitignore
├── instructions.png
├── src/
│   ├── sensor_log_cycle.py        # Simple Python implementation (Visited Set & Floyd)
│   ├── sensor_log_cycle.cpp       # Simple C++17 implementation + 13 tests in main()
│   ├── test_cases.py              # 14-case Python validation suite
│   └── benchmark.py               # Runtime & memory benchmark + Matplotlib chart generator
└── deliverables/
    ├── Case_Study_7_Complete_Report_Vishal_Pandey.pdf  # Combined single PDF with cover page
    ├── 01_Algorithm_Design_Document.pdf
    ├── 02_Source_Code_and_Validation.pdf
    ├── 03_Benchmark_Analysis_Package.pdf
    ├── 04_Final_Analytical_Report.pdf
    ├── 05_Presentation_4_Slides.pdf                    # 4-slide visual summary deck
    ├── benchmark_results.csv
    ├── charts/
    └── screenshots/
```

---

## Recommendation

Adopt **Floyd's Slow/Fast Pointer Algorithm** for production sensor log validation: it eliminates $O(n)$ hash-table memory growth (saving ~3.61 MB per 50,000-node scan), runs **1.91×–5.74× faster**, and handles all boundary, self-loop, and duplicate-reading cases cleanly.
