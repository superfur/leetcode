// Definition for a binary tree node.
// #[derive(Debug, PartialEq, Eq)]
// pub struct TreeNode {
//   pub val: i32,
//   pub left: Option<Rc<RefCell<TreeNode>>>,
//   pub right: Option<Rc<RefCell<TreeNode>>>,
// }
use std::cell::RefCell;
use std::rc::Rc;

type Link = Option<Rc<RefCell<TreeNode>>>;

impl Solution {
    /// 199. 二叉树的右视图
    /// 从右侧看，每一层只能看到最右边的那个节点。
    /// 按层 BFS：每轮处理当前这一层的全部节点，把孩子按 左 → 右 放进下一层，
    /// 这一层的最后一个节点就是最右节点。
    /// 注意最右节点不一定在右子树里：右子树较浅时，更深层能看到的是左子树的节点。
    /// 时间 O(n)，空间 O(w)（w 为树的最大宽度）。
    pub fn right_side_view(root: Link) -> Vec<i32> {
        let mut res = Vec::new();
        let mut level: Vec<Rc<RefCell<TreeNode>>> = root.into_iter().collect();
        while let Some(last) = level.last() {
            res.push(last.borrow().val);
            let mut next = Vec::with_capacity(level.len() * 2);
            for node in &level {
                let n = node.borrow();
                if let Some(l) = &n.left {
                    next.push(Rc::clone(l));
                }
                if let Some(r) = &n.right {
                    next.push(Rc::clone(r));
                }
            }
            level = next;
        }
        res
    }
}
