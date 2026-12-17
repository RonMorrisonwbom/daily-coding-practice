# Day 17: reverse linked list

Reverse a singly linked list in place.

## Approach

Walk the list once keeping three pointers: `prev`, `current`, and the
saved `next`. Point each node's `next` back at `prev`, then advance.
This is O(n) time and O(1) extra space, and the old tail becomes the
new head.

## Run

```bash
python3 day-17/reverse_linked_list.py
```
