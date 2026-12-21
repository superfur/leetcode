---
description: 本地烟雾测试（只确认代码能跑，不代表通过）
argument-hint: <题号|中文名|slug> [--python --typescript --go --rust --java]
---

```bash
python scripts/sync_and_test.py test $ARGUMENTS
```

不写语言就测该题已有代码的全部语言。Python 直接运行文件，TypeScript 跑 `tests/typescript/` 下对应的 jest 用例（有才跑），Bash 把示例写成 file.txt/words.txt 后运行并打印输出，Pandas 用示例数据建 DataFrame 调用解法并打印结果（需已安装 pandas），Go/Rust/Java/MySQL 没有本地运行器会被跳过。汇报结果时提醒：正确性要用 `/lc:remote-test` 验证。
