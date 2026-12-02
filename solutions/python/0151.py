import random
import sys


class Solution:
    def reverseWords(self, s: str) -> str:
        """
        151. 反转字符串中的单词
        双指针从右往左扫描：先跳过空格找到一个单词的末尾 right，
        再继续向左走到这个单词的开头 left，把 s[left+1..right] 收进结果。
        因为是从右往左取词，收集的顺序就是反转后的顺序，最后用单个空格拼接，
        前导、尾随和连续的多余空格在"跳过空格"这一步里自然被丢掉。
        时间 O(n)，空间 O(n)（Python 字符串不可变，无法原地做）。
        """
        words = []
        i = len(s) - 1
        while i >= 0:
            while i >= 0 and s[i] == " ":
                i -= 1
            if i < 0:
                break
            right = i
            while i >= 0 and s[i] != " ":
                i -= 1
            words.append(s[i + 1:right + 1])
        return " ".join(words)


if __name__ == "__main__":
    test_cases = [
        ("the sky is blue", "blue is sky the"),
        ("  hello world  ", "world hello"),
        ("a good   example", "example good a"),
        ("a", "a"),
        ("  a  ", "a"),
        ("word", "word"),
        ("   two    words", "words two"),
        ("Alice does not even like bob", "bob like even not does Alice"),
        ("1 22 333", "333 22 1"),
    ]
    solution = Solution()
    failed = 0
    for i, (s, expected) in enumerate(test_cases, 1):
        result = solution.reverseWords(s)
        ok = result == expected
        failed += not ok
        print(f"测试用例 {i}: {'PASS' if ok else 'FAIL'} (s={s!r}, got={result!r}, expected={expected!r})")

    # 规模：长度 10^4，全是单字符单词
    big = " ".join("ab"[i % 2] for i in range(5000))
    ok = solution.reverseWords(big) == " ".join(reversed(big.split()))
    failed += not ok
    print(f"测试用例 {len(test_cases) + 1}: {'PASS' if ok else 'FAIL'} (长度 {len(big)})")

    # 对拍：随机串与 split/reversed/join 的结果比较
    random.seed(151)
    mismatches = 0
    for _ in range(2000):
        s = "".join(random.choice("ab1Z   ") for _ in range(random.randint(1, 40)))
        if not s.strip():
            s += "x"  # 题目保证至少有一个单词
        if solution.reverseWords(s) != " ".join(reversed(s.split())):
            mismatches += 1
    failed += mismatches > 0
    print(f"测试用例 {len(test_cases) + 2}: {'PASS' if mismatches == 0 else 'FAIL'} (2000 个随机串对拍，不一致 {mismatches} 个)")
    # LeetCode 的运行器也会执行这段自测，通过时不能调用 sys.exit，否则判题程序会被提前结束
    if failed:
        sys.exit(1)
