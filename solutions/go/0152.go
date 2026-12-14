package main

// 152. 乘积最大子数组
// 动态规划：同时维护"以当前元素结尾的子数组"的最大乘积 hi 和最小乘积 lo。
// 因为负数会让最大变最小、最小变最大，所以遇到新元素 x 时，
// 新的最大/最小只可能来自 x、hi*x、lo*x 三者；0 会把两者都重置为 0，
// 下一个元素再从自身重新开始。答案是过程中出现过的最大 hi。
// 时间 O(n)，空间 O(1)。
func maxProduct(nums []int) int {
	hi, lo, ans := nums[0], nums[0], nums[0]
	for _, x := range nums[1:] {
		a, b := hi*x, lo*x
		hi = max(x, a, b)
		lo = min(x, a, b)
		ans = max(ans, hi)
	}
	return ans
}
