# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.result = 0
    
        def dfs(curr):
            if curr == None:
                return 0

            if(self.result < (dfs(curr.left) + dfs(curr.right))):
                self.result = dfs(curr.left) + dfs(curr.right)
            
            return 1 + max(dfs(curr.left), dfs(curr.right))
        
        dfs(root)
        return self.result
