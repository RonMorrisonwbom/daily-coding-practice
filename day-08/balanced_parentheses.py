"""Day 8: balanced parentheses checker.

用栈判断一个字符串里的括号是否全部正确配对：圆括号、方括号、
花括号三种括号都要成对出现、正确嵌套。其他字符忽略。
"""


def is_balanced(text: str) -> bool:
    """Return True if all brackets in text are correctly matched."""
    pairs = {")": "(", "]": "[", "}": "{"}
    stack: list[str] = []
    for char in text:
        if char in "([{":
            stack.append(char)
        elif char in pairs:
            if not stack or stack.pop() != pairs[char]:
                return False
    return not stack


def main() -> None:
    for text in ["()[]{}", "([{}])", "([)]", "(((", "a + (b * [c - {d}])"]:
        print(f"{text!r} -> {is_balanced(text)}")


if __name__ == "__main__":
    main()


# Self-tests
assert is_balanced("()[]{}") is True
assert is_balanced("([{}])") is True
assert is_balanced("a + (b * [c - {d}])") is True
assert is_balanced("") is True
assert is_balanced("([)]") is False
assert is_balanced("(((") is False
assert is_balanced("())") is False
assert is_balanced("{[}]") is False
assert is_balanced("hello") is True
print("All self-tests passed.")
