"""Day 9: fibonacci sequence.

生成斐波那契数列（Fibonacci sequence）：从 0、1 开始，
每一项等于前两项之和。
"""



def fibonacci(n: int) -> list[int]:
    """Return the first n Fibonacci numbers, starting from 0."""
    if n <= 0:
        return []
    sequence = [0, 1]
    while len(sequence) < n:
        sequence.append(sequence[-1] + sequence[-2])
    return sequence[:n]


def fib(n: int) -> int:
    """Return the n-th Fibonacci number (0-indexed: fib(0) == 0)."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if n < 2:
        return n
    prev, current = 0, 1
    for _ in range(2, n + 1):
        prev, current = current, prev + current
    return current


def main() -> None:
    print("first 10:", fibonacci(10))
    for number in [0, 1, 2, 5, 10, 20]:
        print(f"fib({number}) = {fib(number)}")


if __name__ == "__main__":
    main()


# Self-tests
assert fibonacci(0) == []
assert fibonacci(1) == [0]
assert fibonacci(2) == [0, 1]
assert fibonacci(10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
assert fib(0) == 0
assert fib(1) == 1
assert fib(2) == 1
assert fib(10) == 55
assert fib(20) == 6765
assert all(fib(i) == fibonacci(i + 1)[-1] for i in range(15))
print("All self-tests passed.")
