# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root == None:
            return 0
        
        stack = [[root, 1]]
        maxlength = 1;
        length = 1;
        
        while(len(stack) != 0):
            (node, length) = stack.pop(len(stack)-1);
            if(node.right != None):
                stack.append([node.right, length+1])
            if(node.left != None):
                stack.append([node.left, length+1])
            maxlength = max(maxlength, length)

        return maxlength

