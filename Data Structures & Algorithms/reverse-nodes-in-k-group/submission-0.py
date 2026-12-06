from typing import Optional

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        group_prev = dummy

        while True:
            # 1. Check if there are at least k nodes left
            kth = self.get_kth(group_prev, k)
            if not kth:
                break

            group_next = kth.next

            # 2. Reverse the k nodes in the current group
            # prev starts at group_next so the old head (new tail) links directly to the next group
            prev, curr = group_next, group_prev.next
            while curr != group_next:
                curr.next, prev, curr = prev, curr, curr.next

            # 3. Reconnect the reversed group back into the main list
            # old_group_start is currently group_prev.next (now the tail of this reversed group)
            old_group_start = group_prev.next
            group_prev.next = kth
            group_prev = old_group_start

        return dummy.next

    def get_kth(self, curr: Optional[ListNode], k: int) -> Optional[ListNode]:
        while curr and k > 0:
            curr = curr.next
            k -= 1
        return curr