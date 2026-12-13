/*
 * Case Study No. 7: Detecting a Loop in Sensor Logs
 * Topic: Linked Lists & Cycle Detection (Simple C++ Version)
 *
 * Implements both approaches:
 *   1. Visited-Address Set  -> O(n) time, O(n) space
 *   2. Floyd's Slow/Fast    -> O(n) time, O(1) space
 *
 * Compile & Run:
 *   g++ -std=c++17 src/sensor_log_cycle.cpp -o sensor_cycle && ./sensor_cycle
 */

#include <iostream>
#include <stdexcept>
#include <string>
#include <unordered_set>
#include <vector>

using namespace std;

// Represents a single sensor log entry in a singly linked list
struct LogNode {
    int log_id;
    double reading;
    LogNode* next;

    LogNode(int id, double val = 0.0) {
        log_id = id;
        reading = val;
        next = nullptr;
    }
};

// Holds the result of cycle detection
struct CycleResult {
    bool has_cycle;
    LogNode* entry_node;
    int entry_index;
};

// Build a linked list from log_ids.
// Set cycle_entry_index = -1 for no cycle, or 0..(n-1) to loop tail -> that index.
LogNode* build_sensor_log_chain(const vector<int>& log_ids, int cycle_entry_index = -1) {
    if (log_ids.empty()) {
        if (cycle_entry_index != -1) {
            throw invalid_argument("Cannot create a cycle in an empty list.");
        }
        return nullptr;
    }

    if (cycle_entry_index != -1 &&
        (cycle_entry_index < 0 || cycle_entry_index >= static_cast<int>(log_ids.size()))) {
        throw invalid_argument("cycle_entry_index is out of range.");
    }

    vector<LogNode*> nodes;
    for (size_t i = 0; i < log_ids.size(); i++) {
        nodes.push_back(new LogNode(log_ids[i], 20.0 + i * 0.5));
    }

    for (size_t i = 0; i + 1 < nodes.size(); i++) {
        nodes[i]->next = nodes[i + 1];
    }

    if (cycle_entry_index != -1) {
        nodes.back()->next = nodes[cycle_entry_index];
    }

    return nodes[0];
}

// Safely free all nodes even if the list contains a cycle
void free_sensor_log_chain(LogNode* head) {
    unordered_set<LogNode*> seen;
    LogNode* curr = head;
    while (curr != nullptr && seen.find(curr) == seen.end()) {
        seen.insert(curr);
        LogNode* next_node = curr->next;
        delete curr;
        curr = next_node;
    }
}

// ---------------------------------------------------------
// Approach 1: Visited-Address Set  [O(n) time, O(n) space]
// ---------------------------------------------------------
CycleResult detect_cycle_visited_set(LogNode* head) {
    unordered_set<LogNode*> visited;
    LogNode* curr = head;

    while (curr != nullptr) {
        // If we already saw this node's memory address, it is the cycle entry
        if (visited.find(curr) != visited.end()) {
            int entry_index = 0;
            LogNode* probe = head;
            while (probe != curr) {
                probe = probe->next;
                entry_index++;
            }
            return {true, curr, entry_index};
        }

        visited.insert(curr);
        curr = curr->next;
    }

    return {false, nullptr, -1};
}

// ---------------------------------------------------------
// Approach 2: Floyd's Slow/Fast Pointer [O(n) time, O(1) space]
// ---------------------------------------------------------
CycleResult detect_cycle_floyd(LogNode* head) {
    LogNode* slow = head;
    LogNode* fast = head;
    bool met = false;

    // Phase 1: Move slow by 1 step and fast by 2 steps
    while (fast != nullptr && fast->next != nullptr) {
        slow = slow->next;
        fast = fast->next->next;
        if (slow == fast) {
            met = true;
            break;
        }
    }

    if (!met) {
        return {false, nullptr, -1};
    }

    // Phase 2: Reset slow to head; move both by 1 step to find entry
    slow = head;
    int entry_index = 0;
    while (slow != fast) {
        slow = slow->next;
        fast = fast->next;
        entry_index++;
    }

    return {true, slow, entry_index};
}

// Helper to run and check one test case
bool run_test(const string& name, const vector<int>& ids, int cycle_idx,
              bool exp_cycle, int exp_id, int exp_idx) {
    LogNode* head = build_sensor_log_chain(ids, cycle_idx);

    CycleResult v = detect_cycle_visited_set(head);
    CycleResult f = detect_cycle_floyd(head);

    int v_id = (v.entry_node != nullptr) ? v.entry_node->log_id : -1;
    int f_id = (f.entry_node != nullptr) ? f.entry_node->log_id : -1;

    bool ok = (v.has_cycle == exp_cycle && v_id == exp_id && v.entry_index == exp_idx) &&
              (f.has_cycle == exp_cycle && f_id == exp_id && f.entry_index == exp_idx);

    cout << name << " -> " << (ok ? "PASS" : "FAIL")
         << " (cycle=" << (f.has_cycle ? "true" : "false")
         << ", entry_idx=" << f.entry_index << ")\n";

    free_sensor_log_chain(head);
    return ok;
}

int main() {
    int passed = 0;
    int total = 13;

    cout << "====================================================\n";
    cout << "CASE STUDY NO. 7 — C++ CYCLE DETECTION TEST SUITE\n";
    cout << "====================================================\n";

    if (run_test("TC01: Empty list (nullptr)", {}, -1, false, -1, -1)) passed++;
    if (run_test("TC02: Single node, no cycle", {101}, -1, false, -1, -1)) passed++;
    if (run_test("TC03: Single node self-loop", {101}, 0, true, 101, 0)) passed++;
    if (run_test("TC04: Two nodes, no cycle", {101, 102}, -1, false, -1, -1)) passed++;
    if (run_test("TC05: Two nodes, cycle at head", {101, 102}, 0, true, 101, 0)) passed++;
    if (run_test("TC06: Two nodes, tail self-loop", {101, 102}, 1, true, 102, 1)) passed++;
    if (run_test("TC07: 5-node acyclic list", {10, 20, 30, 40, 50}, -1, false, -1, -1)) passed++;
    if (run_test("TC08: Cycle at head (5 nodes)", {10, 20, 30, 40, 50}, 0, true, 10, 0)) passed++;
    if (run_test("TC09: Cycle in middle (6 nodes)", {1, 2, 3, 4, 5, 6}, 2, true, 3, 2)) passed++;
    if (run_test("TC10: Cycle near tail (8 nodes)", {1, 2, 3, 4, 5, 6, 7, 8}, 6, true, 7, 6)) passed++;
    if (run_test("TC11: Tail self-loop (5 nodes)", {1, 2, 3, 4, 5}, 4, true, 5, 4)) passed++;
    if (run_test("TC12: Duplicate IDs, no cycle", {5, 5, 5, 5}, -1, false, -1, -1)) passed++;

    // TC13: Invalid cycle index exception
    bool tc13_ok = false;
    try {
        build_sensor_log_chain({1, 2, 3}, 5);
    } catch (const invalid_argument&) {
        tc13_ok = true;
    }
    cout << "TC13: Out-of-range cycle index -> " << (tc13_ok ? "PASS" : "FAIL") << "\n";
    if (tc13_ok) passed++;

    cout << "----------------------------------------------------\n";
    cout << "SUMMARY: " << passed << "/" << total << " test cases PASSED.\n";
    cout << "====================================================\n";

    return (passed == total) ? 0 : 1;
}
