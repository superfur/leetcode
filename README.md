# LeetCode 解题仓库

这是一个包含多种编程语言解法的 LeetCode 解题仓库。目前完成了前 150 题（Python / TypeScript / Go / Java 各 150 题，Rust 141 题）。

## 项目结构

```
leetcode/
├── problems/                     # 题目描述和示例输入
│   └── <4 位题号>-<中文名>/
│       ├── README.md             # 题目描述
│       └── test_cases.json       # 示例输入
├── solutions/                    # 解法，统一命名为 <4 位题号>.<扩展名>
│   ├── python/                   # 0001.py
│   ├── typescript/               # 0001.ts
│   ├── go/                       # 0001.go
│   ├── rust/                     # 0001.rs
│   └── java/                     # 0001.java
├── tests/typescript/             # 部分题目的 jest 用例
├── scripts/
│   ├── new_solution.py           # 生成解法模板
│   ├── sync_and_test.py          # 登录 / 状态 / 本地测试 / 远程测试 / 提交
│   ├── fetch_problems.py         # 抓取题目到 problems/（一次性工具）
│   └── api.py, auth.py, config.py
└── .claude/                      # Claude Code 的 skill 和斜杠命令
```

## Claude Code 快捷命令

仓库内置了 `leetcode` skill（说"帮我做第 N 题"会自动触发端到端流程）和一组斜杠命令。
题目可以写题号 / 中文名 / slug；**语言不写就是全部语言**，要收窄就加 `--python --go` 这类 flag。

| 命令 | 作用 |
|------|------|
| `/lc:solve <题目> [语言...]` | 端到端做一道题：读题 → 生成模板 → 写代码 → 本地测试 → 远程判题 |
| `/lc:new <题目> [--语言...] [-f]` | 生成解法模板 |
| `/lc:test <题目> [--语言...]` | 本地烟雾测试 |
| `/lc:remote-test <题目> [--语言...]` | 远程判题（不计入提交记录） |
| `/lc:submit <题目> [--语言...]` | 提交到 LeetCode（计入提交记录） |
| `/lc:status [-s [N]]` | 登录状态和解题统计，`-s` 附带最近 N 条提交记录 |
| `/lc:login [--method browser\|cookie]` | 登录 LeetCode |
| `/gcp [自定义 message]` | 一键 git add + commit + push（按题号分组生成 commit message） |

定义文件在 [.claude/skills/leetcode/SKILL.md](.claude/skills/leetcode/SKILL.md) 和 [.claude/commands/](.claude/commands/)。

## 直接使用脚本

### 安装依赖

```bash
pip install -r requirements.txt          # 脚本依赖
python -m playwright install chromium    # 仅浏览器登录需要
bun install                              # jest（Node 依赖统一用 bun，不用 npm/yarn）
```

### 生成解法模板

```bash
python scripts/new_solution.py 1                  # 全部 5 种语言（Shell 题自动只生成 .sh，数据库题自动生成 .sql + Pandas）
python scripts/new_solution.py "两数之和" --python --go
python scripts/new_solution.py 1 --rust -f        # -f 覆盖已存在的文件
```

### 登录与状态

默认对接 leetcode.cn；国际站把 `--site leetcode.com` 写在子命令之前。

```bash
python scripts/sync_and_test.py login                   # 弹出浏览器，扫码/短信/账密均可
python scripts/sync_and_test.py login --method cookie   # 手动粘贴 csrftoken 和 LEETCODE_SESSION
python scripts/sync_and_test.py status                  # 登录状态和解题统计
python scripts/sync_and_test.py status -s 20            # 附带最近 20 条提交记录
```

### 测试和提交

```bash
python scripts/sync_and_test.py test 150                    # 本地烟雾测试
python scripts/sync_and_test.py remote-test 150             # 远程判题，不计入提交记录
python scripts/sync_and_test.py remote-test 150 --python --go
python scripts/sync_and_test.py submit 150                  # 提交，计入提交记录（会先确认，--yes 跳过）
```

不写语言时处理该题已有代码文件的全部语言，逐个判题后打印汇总；有任何一种未通过时退出码为 1。
本地测试只运行 Python 文件和已有的 jest 用例，正确性以远程判题为准。

```bash
bun run test          # 运行 tests/typescript 下全部 jest 用例
```

## 编程语言版本要求

- TypeScript: ^4.9.0
- Rust: ^1.70.0
- Python: ^3.8
- Go: ^1.20
- Java: ^17

## 贡献指南

欢迎提交新的解法或改进现有解法。请确保：
1. 代码符合相应语言的编码规范
2. 包含必要的注释说明
3. 通过所有测试用例 