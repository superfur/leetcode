/**
 * Definition for singly-linked list.
 * public class ListNode {
 *     int val;
 *     ListNode next;
 *     ListNode() {}
 *     ListNode(int val) { this.val = val; }
 *     ListNode(int val, ListNode next) { this.val = val; this.next = next; }
 * }
 */
class Solution {
    /**
     * 203. 移除链表元素
     * 哑节点 + 单次扫描：在 head 前挂一个哑节点，头节点就和普通节点一样处理，
     * 不用单独写 "连续删掉开头若干个" 的分支。
     * cur 始终指向已确认保留的最后一个节点：cur.next 要删就跳过它（cur 不动，
     * 因为新的 cur.next 也可能要删），否则 cur 前进一步。
     * 时间 O(n)，空间 O(1)。
     */
    public ListNode removeElements(ListNode head, int val) {
        ListNode dummy = new ListNode(0, head);
        ListNode cur = dummy;
        while (cur.next != null) {
            if (cur.next.val == val) {
                cur.next = cur.next.next;
            } else {
                cur = cur.next;
            }
        }
        return dummy.next;
    }
}
