import random
import sys


class Solution:
    def rangeBitwiseAnd(self, left: int, right: int) -> int:
        """
        201. 数字范围按位与
        结果就是 left 和 right 二进制的公共前缀（后面补 0）：
        设两者从高位起第一个不同的位是第 k 位（left 为 0、right 为 1），
        区间内必然跨过 "前缀 + 1 + 全 0" 这个数和它前面的 "前缀 + 0 + 全 1"，所以第 k 位及更低位与完全是 0。
        Brian Kernighan 做法：反复执行 right &= right - 1 去掉 right 最低位的 1，
        直到 right <= left，此时剩下的就是公共前缀。
        时间 O(log right)（最多 31 次），空间 O(1)。
        """
        while left < right:
            right &= right - 1
        return right


def brute(left: int, right: int) -> int:
    """暴力逐个按位与（只用于对拍）。"""
    ans = left
    for x in range(left + 1, right + 1):
        ans &= x
    return ans


if __name__ == "__main__":
    test_cases = [
        (5, 7, 4),
        (0, 0, 0),
        (1, 2147483647, 0),
        (2147483647, 2147483647, 2147483647),
        (6, 7, 6),
        (8, 15, 8),
        (7, 8, 0),
    ]
    solution = Solution()
    failed = 0
    for i, (left, right, expected) in enumerate(test_cases, 1):
        result = solution.rangeBitwiseAnd(left, right)
        ok = result == expected
        failed += not ok
        print(f"测试用例 {i}: {'PASS' if ok else 'FAIL'} (left={left}, right={right}, got={result}, expected={expected})")

    random.seed(201)
    mismatches = 0
    for _ in range(2000):
        left = random.randint(0, 5000)
        right = left + random.randint(0, 300)
        if solution.rangeBitwiseAnd(left, right) != brute(left, right):
            mismatches += 1
    failed += mismatches > 0
    print(f"测试用例 {len(test_cases) + 1}: {'PASS' if mismatches == 0 else 'FAIL'} (2000 组随机区间与暴力对拍，不一致 {mismatches} 个)")
    # LeetCode 的运行器也会执行这段自测，通过时不能调用 sys.exit，否则判题程序会被提前结束
    if failed:
        sys.exit(1)
