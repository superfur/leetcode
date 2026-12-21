#!/usr/bin/env python3
"""
LeetCode 同步和测试脚本

功能:
1. 配置 LeetCode 登录信息
2. 同步题目和提交状态
3. 本地测试
4. 远程测试和提交
"""
import argparse
import os
import sys
import json
import time
from pathlib import Path

# Windows 控制台默认 GBK 编码，输出 ✓/✗ 等 Unicode 符号会崩溃，强制 utf-8
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
from typing import Dict, List, Optional

# 添加当前目录到路径
sys.path.insert(0, str(Path(__file__).parent))

from config import (
    load_config, save_config, set_cookies, set_default_site,
    is_configured, get_site_config, CONFIG_FILE
)
from api import LeetCodeAPI, wait_for_result


ROOT_DIR = Path(__file__).parent.parent


# 语言 -> 扩展名；bash 只用于 Shell 题，mysql / pandas 只用于数据库题
_LANG_EXT = {"python": "py", "typescript": "ts", "go": "go", "rust": "rs", "java": "java",
             "bash": "sh", "mysql": "sql", "pandas": "py"}
LANGS = list(_LANG_EXT)


def _find_bash():
    """找一个能跑 .sh 的 bash。Windows 上 System32/WindowsApps 里的 bash.exe 是 WSL 入口，
    未装发行版时跑不起来，所以优先用 Git 自带的 bash。"""
    import shutil
    bash = shutil.which("bash")
    if os.name != "nt":
        return bash
    if bash and not any(k in bash.lower() for k in ("system32", "windowsapps")):
        return bash

    # 显式指定优先：LC_BASH，或 Claude Code 记录的 Git Bash 路径
    for var in ("LC_BASH", "CLAUDE_CODE_GIT_BASH_PATH"):
        if os.environ.get(var) and Path(os.environ[var]).exists():
            return os.environ[var]

    # 推断 Git 安装目录：注册表 → PATH 里每个 git.exe → 常见安装位置
    roots = []
    try:
        import winreg
        for hive in (winreg.HKEY_LOCAL_MACHINE, winreg.HKEY_CURRENT_USER):
            try:
                with winreg.OpenKey(hive, r"SOFTWARE\GitForWindows") as key:
                    roots.append(Path(winreg.QueryValueEx(key, "InstallPath")[0]))
            except OSError:
                pass
    except ImportError:
        pass
    for d in os.environ.get("PATH", "").split(os.pathsep):
        if d and Path(d, "git.exe").exists():
            root = Path(d).resolve().parent
            roots.append(root.parent if root.name.lower() in ("mingw64", "mingw32") else root)
    for base in (os.environ.get("ProgramFiles"), os.environ.get("ProgramFiles(x86)"),
                 os.environ.get("LOCALAPPDATA") and str(Path(os.environ["LOCALAPPDATA"], "Programs"))):
        if base:
            roots.append(Path(base, "Git"))
    for root in roots:
        for cand in (root / "usr" / "bin" / "bash.exe", root / "bin" / "bash.exe"):
            if cand.exists():
                return str(cand)
    return None


def _decode_shell_input(text: str) -> str:
    """Shell 题的 test_cases.json 把文件内容存成单行，换行写成了字面量 \\n，这里还原成真换行。"""
    return text.replace("\\n", "\n")


def find_code_file(problem: Dict, lang: str):
    """查找题目对应的代码文件 solutions/<lang>/<4 位题号>.<ext>，返回 Path 或 None。

    glob 兜底是为了兼容手工创建的 0001_xxx.py 这类带后缀的文件名。
    """
    ext = _LANG_EXT.get(lang)
    if not ext:
        return None
    folder = ROOT_DIR / "solutions" / lang
    pid = f"{problem['id']:04d}"
    exact = folder / f"{pid}.{ext}"
    if exact.exists():
        return exact
    matches = sorted(folder.glob(f"{pid}*.{ext}"))
    return matches[0] if matches else None


