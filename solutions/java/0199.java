/**
 * Definition for a binary tree node.
 * public class TreeNode {
 *     int val;
 *     TreeNode left;
 *     TreeNode right;
 *     TreeNode() {}
 *     TreeNode(int val) { this.val = val; }
 *     TreeNode(int val, TreeNode left, TreeNode right) {
 *         this.val = val;
 *         this.left = left;
 *         this.right = right;
 *     }
 * }
 */
class Solution {
    /**
     * 199. 二叉树的右视图
     * 从右侧看，每一层只能看到最右边的那个节点。
     * 按层 BFS：每轮先记下当前队列长度（即这一层的节点数），依次弹出并把孩子按 左 → 右 入队，
     * 这一层弹出的最后一个节点就是最右节点。
     * 注意最右节点不一定在右子树里：右子树较浅时，更深层能看到的是左子树的节点。
     * 时间 O(n)，空间 O(w)（w 为树的最大宽度）。
     */
    public List<Integer> rightSideView(TreeNode root) {
        List<Integer> res = new java.util.ArrayList<>();
        java.util.Deque<TreeNode> queue = new java.util.ArrayDeque<>();
        if (root != null) {
            queue.offer(root);
        }
        while (!queue.isEmpty()) {
            TreeNode node = null;
            for (int i = queue.size(); i > 0; i--) {
                node = queue.poll();
                if (node.left != null) {
                    queue.offer(node.left);
                }
                if (node.right != null) {
                    queue.offer(node.right);
                }
            }
            res.add(node.val); // 循环结束时 node 是本层最后一个
        }
        return res;
    }
}
