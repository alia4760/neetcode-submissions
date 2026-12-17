# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if root is None:
            return True

        left = self.max_depth(root.left)
        right = self.max_depth(root.right)

        if left - right > 1 or left-right < -1: 
            return False
        else:
            left_b = self.isBalanced(root.left) 
            right_b = self.isBalanced(root.right) 
        
        return all([left_b,right_b])
        


    
    def max_depth(self,root):
        #find depth
        if root == None:
            return 0
        
        return max(self.max_depth(root.right),self.max_depth(root.left))+1
        