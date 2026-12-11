# Day 11: Anagram Check

判断两个字符串是否为变位词（anagram）：忽略大小写、空格和标点，只比较字母出现的次数。

## 做法

- `is_anagram(a, b)` 先把两个字符串转小写、只保留字母，用 `collections.Counter` 计数，计数相同就是变位词；
- `group_anagrams(words)` 按字母计数分组，把互为变位词的单词分到同一组，保持输入顺序；
- 空字符串与空字符串互为变位词。

## 运行方法

```bash
python3 day-11/anagram_check.py
```

脚本会打印几组变位词判断和一组分组结果，并在末尾运行少量 `assert` 自测，全部通过会输出 `All self-tests passed.`。
