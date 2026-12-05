# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if(not root and not subRoot):
            return True
        if(not root or not subRoot):
            return False;

        stack = [root]
        while(len(stack) > 0):
            node = stack.pop(len(stack)-1)
            root = node;
            if(node.right != None):
                stack.append(node.right)
            if(node.left != None):
                stack.append(node.left)
            
            if(root.val == subRoot.val):
                if(self.isSameTree(root, subRoot)):
                    return True;
        
        return False
        
        
        
        
    
    def isSameTree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if(not root and not subRoot):
            return True
        if(not root or not subRoot):
            return False;
        
        if(root.val != subRoot.val):
            return False;
        
        if(not self.isSameTree(root.left, subRoot.left) or not self.isSameTree(root.right, subRoot.right)):
            return False;
        
        return True;