/**
 * 203. 移除链表元素
 * 哑节点 + 单次扫描：在 head 前挂一个哑节点，头节点就和普通节点一样处理，
 * 不用单独写 "连续删掉开头若干个" 的分支。
 * cur 始终指向已确认保留的最后一个节点：cur.next 要删就跳过它（cur 不动，
 * 因为新的 cur.next 也可能要删），否则 cur 前进一步。
 * 时间 O(n)，空间 O(1)。
 *
 * 注：ListNode 类型由 LeetCode 平台注入，本文件用 LNode 接口避免冲突。
 */

interface LNode { val: number; next: LNode | null }

function removeElements(head: LNode | null, val: number): LNode | null {
    const dummy: LNode = { val: 0, next: head };
    let cur: LNode = dummy;
    while (cur.next !== null) {
        if (cur.next.val === val) {
            cur.next = cur.next.next;
        } else {
            cur = cur.next;
        }
    }
    return dummy.next;
}

export default removeElements;
