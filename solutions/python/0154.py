import random
import sys
from typing import List


class Solution:
    def findMin(self, nums: List[int]) -> int:
        """
        154. 寻找旋转排序数组中的最小值 II
        二分查找：拿 nums[mid] 和区间右端 nums[hi] 比较。
        若 nums[mid] > nums[hi]，mid 在左侧"较大段"，最小值在 mid 右边，lo = mid + 1；
        若 nums[mid] < nums[hi]，mid 在右侧"较小段"，最小值在 mid 或其左边，hi = mid；
        若相等，无法判断 mid 在哪一段，但 nums[hi] 有 nums[mid] 作为替身，
        去掉它不会丢失最小值，于是 hi -= 1。
        时间：平均 O(log n)，全相等等最坏情况退化为 O(n)；空间 O(1)。
        """
        lo, hi = 0, len(nums) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] > nums[hi]:
                lo = mid + 1
            elif nums[mid] < nums[hi]:
                hi = mid
            else:
                hi -= 1
        return nums[lo]


if __name__ == "__main__":
    test_cases = [
        ([1, 3, 5], 1),
        ([2, 2, 2, 0, 1], 0),
        ([1], 1),
        ([3, 3, 1, 3], 1),
        ([1, 1, 1, 1], 1),
        ([10, 1, 10, 10, 10], 1),
        ([3, 1, 3], 1),
        ([1, 3, 3], 1),
    ]
    solution = Solution()
    failed = 0
    for i, (nums, expected) in enumerate(test_cases, 1):
        result = solution.findMin(nums)
        ok = result == expected
        failed += not ok
        print(f"测试用例 {i}: {'PASS' if ok else 'FAIL'} (nums={nums}, got={result}, expected={expected})")

    # 对拍：随机含重复的升序数组做 1..n 次旋转，与 min() 比较
    random.seed(154)
    mismatches = 0
    for _ in range(3000):
        n = random.randint(1, 30)
        base = sorted(random.randint(-5, 5) for _ in range(n))
        k = random.randint(1, n)
        nums = base[-k:] + base[:-k]
        if solution.findMin(nums) != min(nums):
            mismatches += 1
    failed += mismatches > 0
    print(f"测试用例 {len(test_cases) + 1}: {'PASS' if mismatches == 0 else 'FAIL'} (3000 个随机旋转数组对拍，不一致 {mismatches} 个)")
    # LeetCode 的运行器也会执行这段自测，通过时不能调用 sys.exit，否则判题程序会被提前结束
    if failed:
        sys.exit(1)
