"""Day 17: reverse a singly linked list (iterative, in place)."""


class Node:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


def build(values):
    head = None
    for value in reversed(values):
        head = Node(value, head)
    return head


def to_list(head):
    values = []
    while head is not None:
        values.append(head.value)
        head = head.next
    return values


def reverse(head):
    """Reverse the list by rewiring next pointers; O(n) time, O(1) space."""
    prev = None
    current = head
    while current is not None:
        nxt = current.next
        current.next = prev
        prev = current
        current = nxt
    return prev


if __name__ == "__main__":
    assert to_list(reverse(build([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
    assert to_list(reverse(build([1]))) == [1]
    assert to_list(reverse(build([]))) == []
    assert to_list(reverse(build([1, 2]))) == [2, 1]
    print(to_list(reverse(build([1, 2, 3, 4, 5]))))
    print("All self-tests passed.")
