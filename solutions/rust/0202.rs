impl Solution {
    /// 202. 快乐数
    /// 把 "n -> 各位数字平方和" 看成一条隐式链表：10 位数的平方和最多 10×81 = 810，
    /// 所以从第一步起数值就落在 [1, 810] 里，序列必然进入循环（1 -> 1 也是一个循环）。
    /// 问题变成 "环里是不是 1"，用 Floyd 快慢指针判环：慢指针走一步、快指针走两步，
    /// 相遇时就在环里，检查相遇点是否为 1。不需要哈希集合，空间 O(1)。
    /// 时间 O(log n)（第一步之后每步只是常数位数的计算，进环前后步数都有常数上界）。
    pub fn is_happy(n: i32) -> bool {
        fn step(mut x: i32) -> i32 {
            let mut total = 0;
            while x > 0 {
                let d = x % 10;
                total += d * d;
                x /= 10;
            }
            total
        }

        let (mut slow, mut fast) = (n, step(n));
        while slow != fast {
            slow = step(slow);
            fast = step(step(fast));
        }
        slow == 1
    }
}
