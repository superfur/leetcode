import random
import sys
from collections import deque
from typing import List, Optional


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

try:
    TreeNode
except NameError:
    class TreeNode:
        def __init__(self, val=0, left=None, right=None):
            self.val = val
            self.left = left
            self.right = right


class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        """
        199. 二叉树的右视图
        从右侧看，每一层只能看到最右边的那个节点。
        按层 BFS：每轮先记下当前队列长度（即这一层的节点数），依次弹出并把孩子按 左 → 右 入队，
        这一层弹出的最后一个节点就是最右节点。
        注意最右节点不一定在右子树里：右子树较浅时，更深层能看到的是左子树的节点。
        时间 O(n)，空间 O(w)（w 为树的最大宽度）。
        """
        res: List[int] = []
        queue = deque([root] if root else [])
        while queue:
            for i in range(len(queue)):
                node = queue.popleft()
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            res.append(node.val)  # 循环结束时 node 是本层最后一个
        return res


# ---------- helpers ----------
def from_level_order(values: List[Optional[int]]) -> Optional[TreeNode]:
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        node = queue.popleft()
        if i < len(values):
            if values[i] is not None:
                node.left = TreeNode(values[i])
                queue.append(node.left)
            i += 1
        if i < len(values):
            if values[i] is not None:
                node.right = TreeNode(values[i])
                queue.append(node.right)
            i += 1
    return root


def right_view_dfs(root: Optional[TreeNode]) -> List[int]:
    """另一种思路（只用于对拍）：先右后左的 DFS，每个深度第一次到达的节点就是右视图。"""
    res: List[int] = []

    def dfs(node: Optional[TreeNode], depth: int) -> None:
        if node is None:
            return
        if depth == len(res):
            res.append(node.val)
        dfs(node.right, depth + 1)
        dfs(node.left, depth + 1)

    dfs(root, 0)
    return res


def random_tree(n: int) -> Optional[TreeNode]:
    if n == 0:
        return None
    nodes = [TreeNode(random.randint(-100, 100)) for _ in range(n)]
    # 随机挂到某个还有空位的已有节点上，得到形态各异的二叉树
    free = [(nodes[0], "left"), (nodes[0], "right")]
    for node in nodes[1:]:
        parent, side = free.pop(random.randrange(len(free)))
        setattr(parent, side, node)
        free += [(node, "left"), (node, "right")]
    return nodes[0]


if __name__ == "__main__":
    test_cases = [
        ([1, 2, 3, None, 5, None, 4], [1, 3, 4]),
        ([1, 2, 3, 4, None, None, None, 5], [1, 3, 4, 5]),
        ([1, None, 3], [1, 3]),
        ([], []),
        ([1], [1]),
        ([1, 2], [1, 2]),
        ([1, 2, 3, 4], [1, 3, 4]),
    ]
    solution = Solution()
    failed = 0
    for i, (values, expected) in enumerate(test_cases, 1):
        result = solution.rightSideView(from_level_order(values))
        ok = result == expected
        failed += not ok
        print(f"测试用例 {i}: {'PASS' if ok else 'FAIL'} (input={values}, got={result}, expected={expected})")

    random.seed(199)
    mismatches = 0
    for _ in range(1000):
        root = random_tree(random.randint(0, 100))
        if solution.rightSideView(root) != right_view_dfs(root):
            mismatches += 1
    failed += mismatches > 0
    print(f"测试用例 {len(test_cases) + 1}: {'PASS' if mismatches == 0 else 'FAIL'} (1000 棵随机二叉树与 DFS 解法对拍，不一致 {mismatches} 棵)")
    # LeetCode 的运行器也会执行这段自测，通过时不能调用 sys.exit，否则判题程序会被提前结束
    if failed:
        sys.exit(1)
