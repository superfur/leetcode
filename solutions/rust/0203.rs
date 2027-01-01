// Definition for singly-linked list.
// #[derive(PartialEq, Eq, Clone, Debug)]
// pub struct ListNode {
//     pub val: i32,
//     pub next: Option<Box<ListNode>>,
// }
//
// impl ListNode {
//     #[inline]
//     fn new(val: i32) -> Self {
//         ListNode { val, next: None }
//     }
// }

impl Solution {
    /// 203. 移除链表元素
    /// 哑节点 + 单次扫描：在 head 前挂一个哑节点，头节点就和普通节点一样处理，
    /// 不用单独写 "连续删掉开头若干个" 的分支。
    /// cur 始终指向已确认保留的最后一个节点：cur.next 要删就跳过它（cur 不动，
    /// 因为新的 cur.next 也可能要删），否则 cur 前进一步。
    /// 时间 O(n)，空间 O(1)。
    pub fn remove_elements(head: Option<Box<ListNode>>, val: i32) -> Option<Box<ListNode>> {
        let mut dummy = Box::new(ListNode { val: 0, next: head });
        let mut cur = &mut dummy;
        while cur.next.is_some() {
            if cur.next.as_ref().unwrap().val == val {
                // take 出要删的节点，把它的后继接回来；被删节点在这里被释放
                let removed = cur.next.take().unwrap();
                cur.next = removed.next;
            } else {
                cur = cur.next.as_mut().unwrap();
            }
        }
        dummy.next
    }
}
