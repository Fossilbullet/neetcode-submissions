# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.retur = True

        if(root == None):
            return True
        
        def dfsheight(curr):
            if curr == None:
                return 0
            if(abs(dfsheight(curr.left) - dfsheight(curr.right)) > 1):
                self.retur = False
            return 1 + max(dfsheight(curr.left), dfsheight(curr.right))
        
        dfsheight(root)

        return self.retur