def add_lang_args(parser):
    """注册语言参数：--python/--typescript/--go/--rust/--java/--bash/--mysql/--pandas（可叠加），或 --language X。

    一个都不写 = 该题已有代码文件的全部语言。
    """
    parser.add_argument("--language", dest="languages", action="append", choices=LANGS,
                        help="编程语言，可重复；简写 --python/--typescript/--go/--rust/--java/--bash/--mysql/--pandas。"
                             "不写则为该题已有代码的全部语言")
    for lang in LANGS:
        parser.add_argument(f"--{lang}", dest="languages", action="append_const",
                            const=lang, help=argparse.SUPPRESS)


def resolve_langs(args, problem: Dict) -> List[str]:
    """把命令行语言参数解析成要处理的语言列表；未指定时取已有代码文件的语言。"""
    if args.languages:
        return list(dict.fromkeys(args.languages))
    langs = [l for l in LANGS if find_code_file(problem, l)]
    if not langs:
        print(f"题目 #{problem['id']} 还没有任何语言的代码文件，请先运行 new_solution.py")
    return langs


def load_problem(query: str) -> Optional[Dict]:
    from new_solution import find_problem
    problem = find_problem(query)
    if not problem:
        print(f"未找到题目: {query}")
        return None
    print(f"题目: #{problem['id']} - {problem['title']}")
    return problem


def login_api(site) -> Optional[LeetCodeAPI]:
    """返回已登录的 API 对象；未配置/已失效时打印原因并返回 None。"""
    if not is_configured(site):
        print("尚未配置 LeetCode 登录信息，请先运行: python scripts/sync_and_test.py login")
        return None
    api = LeetCodeAPI(site)
    if not api.is_logged_in():
        print("登录状态已失效，请重新运行: python scripts/sync_and_test.py login")
        return None
    return api


def print_verdict(lang: str, final: Optional[Dict]) -> bool:
    """打印一种语言的判题结果，返回是否 Accepted。"""
    if not final:
        print(f"  [FAIL] {lang}: 等待结果超时")
        return False
    code = final.get("status_code")
    # 「运行代码」时 status_code=10 只表示跑完了，答案对不对要看 correct_answer
    wrong = code == 10 and final.get("correct_answer") is False
    ok = code == 10 and not wrong
    # 判题文案以服务端返回的 status_msg 为准 (Accepted / Wrong Answer / ...)
    verdict = "Wrong Answer" if wrong else (
        final.get("status_msg") or ("Accepted" if ok else f"状态码 {code}"))
    line = (f"  [{'OK' if ok else 'FAIL'}] {lang}: {verdict}"
            f"  {final.get('total_correct')}/{final.get('total_testcase')}")
    if final.get("status_runtime"):
        line += f", {final['status_runtime']}"
    if final.get("status_memory"):
        line += f", {final['status_memory']}"
    print(line)
    if not ok and final.get("error"):
        print(f"         {final['error']}")
    if wrong:
        print(f"         输出: {final.get('code_answer')}")
        print(f"         期望: {final.get('expected_code_answer')}")
    return ok


def _ensure_english_slug(api, problem):
    """本地 title_slug 可能是中文目录名；leetcode API 需要英文 slug，按题号查并更新。"""
    slug = problem.get("title_slug", "")
    if slug and not slug.isascii():
        en = api.get_slug_by_id(problem["id"])
        if en:
            problem["title_slug"] = en
        else:
            print(f"[!] 无法获取题目 #{problem['id']} 的英文 slug (仍用 '{slug}')")
    return problem.get("title_slug")


def cmd_login(args):
    """登录配置命令"""
    site = args.site or None
    method = getattr(args, "method", None) or "browser"

    print("=" * 56)
    print("LeetCode 登录")
    print("=" * 56)

    if method == "cookie":
        from auth import cookie_login_and_save
        ok = cookie_login_and_save(site)
    else:
        from auth import login_and_save
        ok = login_and_save(site)

    if not ok:
        return False

    # 验证登录状态
    print("\n正在验证登录状态...")
    api = LeetCodeAPI(site)
    if api.is_logged_in():
        user_info = api.get_user_info()
        username = user_info.get("username", "Unknown")
        print(f"[OK] 登录有效! 用户: {username}")
        return True
    else:
        print("[!] cookie 已保存，但服务器验证未通过。")
        print("    可能原因: cookie 失效 / 网络问题 / 站点接口变化。")
        return False


