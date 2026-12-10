# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:

        """
        we know that for a BFS travesal we need a deque and keep popping values and appending new nodes so that's basically what i did, just a BFS with arrays.
        """

        if not root:
            return []
        
        res = []   
        queue = deque([root])

        while queue:
            level_size = len(queue)
            level_vals = []

            for _ in range(level_size):
                x = queue.popleft()
                level_vals.append(x.val)
                if x.left:
                    queue.append(x.left)
                if x.right:
                    queue.append(x.right)
            res.append(level_vals)
        return res



    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:

        """
        okey i just used the solution to the 'list[list[int]]' problem of having a list of every level and it worked
        """

        l = self.levelOrder(root)
        res = []
        for x in l:
            res.append(x[len(x)-1])
        return res