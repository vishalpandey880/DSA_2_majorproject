"""
Case Study No. 7: Detecting a Loop in Sensor Logs
Topic: Linked Lists & Cycle Detection

Simple, easy-to-read implementation of:
1. Visited-Address Set approach  -> O(n) time, O(n) space
2. Floyd's Slow/Fast Pointer     -> O(n) time, O(1) space
"""


class LogNode:
    """Represents a single sensor log entry in a singly linked list."""

    def __init__(self, log_id, reading=0.0, timestamp="00:00:00"):
        self.log_id = log_id
        self.reading = reading
        self.timestamp = timestamp
        self.next = None

    def __repr__(self):
        return f"LogNode(id={self.log_id})"


def build_sensor_log_chain(log_ids, cycle_entry_index=None):
    """
    Build a linked list of LogNode objects from a list of IDs.

    Args:
        log_ids (list): Sequence of log IDs (e.g., [101, 102, 103]).
        cycle_entry_index (int | None): Index (0-based) where the tail's
            `next` pointer loops back. None creates an acyclic list.

    Returns:
        LogNode | None: Head of the constructed linked list.
    """
    if not isinstance(log_ids, (list, tuple)):
        raise TypeError("log_ids must be a list or tuple.")

    if len(log_ids) == 0:
        if cycle_entry_index is not None:
            raise ValueError("Cannot create a cycle in an empty list.")
        return None

    if cycle_entry_index is not None:
        if not isinstance(cycle_entry_index, int):
            raise TypeError("cycle_entry_index must be an integer or None.")
        if cycle_entry_index < 0 or cycle_entry_index >= len(log_ids):
            raise ValueError(
                f"cycle_entry_index ({cycle_entry_index}) out of range [0, {len(log_ids) - 1}]."
            )

    nodes = [
        LogNode(log_id=val, reading=round(20.0 + i * 0.5, 2), timestamp=f"12:00:{i:02d}")
        for i, val in enumerate(log_ids)
    ]

    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]

    if cycle_entry_index is not None:
        nodes[-1].next = nodes[cycle_entry_index]

    return nodes[0]


def _validate_head(head):
    """Ensure the head is either None or a LogNode."""
    if head is not None and not isinstance(head, LogNode):
        raise TypeError("head must be a LogNode or None.")


def detect_cycle_visited_set(head):
    """
    Approach 1: Visited-Address Set.
    Stores the memory address (id) of every visited node in a Python set.

    Time Complexity:  O(n)
    Space Complexity: O(n)

    Returns:
        tuple: (has_cycle: bool, entry_node: LogNode | None, entry_index: int)
    """
    _validate_head(head)

    visited = set()
    current = head

    while current is not None:
        node_addr = id(current)
        if node_addr in visited:
            # Find 0-based index of the entry node from head
            entry_index = 0
            probe = head
            while probe is not current:
                probe = probe.next
                entry_index += 1
            return True, current, entry_index

        visited.add(node_addr)
        current = current.next

    return False, None, -1


def detect_cycle_floyd(head):
    """
    Approach 2: Floyd's Slow/Fast Pointer (Tortoise and Hare).
    Phase 1: Move `slow` by 1 step and `fast` by 2 steps until they meet.
    Phase 2: Reset `slow` to `head` and move both by 1 step to find entry.

    Time Complexity:  O(n)
    Space Complexity: O(1)

    Returns:
        tuple: (has_cycle: bool, entry_node: LogNode | None, entry_index: int)
    """
    _validate_head(head)

    slow = head
    fast = head

    # Phase 1: Detect whether a cycle exists
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            break
    else:
        # Loop ended normally -> fast reached None -> no cycle
        return False, None, -1

    # Phase 2: Locate the cycle entry point
    slow = head
    entry_index = 0
    while slow is not fast:
        slow = slow.next
        fast = fast.next
        entry_index += 1

    return True, slow, entry_index
