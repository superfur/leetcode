impl Solution {
    /// 198. 打家劫舍
    /// 动态规划：dp[i] = 前 i 间房能偷到的最高金额。
    /// 第 i 间要么不偷（dp[i-1]），要么偷、那么第 i-1 间不能偷（dp[i-2] + nums[i]），
    /// dp[i] = max(dp[i-1], dp[i-2] + nums[i])。
    /// dp[i] 只依赖前两项，用 prev2 / prev1 两个变量滚动即可。
    /// 时间 O(n)，空间 O(1)。
    pub fn rob(nums: Vec<i32>) -> i32 {
        let (mut prev2, mut prev1) = (0, 0); // dp[i-2], dp[i-1]
        for x in nums {
            let cur = prev1.max(prev2 + x);
            prev2 = prev1;
            prev1 = cur;
        }
        prev1
    }
}
