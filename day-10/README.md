# Day 10: Word Frequency Counter

统计一段文本里每个单词出现的次数（word frequency counter），用字典计数。

## 做法

- `word_frequency(text)` 先把文本转小写，再用正则取出单词（字母、数字和 `'`），忽略标点和大小写差异，然后用字典逐词计数；
- `most_common(text, n)` 按出现次数从高到低排序，次数相同时按字母顺序排，返回前 n 个；
- 空文本返回空字典。

## 运行方法

```bash
python3 day-10/word_frequency.py
```

脚本会打印示例文本的词频和最常见的两个词，并在末尾运行少量 `assert` 自测，全部通过会输出 `All self-tests passed.`。
