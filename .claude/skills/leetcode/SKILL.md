---
name: leetcode
description: 在本仓库中端到端完成一道 LeetCode 题目——定位题目、生成多语言模板、实现代码、本地/远程测试，以及在用户明确要求时提交到 LeetCode。当用户说"帮我做/刷/写一下 LeetCode 第 N 题"、"实现 XX 题的 Go/Python 解法"、"测试这道题"、"提交这道题"等时触发。
---

# LeetCode 刷题工作流

仓库结构：

- `problems/<4 位题号>-<中文名>/`：`README.md`（题目描述）+ `test_cases.json`（示例输入）
- `solutions/<语言>/<4 位题号>.<ext>`：解法，语言为 python/typescript/go/rust/java，例如 `solutions/go/0150.go`；只开放 Bash 的 Shell 题（如 192-195）用 `solutions/bash/<4 位题号>.sh`，数据库题（如 175-185、196）用 `solutions/mysql/<4 位题号>.sql` + `solutions/pandas/<4 位题号>.py`
- `tests/typescript/<4 位题号>-<slug>.test.ts`：部分题目的 jest 用例
- `scripts/new_solution.py`：生成模板；`scripts/sync_and_test.py`：`login` / `status` / `test` / `remote-test` / `submit`

两个脚本的 `<query>` 都接受题号 / 中文名 / slug。**语言参数（`--python --go` 等，可叠加）不写就是全部语言**：`new_solution.py` 生成全部 5 种，其余子命令处理该题已有代码文件的全部语言。对应斜杠命令：`/lc:solve` `/lc:new` `/lc:test` `/lc:remote-test` `/lc:submit` `/lc:status` `/lc:login`。

## 标准步骤

1. **解析请求**：提取题目查询词和目标语言。未指定语言时做全部 5 种，不要缩小成只做 Python。例外（`new_solution.py` 会按 README「示例代码」自动识别）：Shell 题只做 bash，本地测试会把示例写成 file.txt/words.txt 后用 bash 运行；数据库题做 mysql + pandas（纯 Pandas 题只做 pandas），Pandas 解法要保持 LeetCode 给的函数签名，MySQL 没有本地运行器、只能 remote-test，Pandas 本地测试需要当前 Python 装了 pandas，否则跳过。

2. **读题**：在 `problems/` 下按 `<4 位题号>-` 前缀找到目录，完整读取 `README.md`（描述、示例、约束）。必须做，不要凭记忆猜题目要求。

3. **生成模板（如缺失）**：
   ```
   python scripts/new_solution.py "<query>" [--语言...]
   ```
   已存在的文件会自动跳过。不要加 `-f`——那会覆盖已有解法，除非用户明确要求重写。

4. **实现代码**：模板里的签名只是占位，要改成 LeetCode 该题该语言的真实签名（判题按签名调用），只根据第 2 步读到的描述和约束实现。各语言的算法思路保持一致。

5. **本地烟雾测试**：
   ```
   python scripts/sync_and_test.py test "<query>" [--语言...]
   ```
   只确认 Python 能运行、TypeScript 的 jest 用例（若有）通过；Go/Rust/Java 会被跳过。不能当作正确性证明。

6. **远程判题（不计入提交记录）**：
   ```
   python scripts/sync_and_test.py remote-test "<query>" [--语言...]
   ```
   这是判断正确性的依据；未登录时脚本会提示，让用户先跑 `/lc:login`。某种语言失败就按报错修改那种语言的代码，只对它复测，直到通过或尝试合理次数后向用户反馈卡点。各语言互不阻塞。

7. **提交**：**只有用户明确要求"提交"/"submit"时**才执行（记入提交历史，不可撤销）：
   ```
   python scripts/sync_and_test.py submit "<query>" [--语言...] [--yes]
   ```
   提交前如果题目不明确，先跟用户确认。脚本自带交互确认，除非用户要求跳过否则不要加 `--yes`。

8. 完成后用简短中文总结：哪道题、哪些语言、remote-test/submit 的结果（用时、内存）。
