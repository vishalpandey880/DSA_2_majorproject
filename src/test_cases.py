"""
Validation Test Suite (14 Test Cases) for Case Study No. 7
Tests both Visited-Address Set and Floyd's Slow/Fast Pointer approaches.
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from sensor_log_cycle import (
    build_sensor_log_chain,
    detect_cycle_visited_set,
    detect_cycle_floyd,
)


def run_all_tests():
    test_cases = [
        ("TC01: Empty list (None)", [], None, False, None, -1),
        ("TC02: Single node, no cycle", [101], None, False, None, -1),
        ("TC03: Single node self-loop", [101], 0, True, 101, 0),
        ("TC04: Two nodes, no cycle", [101, 102], None, False, None, -1),
        ("TC05: Two nodes, cycle at head", [101, 102], 0, True, 101, 0),
        ("TC06: Two nodes, tail self-loop", [101, 102], 1, True, 102, 1),
        ("TC07: 5-node acyclic list", [10, 20, 30, 40, 50], None, False, None, -1),
        ("TC08: Cycle at head (5 nodes)", [10, 20, 30, 40, 50], 0, True, 10, 0),
        ("TC09: Cycle in middle (6 nodes)", [1, 2, 3, 4, 5, 6], 2, True, 3, 2),
        ("TC10: Cycle near tail (8 nodes)", [1, 2, 3, 4, 5, 6, 7, 8], 6, True, 7, 6),
        ("TC11: Tail self-loop (5 nodes)", [1, 2, 3, 4, 5], 4, True, 5, 4),
        ("TC12: Duplicate IDs, no cycle", [5, 5, 5, 5], None, False, None, -1),
    ]

    passed = 0
    total = len(test_cases) + 2  # +2 error-handling boundary tests

    header = f"{'Test Case':<33} | {'Expected':<16} | {'Visited Set':<16} | {'Floyd':<16} | {'Status'}"
    print("=" * len(header))
    print("CASE STUDY NO. 7 — CYCLE DETECTION VALIDATION SUITE")
    print("=" * len(header))
    print(header)
    print("-" * len(header))

    for name, ids, cycle_idx, exp_cycle, exp_id, exp_idx in test_cases:
        head = build_sensor_log_chain(ids, cycle_idx)

        v_cycle, v_node, v_idx = detect_cycle_visited_set(head)
        f_cycle, f_node, f_idx = detect_cycle_floyd(head)

        v_id = v_node.log_id if v_node else None
        f_id = f_node.log_id if f_node else None

        exp_str = f"({exp_cycle}, idx={exp_idx})"
        v_str = f"({v_cycle}, idx={v_idx})"
        f_str = f"({f_cycle}, idx={f_idx})"

        ok = (
            (v_cycle, v_id, v_idx) == (exp_cycle, exp_id, exp_idx)
            and (f_cycle, f_id, f_idx) == (exp_cycle, exp_id, exp_idx)
        )
        status = "PASS" if ok else "FAIL"
        if ok:
            passed += 1

        print(f"{name:<33} | {exp_str:<16} | {v_str:<16} | {f_str:<16} | {status}")

    # TC13: Invalid head type
    tc13_ok = False
    try:
        detect_cycle_floyd("not_a_node")
    except TypeError:
        try:
            detect_cycle_visited_set(12345)
        except TypeError:
            tc13_ok = True
    if tc13_ok:
        passed += 1
    print(
        f"{'TC13: Invalid head TypeError':<33} | {'TypeError':<16} | {'TypeError':<16} | {'TypeError':<16} | {'PASS' if tc13_ok else 'FAIL'}"
    )

    # TC14: Out-of-range cycle index
    tc14_ok = False
    try:
        build_sensor_log_chain([1, 2, 3], cycle_entry_index=5)
    except ValueError:
        tc14_ok = True
    if tc14_ok:
        passed += 1
    print(
        f"{'TC14: Out-of-range index':<33} | {'ValueError':<16} | {'ValueError':<16} | {'ValueError':<16} | {'PASS' if tc14_ok else 'FAIL'}"
    )

    print("-" * len(header))
    print(f"SUMMARY: {passed}/{total} test cases PASSED.")
    print("=" * len(header))

    if passed != total:
        sys.exit(1)


if __name__ == "__main__":
    run_all_tests()