def cmd_status(args):
    """查看状态命令"""
    site = args.site or None

    print("=" * 50)
    print("LeetCode 状态")
    print("=" * 50)

    api = login_api(site)
    if not api:
        return False

    user_info = api.get_user_info()
    if user_info:
        print(f"用户: {user_info.get('username', 'N/A')}")
        print(f"总解决: {user_info.get('totalSolved', 0)} / {user_info.get('totalQuestions', 0)}")
        print(f"  - 简单: {user_info.get('easySolved', 0)}")
        print(f"  - 中等: {user_info.get('mediumSolved', 0)}")
        print(f"  - 困难: {user_info.get('hardSolved', 0)}")
    else:
        print("无法获取用户信息")

    if getattr(args, "submissions", None):
        print()
        print_submissions(api, args.submissions)


def cmd_sync(args):
    """同步命令"""
    site = args.site or None
    force = args.force

    print("=" * 50)
    print("同步 LeetCode 数据")
    print("=" * 50)

    if not is_configured(site):
        print("尚未配置 LeetCode 登录信息")
        return False

    api = LeetCodeAPI(site)

    # 同步题目列表
    print("\n正在同步题目列表...")
    problems = api.fetch_problem_list()
    print(f"获取到 {len(problems)} 道题目")

    # 同步已解决题目
    print("\n正在同步解决状态...")
    solved_count = 0
    total_count = len(problems)

    # 更新 problems.json
    problems_file = ROOT_DIR / "problems.json"
    local_problems = {}

    if problems_file.exists():
        with open(problems_file, "r") as f:
            local_problems = json.load(f)

    for problem in problems:
        stat = problem.get("stat", {})
        question_id = stat.get("frontend_question_id", 0)
        title_slug = stat.get("question__title_slug", "")
        status = problem.get("status", "")

        is_solved = status == "ac"
        if is_solved:
            solved_count += 1

        # 更新本地
        local_problems[str(question_id)] = {
            "title_slug": title_slug,
            "solved": is_solved,
            "status": status
        }

    with open(problems_file, "w") as f:
        json.dump(local_problems, f, indent=2)

    print(f"已解决: {solved_count} / {total_count}")

    # 同步提交历史
    print("\n正在同步提交历史...")
    submissions = api.fetch_user_submissions(limit=50)
    print(f"获取到 {len(submissions)} 条提交记录")

    # 保存提交历史
    submissions_file = ROOT_DIR / "submissions.json"
    submissions_data = []
    if submissions_file.exists():
        with open(submissions_file, "r") as f:
            submissions_data = json.load(f)

    # 合并新提交
    existing_ids = {s.get("id") for s in submissions_data}
    for sub in submissions:
        if sub.get("id") not in existing_ids:
            submissions_data.insert(0, sub)

    # 只保留最近100条
    submissions_data = submissions_data[:100]

    with open(submissions_file, "w") as f:
        json.dump(submissions_data, f, indent=2)

    print("\n同步完成!")


def cmd_test(args):
    """本地烟雾测试：只确认代码能跑，不校验答案。"""
    import shutil
    import subprocess

    problem = load_problem(args.query)
    if not problem:
        return False
    langs = resolve_langs(args, problem)
    if not langs:
        return False

    pid = f"{problem['id']:04d}"
    all_ok = True
    for lang in langs:
        code_file = find_code_file(problem, lang)
        if not code_file:
            print(f"  [跳过] {lang}: 代码文件不存在")
            continue

        if lang == "python":
            cmd = [sys.executable, str(code_file)]
        elif lang == "typescript":
            tests = sorted((ROOT_DIR / "tests" / "typescript").glob(f"{pid}-*.test.ts"))
            runner = shutil.which("bunx")
            if not tests or not runner:
                print(f"  [跳过] {lang}: 没有 tests/typescript/{pid}-*.test.ts 或未安装 bun")
                continue
            cmd = [runner, "jest", tests[0].name]
        elif lang == "bash":
            bash = _find_bash()
            if not bash:
                print(f"  [跳过] {lang}: 未找到 bash（Windows 请安装 Git for Windows，或用 LC_BASH 环境变量指定 bash.exe）")
                continue
            ok = _run_shell_examples(bash, code_file, problem)
            all_ok = all_ok and ok
            continue
        elif lang == "pandas":
            ok = _run_pandas_examples(code_file, problem)
            all_ok = all_ok and ok is not False
            continue
        else:
            print(f"  [跳过] {lang}: 没有本地运行器，请用 remote-test")
            continue

        result = subprocess.run(cmd, cwd=ROOT_DIR, capture_output=True, text=True,
                                encoding="utf-8", errors="replace")
        ok = result.returncode == 0
        all_ok = all_ok and ok
        print(f"  [{'OK' if ok else 'FAIL'}] {lang}: {code_file.name}")
        if not ok:
            output = (result.stderr or result.stdout or "").strip()
            print("\n".join("         " + line for line in output.splitlines()[-30:]))

    print("\n本地测试只是烟雾测试，正确性请以 remote-test 为准")
    return all_ok


