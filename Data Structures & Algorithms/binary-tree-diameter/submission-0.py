# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.diameter = 0

        def height(node: Optional[TreeNode]) -> int:
            if not node:
                return 0

            # 1. Recursively compute the height of left and right subtrees
            left_h = height(node.left)
            right_h = height(node.right)

            # 2. Update the global longest path passing through this node
            self.diameter = max(self.diameter, left_h + right_h)

            # 3. Return the height of this subtree to its parent
            return 1 + max(left_h, right_h)

        height(root)
        return self.diameter