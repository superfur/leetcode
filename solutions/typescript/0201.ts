/**
 * 201. 数字范围按位与
 * 结果就是 left 和 right 二进制的公共前缀（后面补 0）：
 * 设两者从高位起第一个不同的位是第 k 位（left 为 0、right 为 1），
 * 区间内必然跨过 "前缀 + 1 + 全 0" 这个数和它前面的 "前缀 + 0 + 全 1"，所以第 k 位及更低位与完全是 0。
 * Brian Kernighan 做法：反复执行 right &= right - 1 去掉 right 最低位的 1，
 * 直到 right <= left，此时剩下的就是公共前缀。
 * 时间 O(log right)（最多 31 次），空间 O(1)。
 */
function rangeBitwiseAnd(left: number, right: number): number {
    // 输入不超过 2^31 - 1，JS 的 32 位有符号位运算足够
    while (left < right) {
        right &= right - 1;
    }
    return right;
}

export default rangeBitwiseAnd;
