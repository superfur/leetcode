class Solution {
    /**
     * 153. 寻找旋转排序数组中的最小值
     * 二分查找：拿 nums[mid] 和区间右端 nums[hi] 比较。
     * 若 nums[mid] > nums[hi]，说明 mid 在左侧"较大段"，最小值一定在 mid 右边，lo = mid + 1；
     * 否则 mid 在右侧"较小段"（或数组未旋转），最小值在 mid 或其左边，hi = mid。
     * 元素互不相同，所以不会出现相等导致无法判断方向的情况；lo == hi 时即为最小值。
     * 时间 O(log n)，空间 O(1)。
     */
    public int findMin(int[] nums) {
        int lo = 0;
        int hi = nums.length - 1;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (nums[mid] > nums[hi]) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        return nums[lo];
    }
}
