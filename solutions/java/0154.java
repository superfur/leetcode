class Solution {
    /**
     * 154. 寻找旋转排序数组中的最小值 II
     * 二分查找：拿 nums[mid] 和区间右端 nums[hi] 比较。
     * 若 nums[mid] > nums[hi]，mid 在左侧"较大段"，最小值在 mid 右边，lo = mid + 1；
     * 若 nums[mid] < nums[hi]，mid 在右侧"较小段"，最小值在 mid 或其左边，hi = mid；
     * 若相等，无法判断 mid 在哪一段，但 nums[hi] 有 nums[mid] 作为替身，
     * 去掉它不会丢失最小值，于是 hi -= 1。
     * 时间：平均 O(log n)，全相等等最坏情况退化为 O(n)；空间 O(1)。
     */
    public int findMin(int[] nums) {
        int lo = 0;
        int hi = nums.length - 1;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (nums[mid] > nums[hi]) {
                lo = mid + 1;
            } else if (nums[mid] < nums[hi]) {
                hi = mid;
            } else {
                hi--;
            }
        }
        return nums[lo];
    }
}
