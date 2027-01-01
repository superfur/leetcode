import random
import sys
from typing import List, Optional


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val: int = 0, next: Optional["ListNode"] = None):
#         self.val = val
#         self.next = next

try:
    ListNode
except NameError:
    class ListNode:
        def __init__(self, val: int = 0, next: Optional["ListNode"] = None):
            self.val = val
            self.next = next


class Solution:
    def removeElements(self, head: Optional[ListNode], val: int) -> Optional[ListNode]:
        """
        203. 移除链表元素
        哑节点 + 单次扫描：在 head 前挂一个哑节点，头节点就和普通节点一样处理，
        不用单独写 "连续删掉开头若干个" 的分支。
        cur 始终指向已确认保留的最后一个节点：cur.next 要删就跳过它（cur 不动，
        因为新的 cur.next 也可能要删），否则 cur 前进一步。
        时间 O(n)，空间 O(1)。
        """
        dummy = ListNode(0, head)
        cur = dummy
        while cur.next:
            if cur.next.val == val:
                cur.next = cur.next.next
            else:
                cur = cur.next
        return dummy.next


def build(vals: List[int]) -> Optional[ListNode]:
    dummy = ListNode()
    tail = dummy
    for v in vals:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


def to_list(head: Optional[ListNode]) -> List[int]:
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


if __name__ == "__main__":
    test_cases = [
        ([1, 2, 6, 3, 4, 5, 6], 6, [1, 2, 3, 4, 5]),
        ([], 1, []),
        ([7, 7, 7, 7], 7, []),
        ([1, 2, 3], 4, [1, 2, 3]),
        ([1, 1, 2, 1], 1, [2]),  # 开头连续删除 + 末尾删除
        ([2, 1, 1], 1, [2]),
    ]
    solution = Solution()
    failed = 0
    for i, (vals, val, expected) in enumerate(test_cases, 1):
        result = to_list(solution.removeElements(build(vals), val))
        ok = result == expected
        failed += not ok
        print(f"测试用例 {i}: {'PASS' if ok else 'FAIL'} (head={vals}, val={val}, got={result}, expected={expected})")

    random.seed(203)
    # 极端规模：1 万个节点
    big = [random.randint(1, 3) for _ in range(10000)]
    ok = to_list(solution.removeElements(build(big), 2)) == [v for v in big if v != 2]
    failed += not ok
    print(f"测试用例 {len(test_cases) + 1}: {'PASS' if ok else 'FAIL'} (10000 个节点)")

    mismatches = 0
    for _ in range(1000):
        vals = [random.randint(1, 4) for _ in range(random.randint(0, 20))]
        val = random.randint(0, 5)
        if to_list(solution.removeElements(build(vals), val)) != [v for v in vals if v != val]:
            mismatches += 1
    failed += mismatches > 0
    print(f"测试用例 {len(test_cases) + 2}: {'PASS' if mismatches == 0 else 'FAIL'} (1000 组随机链表与列表过滤对拍，不一致 {mismatches} 个)")
    # LeetCode 的运行器也会执行这段自测，通过时不能调用 sys.exit，否则判题程序会被提前结束
    if failed:
        sys.exit(1)
