# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        min_heap = []
        
        # 1. Push the head node of each non-empty list into the heap
        # Store tuple: (node.val, list_index, node) to avoid comparing ListNode objects directly
        for idx, node in enumerate(lists):
            if node:
                heapq.heappush(min_heap, (node.val, idx, node))
        
        # 2. Dummy node anchors the start of the merged list
        dummy = ListNode(0)
        current = dummy
        
        # 3. Extract the smallest node, attach it, and push its successor
        while min_heap:
            val, idx, smallest = heapq.heappop(min_heap)
            current.next = smallest
            current = current.next
            
            if smallest.next:
                heapq.heappush(min_heap, (smallest.next.val, idx, smallest.next))
                
        return dummy.next