def _run_shell_examples(bash: str, code_file: Path, problem: Dict) -> bool:
    """Shell 题的本地烟雾测试：在临时目录里把每个示例输入写成 file.txt / words.txt，
    再用 bash 运行脚本并打印输出，只确认脚本能跑。"""
    import subprocess
    import tempfile

    test_cases_file = ROOT_DIR / "problems" / problem["folder_name"] / "test_cases.json"
    inputs = [""]
    if test_cases_file.exists():
        with open(test_cases_file, "r", encoding="utf-8") as f:
            inputs = [tc.get("input", "") for tc in json.load(f).get("test_cases", [])] or [""]

    all_ok = True
    for i, text in enumerate(inputs, 1):
        with tempfile.TemporaryDirectory() as tmp:
            content = _decode_shell_input(text) + "\n"
            for name in ("file.txt", "words.txt"):
                Path(tmp, name).write_text(content, encoding="utf-8", newline="\n")
            result = subprocess.run([bash, str(code_file.resolve())], cwd=tmp, capture_output=True,
                                    text=True, encoding="utf-8", errors="replace")
        ok = result.returncode == 0
        all_ok = all_ok and ok
        print(f"  [{'OK' if ok else 'FAIL'}] bash: {code_file.name} 示例 {i}")
        output = (result.stdout if ok else (result.stderr or result.stdout) or "").rstrip()
        print("\n".join("         " + line for line in output.splitlines()[-30:]) or "         (无输出)")
    return all_ok


# 在子进程里跑：按示例 JSON 的 headers/rows 建 DataFrame，按表的顺序传给解法函数，打印结果。
# 函数返回 None（就地修改型，如 196）时打印修改后的输入表。退出码 3 = 环境不支持，跳过。
_PANDAS_RUNNER = r'''
import importlib.util, inspect, json, sys
try:
    import pandas as pd
except ImportError:
    print("当前 Python 未安装 pandas（pip install pandas）")
    sys.exit(3)
data = json.loads(sys.argv[2])
if not isinstance(data, dict) or "headers" not in data or "rows" not in data:
    print("示例输入不是 headers/rows 格式，无法在本地构造 DataFrame")
    sys.exit(3)
spec = importlib.util.spec_from_file_location("solution", sys.argv[1])
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
funcs = [f for f in vars(mod).values() if inspect.isfunction(f) and f.__module__ == "solution"]
if not funcs:
    print("解法文件里没有找到函数")
    sys.exit(1)
frames = {t: pd.DataFrame(data["rows"].get(t, []), columns=cols) for t, cols in data["headers"].items()}
result = funcs[0](*frames.values())
pd.set_option("display.width", 200)
if result is None:
    for t, df in frames.items():
        print(f"{t}:")
        print(df.to_string(index=False))
else:
    print(result.to_string(index=False) if hasattr(result, "to_string") else result)
'''


