/**
 * 199. 二叉树的右视图
 * 从右侧看，每一层只能看到最右边的那个节点。
 * 按层 BFS：每轮先记下当前队列长度（即这一层的节点数），依次取出并把孩子按 左 → 右 入队，
 * 这一层取出的最后一个节点就是最右节点。
 * 注意最右节点不一定在右子树里：右子树较浅时，更深层能看到的是左子树的节点。
 * 时间 O(n)，空间 O(w)（w 为树的最大宽度）。
 *
 * 注：TreeNode 类型由 LeetCode 平台注入，本文件用 untyped TNode 接口避免冲突。
 */

interface TNode { val: number; left: TNode | null; right: TNode | null }

function rightSideView(root: TNode | null): number[] {
    const res: number[] = [];
    let level: TNode[] = root ? [root] : [];
    while (level.length > 0) {
        res.push(level[level.length - 1].val);
        const next: TNode[] = [];
        for (const node of level) {
            if (node.left) next.push(node.left);
            if (node.right) next.push(node.right);
        }
        level = next;
    }
    return res;
}

export default rightSideView;
