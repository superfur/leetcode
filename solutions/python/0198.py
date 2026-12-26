import random
import sys
from itertools import combinations
from typing import List


class Solution:
    def rob(self, nums: List[int]) -> int:
        """
        198. 打家劫舍
        动态规划：dp[i] = 前 i 间房能偷到的最高金额。
        第 i 间要么不偷（dp[i-1]），要么偷、那么第 i-1 间不能偷（dp[i-2] + nums[i]），
        dp[i] = max(dp[i-1], dp[i-2] + nums[i])。
        dp[i] 只依赖前两项，用 prev2 / prev1 两个变量滚动即可。
        时间 O(n)，空间 O(1)。
        """
        prev2, prev1 = 0, 0  # dp[i-2], dp[i-1]
        for x in nums:
            prev2, prev1 = prev1, max(prev1, prev2 + x)
        return prev1


def brute(nums: List[int]) -> int:
    """枚举所有不含相邻下标的子集，取和的最大值（只用于对拍）。"""
    n, best = len(nums), 0
    for k in range(n + 1):
        for idx in combinations(range(n), k):
            if all(b - a > 1 for a, b in zip(idx, idx[1:])):
                best = max(best, sum(nums[i] for i in idx))
    return best


if __name__ == "__main__":
    test_cases = [
        ([1, 2, 3, 1], 4),
        ([2, 7, 9, 3, 1], 12),
        ([5], 5),
        ([0], 0),
        ([2, 1], 2),
        ([1, 2], 2),
        ([2, 1, 1, 2], 4),
        ([400] * 100, 20000),
    ]
    solution = Solution()
    failed = 0
    for i, (nums, expected) in enumerate(test_cases, 1):
        result = solution.rob(nums)
        ok = result == expected
        failed += not ok
        print(f"测试用例 {i}: {'PASS' if ok else 'FAIL'} (nums={nums if len(nums) <= 10 else '...'}, got={result}, expected={expected})")

    # 对拍：随机小数组与暴力枚举比较
    random.seed(198)
    mismatches = 0
    for _ in range(2000):
        nums = [random.randint(0, 400) for _ in range(random.randint(1, 12))]
        if solution.rob(nums) != brute(nums):
            mismatches += 1
    failed += mismatches > 0
    print(f"测试用例 {len(test_cases) + 1}: {'PASS' if mismatches == 0 else 'FAIL'} (2000 个随机数组与暴力对拍，不一致 {mismatches} 个)")
    # LeetCode 的运行器也会执行这段自测，通过时不能调用 sys.exit，否则判题程序会被提前结束
    if failed:
        sys.exit(1)
