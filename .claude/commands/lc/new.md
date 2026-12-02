---
description: 生成 LeetCode 题目的解法模板文件（默认全部 5 种语言）
argument-hint: <题号|中文名|slug> [--python --typescript --go --rust --java] [-f]
---

```bash
python scripts/new_solution.py $ARGUMENTS
```

不写语言就生成全部 5 种，已存在的文件会被跳过。简要汇报生成/跳过了哪些文件。不要自行加 `-f`——它会覆盖已有解法，只有用户明确要求重写时才用。
