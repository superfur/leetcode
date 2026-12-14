impl Solution {
    /// 152. 乘积最大子数组
    /// 动态规划：同时维护"以当前元素结尾的子数组"的最大乘积 hi 和最小乘积 lo。
    /// 因为负数会让最大变最小、最小变最大，所以遇到新元素 x 时，
    /// 新的最大/最小只可能来自 x、hi*x、lo*x 三者；0 会把两者都重置为 0，
    /// 下一个元素再从自身重新开始。答案是过程中出现过的最大 hi。
    /// hi/lo 始终是某个子数组的乘积，题目保证它们落在 32 位范围内，用 i32 即可。
    /// 时间 O(n)，空间 O(1)。
    pub fn max_product(nums: Vec<i32>) -> i32 {
        let (mut hi, mut lo, mut ans) = (nums[0], nums[0], nums[0]);
        for &x in &nums[1..] {
            let (a, b) = (hi * x, lo * x);
            hi = x.max(a).max(b);
            lo = x.min(a).min(b);
            ans = ans.max(hi);
        }
        ans
    }
}
