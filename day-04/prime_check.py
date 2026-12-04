"""Day 4: prime check.

判断一个整数是否为素数（prime number）。
"""

import math


def is_prime(n: int) -> bool:
    """Return True if n is a prime number, else False."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    limit = math.isqrt(n)
    for divisor in range(3, limit + 1, 2):
        if n % divisor == 0:
            return False
    return True


def primes_up_to(limit: int) -> list[int]:
    """Return all prime numbers up to and including limit."""
    return [n for n in range(2, limit + 1) if is_prime(n)]


def main() -> None:
    for number in [0, 1, 2, 3, 4, 17, 25, 97, 100]:
        print(f"{number}: {is_prime(number)}")
    print("primes up to 30:", primes_up_to(30))


if __name__ == "__main__":
    main()


# Self-tests
assert is_prime(0) is False
assert is_prime(1) is False
assert is_prime(2) is True
assert is_prime(3) is True
assert is_prime(4) is False
assert is_prime(17) is True
assert is_prime(25) is False
assert is_prime(97) is True
assert is_prime(100) is False
assert primes_up_to(10) == [2, 3, 5, 7]
assert primes_up_to(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
print("All self-tests passed.")
