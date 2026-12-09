# Day 9: Fibonacci Sequence

生成斐波那契数列（Fibonacci sequence）：从 0、1 开始，每一项等于前两项之和。

## 做法

- `fibonacci(n)` 返回数列的前 n 项，用循环逐项累加；
- `fib(n)` 用迭代返回第 n 项（0-indexed：`fib(0) == 0`），避免递归的重复计算；
- `n <= 0` 时 `fibonacci` 返回空列表，`n` 为负数时 `fib` 抛出 `ValueError`。

## 运行方法

```bash
python3 day-09/fibonacci.py
```

脚本会打印前 10 项和几个 `fib(n)` 的值，并在末尾运行少量 `assert` 自测，全部通过会输出 `All self-tests passed.`。
