---
description: 查看 LeetCode 登录状态、解题统计，可附带最近提交记录
argument-hint: [-s [N]]
---

```bash
python scripts/sync_and_test.py status $ARGUMENTS
```

`-s [N]` 同时列出最近 N 条提交记录（默认 20）；用户问"提交记录/提交历史"时带上它。如实汇报；未登录则提示运行 `/lc:login`。
