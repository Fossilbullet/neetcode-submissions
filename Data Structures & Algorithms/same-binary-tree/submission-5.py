# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if(p == None and q == None):
            return True
        if((p and not q) or (q and not p)):
            return False

        stack1 = [p]
        stack2 = [q]

        while(len(stack1) != 0):
            node1 = stack1.pop(len(stack1)-1);
            node2 = stack2.pop(len(stack2)-1);
            if((node1.val != node2.val)):
                return False
            if((node1.right != None) and (node2.right != None)):
                stack1.append(node1.right)
                stack2.append(node2.right)
            if((node1.left != None) and (node2.left != None)):
                stack1.append(node1.left)
                stack2.append(node2.left)
            
            if(((node1.right != None) and (node2.right == None)) or ((node1.right == None) and (node2.right != None))):
                return False

            if(((node1.left != None) and (node2.left == None)) or ((node1.left == None) and (node2.left != None))):
                return False
    
        return True