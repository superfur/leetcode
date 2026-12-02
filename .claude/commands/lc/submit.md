---
description: 提交代码到 LeetCode（计入提交记录，不可撤销）
argument-hint: <题号|中文名|slug> [--python --typescript --go --rust --java]
---

⚠️ 会记入用户的 LeetCode 提交历史。题目不明确时先跟用户确认。

```bash
python scripts/sync_and_test.py submit $ARGUMENTS
```

不写语言就提交该题已有代码的全部语言。脚本会先列出要提交的内容并等待输入 `y` 确认；除非用户明确要求跳过确认，否则不要加 `--yes`。

如实汇报每种语言的判题结果（用时、内存）。有语言失败时讲清原因，不要自动重复提交——问用户是先修代码用 `/lc:remote-test` 验证，还是直接重试。
