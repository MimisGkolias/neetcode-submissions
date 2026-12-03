# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        def dfs(node, parent_val):
            if not node:
                return 0
            
            res = 0
            if node.val >= parent_val:
                res = 1

            res += dfs(node.left, max(node.val, parent_val)) + dfs(node.right, max(node.val, parent_val))
            return res
        return dfs(root, root.val)






















        
        def dfs(node, maxVal):
            res = 0 
            if not node:
                return 0

            if node.val >= maxVal:
                res = 1
                maxVal = max(maxVal, node.val)

            return res + dfs(node.right, maxVal) + dfs(node.left, maxVal)
        
        return dfs(root, root.val)
