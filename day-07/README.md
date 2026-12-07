# Day 7: Quick Sort

用快速排序对一列整数排序，返回排好序的新列表。

## 做法

- 选中间元素做基准 `pivot`；
- 把小于基准的放左边，等于基准的放中间，大于基准的放右边；
- 对左右两边递归排序，再拼起来。

## 运行方法

```bash
python3 day-07/quick_sort.py
```

脚本会打印几个示例的排序结果，并在末尾运行少量 `assert` 自测，全部通过会输出 `All self-tests passed.`。
