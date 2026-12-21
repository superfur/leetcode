---
description: 端到端完成一道 LeetCode 题目：读题 → 生成模板 → 实现 → 本地/远程测试
argument-hint: <题号|中文名|slug> [语言...，默认全部 5 种]
---

按 `leetcode` skill 的标准流程完成这道题：

$ARGUMENTS

第一个词是题目查询，之后的词是目标语言（python/typescript/go/rust/java/bash/mysql/pandas）；没写语言就做全部 5 种（Shell 题只做 bash，数据库题做 mysql + pandas）。不要自动 submit，除非这次请求里明确写了"提交"/"submit"。
