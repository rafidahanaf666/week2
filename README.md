[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/HYC1dWeQ)

# Week 2 — Harbor Rescue Inventory

## Summary

This assignment builds a small inventory helper system for a harbor rescue team.
Each boat carries a supply list stored as a Python list, and the helper functions
let the team inspect or update those lists safely and correctly.
The work covers list indexing, slicing, linear searching, and basic Big-O reasoning.
Every function returns a clear, predictable value rather than printing output, which
makes the code easy to test and reuse.

---

## Approach

- **`mission_snapshot`**: Checks whether the list is empty first. If it is, returns
  `(None, None)`. Otherwise, uses index `0` for the first item and index `-1` for
  the last item, then returns them as a tuple.

- **`cargo_window`**: Guards against three bad inputs right away — a non-positive
  `size`, a negative `start`, and a `start` that is already past the end of the list.
  If all guards pass, Python's slice `items[start : start + size]` handles the rest,
  including the case where the slice extends beyond the list's end.

- **`first_supply_index`**: Loops through the list with `enumerate` so each item and
  its position are available together. Returns the index the moment a match is found.
  If the loop finishes without a match, returns `-1`. Does not use `list.index()`.

- **`supply_report`**: One pass through the list counts every occurrence of `target`
  and records the index of the first match. Returns `(count, first_index)`, or
  `(0, -1)` when the target was never seen.

- **`priority_load`** *(stretch)*: Builds and returns a brand-new list using
  `[urgent_item] + items`. Because list concatenation creates a fresh object, the
  original list is never modified.

---

## Complexity reasoning

| Function | Time complexity | Why |
|---|---|---|
| `mission_snapshot` | O(1) | Only reads two fixed positions; no loop needed. |
| `cargo_window` | O(k) | Python copies exactly *k* elements into the new slice, where *k* ≤ `size`. The guard checks are O(1). |
| `first_supply_index` | O(n) | In the worst case (target missing or at the end), every element is visited once. |
| `supply_report` | O(n) | Always scans the whole list exactly once to count all occurrences. |
| `priority_load` *(stretch)* | O(n) | Creating `[urgent_item] + items` copies all *n* existing elements into the new list. Reading a single item by index is O(1), so prepending is more expensive: the whole list must shift to make room at position 0 when done in-place, or be fully copied when concatenating. |

---

## Edge-case checklist

- [x] empty list
- [x] one-item list
- [x] target missing
- [x] repeated values
- [x] slice goes past end
- [x] size is zero
- [x] size is negative
- [x] original list unchanged in `priority_load`

---

## Assistance / Sources

- **Claude (Anthropic AI — claude.ai)**
  - Generated the initial implementations of all five functions, the full test suite,
    and this README based on the assignment specification.
  - Reviewed edge-case coverage and Big-O explanations.