def _run_pandas_examples(code_file: Path, problem: Dict) -> Optional[bool]:
    """Pandas 题的本地烟雾测试：每个示例跑一次解法函数并打印结果；没装 pandas 时跳过（返回 None）。"""
    import subprocess

    test_cases_file = ROOT_DIR / "problems" / problem["folder_name"] / "test_cases.json"
    inputs = []
    if test_cases_file.exists():
        with open(test_cases_file, "r", encoding="utf-8") as f:
            inputs = [tc.get("input", "") for tc in json.load(f).get("test_cases", [])]
    if not inputs:
        print(f"  [跳过] pandas: 没有示例输入")
        return None

    all_ok = True
    for i, text in enumerate(inputs, 1):
        result = subprocess.run([sys.executable, "-c", _PANDAS_RUNNER, str(code_file), text],
                                cwd=ROOT_DIR, capture_output=True, text=True,
                                encoding="utf-8", errors="replace")
        output = (result.stdout if result.returncode in (0, 3) else (result.stderr or result.stdout) or "").rstrip()
        if result.returncode == 3:
            print(f"  [跳过] pandas: {output}")
            return None
        ok = result.returncode == 0
        all_ok = all_ok and ok
        print(f"  [{'OK' if ok else 'FAIL'}] pandas: {code_file.name} 示例 {i}")
        print("\n".join("         " + line for line in output.splitlines()[-30:]) or "         (无输出)")
    return all_ok


def _example_input(api, problem: Dict) -> str:
    """取题目的示例输入：test_cases.json 里每个 input 是一行参数，按行拼回去。"""
    test_cases_file = ROOT_DIR / "problems" / problem["folder_name"] / "test_cases.json"
    if test_cases_file.exists():
        with open(test_cases_file, "r", encoding="utf-8") as f:
            inputs = [tc.get("input", "") for tc in json.load(f).get("test_cases", [])]
        if any(inputs):
            return "\n".join(inputs)
    detail = api.fetch_problem_detail(problem["title_slug"]) or {}
    return detail.get("exampleTestcases") or detail.get("sampleTestCase") or ""


def _judge(api, problem: Dict, langs: List[str], send, wait: int, delay: int, retries: int) -> bool:
    """对每种语言调用 send(lang, code) 发起判题并等待结果，最后打印汇总。

    send 返回 None 时视为被限流 (HTTP 429)，按 10s/20s/30s 退避重试。
    """
    accepted, total = 0, 0
    for lang in langs:
        code_file = find_code_file(problem, lang)
        if not code_file:
            print(f"  [跳过] {lang}: 代码文件不存在")
            continue
        if total and delay > 0:
            time.sleep(delay)  # 连续请求之间留间隔，避免限流
        total += 1
        code = code_file.read_text(encoding="utf-8")

        result = None
        for attempt in range(retries + 1):
            try:
                result = send(lang, code)
            except Exception as e:  # 异常时请求可能已送达，不重试以免重复提交
                print(f"  ! {lang}: {e}")
                break
            if result is not None or attempt == retries:
                break
            backoff = 10 * (attempt + 1)
            print(f"  ! {lang}: 请求失败/被限流，{backoff}s 后重试 ({attempt + 1}/{retries})")
            time.sleep(backoff)
        if result is None:
            print(f"  [FAIL] {lang}: 请求失败")
            continue

        submission_id = result.get("submission_id") or result.get("submissionId")
        if print_verdict(lang, wait_for_result(submission_id, api, max_wait=wait)):
            accepted += 1

    print(f"\n{accepted}/{total} Accepted")
    return total > 0 and accepted == total


def cmd_remote_test(args):
    """远程测试命令（不计入提交记录）"""
    api = login_api(args.site or None)
    if not api:
        return False
    problem = load_problem(args.query)
    if not problem:
        return False
    langs = resolve_langs(args, problem)
    if not langs:
        return False

    slug = _ensure_english_slug(api, problem)
    test_case = _example_input(api, problem)
    if "bash" in langs:
        test_case = _decode_shell_input(test_case)
    print(f"远程测试: {', '.join(langs)}")
    return _judge(api, problem, langs,
                  lambda lang, code: api.run_test(slug, lang, code, test_case),
                  args.wait, args.delay, args.retry)


