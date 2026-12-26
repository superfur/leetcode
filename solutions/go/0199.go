package main

// Definition for a binary tree node.
// type TreeNode struct {
// 	Val   int
// 	Left  *TreeNode
// 	Right *TreeNode
// }

// 199. 二叉树的右视图
// 从右侧看，每一层只能看到最右边的那个节点。
// 按层 BFS：每轮处理当前这一层的全部节点，把孩子按 左 → 右 放进下一层，
// 这一层的最后一个节点就是最右节点。
// 注意最右节点不一定在右子树里：右子树较浅时，更深层能看到的是左子树的节点。
// 时间 O(n)，空间 O(w)（w 为树的最大宽度）。
func rightSideView(root *TreeNode) []int {
	res := []int{}
	if root == nil {
		return res
	}
	level := []*TreeNode{root}
	for len(level) > 0 {
		res = append(res, level[len(level)-1].Val)
		next := []*TreeNode{}
		for _, node := range level {
			if node.Left != nil {
				next = append(next, node.Left)
			}
			if node.Right != nil {
				next = append(next, node.Right)
			}
		}
		level = next
	}
	return res
}
