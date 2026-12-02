---
description: 用 LeetCode 判题服务器做远程测试（不计入提交记录）
argument-hint: <题号|中文名|slug> [--python --typescript --go --rust --java]
---

```bash
python scripts/sync_and_test.py remote-test $ARGUMENTS
```

不写语言就测该题已有代码的全部语言；脚本自己检查登录（未登录则提示用户运行 `/lc:login`）并在末尾打印汇总。把每种语言的结果（通过与否、报错信息、用时和内存）用中文汇报。没通过的语言：根据报错修正代码，再只对那种语言复测。
