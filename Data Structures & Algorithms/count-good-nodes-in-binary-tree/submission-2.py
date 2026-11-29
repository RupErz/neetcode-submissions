# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        # Good node: Biggest value so far on the way down
        def dfs(cur, highest):
            if not cur:
                return 0
            if cur.val >= highest: # Then its a good node
                return 1 + dfs(cur.left, cur.val) + dfs(cur.right, cur.val)
            else:
                return dfs(cur.left, highest) + dfs(cur.right, highest)
        
        return dfs(root, float("-inf"))
            