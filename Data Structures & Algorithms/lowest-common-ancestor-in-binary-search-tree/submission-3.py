# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        """
        The Solution to this problem was since it's a Binary Search Tree we know that the left is smaller than the right so we just need to find the point where the check below doesn't hold anymore.
        """
        curr = root

        while curr:
            if p.val < curr.val and q.val < curr.val:
                curr = curr.left
                continue
            if p.val > curr.val and q.val > curr.val:
                curr = curr.right
                continue
            break

        return curr