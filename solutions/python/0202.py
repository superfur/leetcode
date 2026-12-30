import sys


class Solution:
    def isHappy(self, n: int) -> bool:
        """
        202. 快乐数
        把 "n -> 各位数字平方和" 看成一条隐式链表：10 位数的平方和最多 10×81 = 810，
        所以从第一步起数值就落在 [1, 810] 里，序列必然进入循环（1 -> 1 也是一个循环）。
        问题变成 "环里是不是 1"，用 Floyd 快慢指针判环：慢指针走一步、快指针走两步，
        相遇时就在环里，检查相遇点是否为 1。不需要哈希集合，空间 O(1)。
        时间 O(log n)（第一步之后每步只是常数位数的计算，进环前后步数都有常数上界）。
        """

        def step(x: int) -> int:
            total = 0
            while x:
                x, d = divmod(x, 10)
                total += d * d
            return total

        slow, fast = n, step(n)
        while slow != fast:
            slow = step(slow)
            fast = step(step(fast))
        return slow == 1


def is_happy_set(n: int) -> bool:
    """哈希集合记录出现过的数（只用于对拍）。"""
    seen = set()
    while n != 1 and n not in seen:
        seen.add(n)
        n = sum(int(c) ** 2 for c in str(n))
    return n == 1


if __name__ == "__main__":
    test_cases = [
        (19, True),
        (2, False),
        (1, True),
        (7, True),
        (4, False),  # 不快乐数都会落入 4 -> 16 -> 37 -> 58 -> 89 -> 145 -> 42 -> 20 -> 4
        (2147483647, False),
        (1111111, True),
    ]
    solution = Solution()
    failed = 0
    for i, (n, expected) in enumerate(test_cases, 1):
        result = solution.isHappy(n)
        ok = result == expected
        failed += not ok
        print(f"测试用例 {i}: {'PASS' if ok else 'FAIL'} (n={n}, got={result}, expected={expected})")

    mismatches = sum(solution.isHappy(n) != is_happy_set(n) for n in range(1, 20001))
    failed += mismatches > 0
    print(f"测试用例 {len(test_cases) + 1}: {'PASS' if mismatches == 0 else 'FAIL'} (1..20000 与哈希集合解法对拍，不一致 {mismatches} 个)")
    # LeetCode 的运行器也会执行这段自测，通过时不能调用 sys.exit，否则判题程序会被提前结束
    if failed:
        sys.exit(1)
