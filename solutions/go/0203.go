package main

// Definition for singly-linked list.
// type ListNode struct {
// 	Val  int
// 	Next *ListNode
// }

// 203. 移除链表元素
// 哑节点 + 单次扫描：在 head 前挂一个哑节点，头节点就和普通节点一样处理，
// 不用单独写 "连续删掉开头若干个" 的分支。
// cur 始终指向已确认保留的最后一个节点：cur.Next 要删就跳过它（cur 不动，
// 因为新的 cur.Next 也可能要删），否则 cur 前进一步。
// 时间 O(n)，空间 O(1)。
func removeElements(head *ListNode, val int) *ListNode {
	dummy := &ListNode{Next: head}
	cur := dummy
	for cur.Next != nil {
		if cur.Next.Val == val {
			cur.Next = cur.Next.Next
		} else {
			cur = cur.Next
		}
	}
	return dummy.Next
}
