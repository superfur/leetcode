import random
import sys
from typing import List


class Solution:
    def findMin(self, nums: List[int]) -> int:
        """
        153. 寻找旋转排序数组中的最小值
        二分查找：拿 nums[mid] 和区间右端 nums[hi] 比较。
        若 nums[mid] > nums[hi]，说明 mid 在左侧"较大段"，最小值一定在 mid 右边，lo = mid + 1；
        否则 mid 在右侧"较小段"（或数组未旋转），最小值在 mid 或其左边，hi = mid。
        元素互不相同，所以不会出现相等导致无法判断方向的情况；lo == hi 时即为最小值。
        时间 O(log n)，空间 O(1)。
        """
        lo, hi = 0, len(nums) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] > nums[hi]:
                lo = mid + 1
            else:
                hi = mid
        return nums[lo]


if __name__ == "__main__":
    test_cases = [
        ([3, 4, 5, 1, 2], 1),
        ([4, 5, 6, 7, 0, 1, 2], 0),
        ([11, 13, 15, 17], 11),
        ([1], 1),
        ([2, 1], 1),
        ([1, 2], 1),
        ([5, 1, 2, 3, 4], 1),
        ([2, 3, 4, 5, 1], 1),
    ]
    solution = Solution()
    failed = 0
    for i, (nums, expected) in enumerate(test_cases, 1):
        result = solution.findMin(nums)
        ok = result == expected
        failed += not ok
        print(f"测试用例 {i}: {'PASS' if ok else 'FAIL'} (nums={nums}, got={result}, expected={expected})")

    # 对拍：随机互异升序数组做 1..n 次旋转，与 min() 比较
    random.seed(153)
    mismatches = 0
    for _ in range(3000):
        n = random.randint(1, 30)
        base = sorted(random.sample(range(-5000, 5001), n))
        k = random.randint(1, n)
        nums = base[-k:] + base[:-k]
        if solution.findMin(nums) != min(nums):
            mismatches += 1
    failed += mismatches > 0
    print(f"测试用例 {len(test_cases) + 1}: {'PASS' if mismatches == 0 else 'FAIL'} (3000 个随机旋转数组对拍，不一致 {mismatches} 个)")
    # LeetCode 的运行器也会执行这段自测，通过时不能调用 sys.exit，否则判题程序会被提前结束
    if failed:
        sys.exit(1)
