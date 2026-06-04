"""Week 2 — Harbor Rescue Inventory."""

from __future__ import annotations


def mission_snapshot(items: list[object]) -> tuple[object | None, object | None]:
    """Return the first and last items in the supply list.

    Args:
        items: A list of supply items.

    Returns:
        A tuple (first, last). Returns (None, None) if the list is empty.
    """
    if not items:
        return (None, None)
    return (items[0], items[-1])


def cargo_window(items: list[object], start: int, size: int) -> list[object]:
    """Return up to ``size`` items starting at index ``start``.

    Args:
        items: A list of supply items.
        start: The index to begin slicing from.
        size: The maximum number of items to return.

    Returns:
        A new list of up to ``size`` items. Returns [] if ``start`` is out of
        range or ``size <= 0``.
    """
    if size <= 0 or start < 0 or start >= len(items):
        return []
    return items[start : start + size]


def first_supply_index(items: list[object], target: object) -> int:
    """Return the index of the first occurrence of ``target``.

    Does not use ``items.index()``.

    Args:
        items: A list of supply items.
        target: The item to search for.

    Returns:
        The index of the first match, or -1 if not found.
    """
    for i, item in enumerate(items):
        if item == target:
            return i
    return -1


def supply_report(items: list[object], target: object) -> tuple[int, int]:
    """Return (count, first_index) for ``target`` in ``items``.

    Args:
        items: A list of supply items.
        target: The item to count and locate.

    Returns:
        A tuple (count, first_index). Returns (0, -1) if target is absent.
    """
    count = 0
    first_index = -1

    for i, item in enumerate(items):
        if item == target:
            count += 1
            if first_index == -1:
                first_index = i

    return (count, first_index)


def priority_load(items: list[object], urgent_item: object) -> list[object]:
    """Return a new list with ``urgent_item`` prepended.

    Does not mutate the original list.

    Args:
        items: The current supply list.
        urgent_item: The item to place at the front.

    Returns:
        A new list with ``urgent_item`` as the first element.
    """
    return [urgent_item] + items
