from typing import Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        stack = []
        curr = root

        while curr or stack:
            # 1. Drill all the way down the left spine to find the smallest unvisited node
            while curr:
                stack.append(curr)
                curr = curr.left

            # 2. Pop the next smallest node in sorted order
            curr = stack.pop()
            k -= 1
            if k == 0:
                return curr.val

            # 3. Step into its right subtree to repeat the left-spine drill
            curr = curr.right

        return -1