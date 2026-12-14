import random
import sys
from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        """
        152. 乘积最大子数组
        动态规划：同时维护"以当前元素结尾的子数组"的最大乘积 hi 和最小乘积 lo。
        因为负数会让最大变最小、最小变最大，所以遇到新元素 x 时，
        新的最大/最小只可能来自 x、hi*x、lo*x 三者；0 会把两者都重置为 0，
        下一个元素再从自身重新开始。答案是过程中出现过的最大 hi。
        时间 O(n)，空间 O(1)。
        """
        hi = lo = ans = nums[0]
        for x in nums[1:]:
            a, b = hi * x, lo * x
            hi = max(x, a, b)
            lo = min(x, a, b)
            ans = max(ans, hi)
        return ans


if __name__ == "__main__":
    def brute(nums: List[int]) -> int:
        best = nums[0]
        for i in range(len(nums)):
            p = 1
            for j in range(i, len(nums)):
                p *= nums[j]
                best = max(best, p)
        return best

    test_cases = [
        ([2, 3, -2, 4], 6),
        ([-2, 0, -1], 0),
        ([-2], -2),
        ([0], 0),
        ([-2, 3, -4], 24),
        ([-1, -2, -3], 6),
        ([0, 2], 2),
        ([-3, 0, -2], 0),
        ([2, -5, -2, -4, 3], 24),
        ([-1, 0, -1], 0),
        ([1, 1, 1], 1),
    ]
    solution = Solution()
    failed = 0
    for i, (nums, expected) in enumerate(test_cases, 1):
        result = solution.maxProduct(nums)
        ok = result == expected
        failed += not ok
        print(f"测试用例 {i}: {'PASS' if ok else 'FAIL'} (nums={nums}, got={result}, expected={expected})")

    # 规模：长度 2 * 10^4，元素只取 ±1/0，乘积不会膨胀
    random.seed(152)
    big = [random.choice([1, -1, 1, -1, 0]) for _ in range(20000)]
    ok = solution.maxProduct(big) == 1
    failed += not ok
    print(f"测试用例 {len(test_cases) + 1}: {'PASS' if ok else 'FAIL'} (长度 {len(big)})")

    # 对拍：随机小数组与 O(n^2) 暴力枚举比较
    mismatches = 0
    for _ in range(3000):
        nums = [random.randint(-10, 10) for _ in range(random.randint(1, 9))]
        if solution.maxProduct(nums) != brute(nums):
            mismatches += 1
    failed += mismatches > 0
    print(f"测试用例 {len(test_cases) + 2}: {'PASS' if mismatches == 0 else 'FAIL'} (3000 个随机数组对拍，不一致 {mismatches} 个)")
    # LeetCode 的运行器也会执行这段自测，通过时不能调用 sys.exit，否则判题程序会被提前结束
    if failed:
        sys.exit(1)
