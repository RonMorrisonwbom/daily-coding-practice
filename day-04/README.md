# Day 4: Prime Check

判断一个整数是否为素数，并列出指定范围内的全部素数。

## 做法

- 小于 2 的数不是素数；2 是唯一的偶素数；
- 其余偶数直接排除；
- 对奇数，只需试除到 `sqrt(n)` 的奇数因子（用 `math.isqrt`），有一个能整除即为合数。

## 运行方法

```bash
python3 day-04/prime_check.py
```

脚本会打印几个数的判断结果和 30 以内的素数，并在末尾运行少量 `assert` 自测，全部通过会输出 `All self-tests passed.`。