def cmd_submit(args):
    """提交命令（计入提交记录）"""
    api = login_api(args.site or None)
    if not api:
        return False
    problem = load_problem(args.query)
    if not problem:
        return False
    langs = resolve_langs(args, problem)
    if not langs:
        return False

    slug = _ensure_english_slug(api, problem)
    print(f"将提交到 {api.site}: {slug} [{', '.join(langs)}]  (会计入提交记录)")
    if not args.yes:
        if input("是否继续? (y/n): ").strip().lower() != "y":
            print("已取消")
            return True

    return _judge(api, problem, langs,
                  lambda lang, code: api.submit_solution(slug, lang, code),
                  args.wait, args.delay, args.retry)


def print_submissions(api, limit: int):
    from datetime import datetime

    print(f"最近 {limit} 条提交记录")
    print("-" * 72)
    for sub in api.fetch_user_submissions(limit=limit):
        when = datetime.fromtimestamp(int(sub.get("timestamp") or 0)).strftime("%Y-%m-%d %H:%M")
        print(f"{when}  {sub.get('status', '?'):<22} {sub.get('lang', ''):<12} {sub.get('title', '')}")


def cmd_submissions(args):
    """查看提交历史命令"""
    api = login_api(args.site or None)
    if not api:
        return False
    print_submissions(api, args.limit)


def main():
    parser = argparse.ArgumentParser(
        description="LeetCode 登录 / 测试 / 提交工具",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例 (题目可用 编号 / 中文名 / slug；不写语言 = 该题已有代码的全部语言):
    python scripts/sync_and_test.py login [--method cookie]
    python scripts/sync_and_test.py status [-s 20]
    python scripts/sync_and_test.py test 150
    python scripts/sync_and_test.py remote-test 150 --python --go
    python scripts/sync_and_test.py submit 150 [--yes]
    python scripts/sync_and_test.py --site leetcode.com submit 150 --rust
        """
    )
    parser.add_argument("--site", choices=["leetcode.com", "leetcode.cn"],
                        help="指定 LeetCode 站点 (写在子命令之前)")
    subparsers = parser.add_subparsers(dest="command", help="可用命令")

    login_parser = subparsers.add_parser("login", help="登录 LeetCode")
    login_parser.add_argument("--site", choices=["leetcode.com", "leetcode.cn"],
                              help="指定站点 (默认 leetcode.cn)")
    login_parser.add_argument("--method", choices=["browser", "cookie"], default="browser",
                              help="登录方式: browser=浏览器自动化(默认) / cookie=手动粘贴")

    status_parser = subparsers.add_parser("status", help="查看登录状态")
    status_parser.add_argument("-s", "--submissions", type=int, nargs="?", const=20, metavar="N",
                               help="同时列出最近 N 条提交记录 (默认 20)")

    sync_parser = subparsers.add_parser("sync", help="同步题目和提交状态到 problems.json / submissions.json")
    sync_parser.add_argument("--force", action="store_true", help="强制重新同步")

    test_parser = subparsers.add_parser("test", help="本地烟雾测试")
    test_parser.add_argument("query", help="题目查询 (编号/名称/slug)")
    add_lang_args(test_parser)

    for name, help_text in (("remote-test", "远程测试 (不计入提交记录)"),
                            ("submit", "提交代码 (计入提交记录)")):
        p = subparsers.add_parser(name, help=help_text)
        p.add_argument("query", help="题目查询 (编号/名称/slug)")
        add_lang_args(p)
        p.add_argument("--wait", type=int, default=60, help="每种语言等待判题的最大秒数")
        p.add_argument("--delay", type=int, default=8, help="相邻两次请求的间隔秒数 (防限流)")
        p.add_argument("--retry", type=int, default=3, help="请求失败/限流时的重试次数")
        if name == "submit":
            p.add_argument("--yes", "-y", action="store_true", help="跳过确认")

    submissions_parser = subparsers.add_parser("submissions", help="查看提交历史")
    submissions_parser.add_argument("--limit", type=int, default=20, help="显示数量")

    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        return 0

    commands = {
        "login": cmd_login,
        "status": cmd_status,
        "sync": cmd_sync,
        "test": cmd_test,
        "remote-test": cmd_remote_test,
        "submit": cmd_submit,
        "submissions": cmd_submissions,
    }
    # 各 cmd_* 失败时返回 False，转成非零退出码方便脚本/Claude 判断
    return 1 if commands[args.command](args) is False else 0


if __name__ == "__main__":
    sys.exit(main())
