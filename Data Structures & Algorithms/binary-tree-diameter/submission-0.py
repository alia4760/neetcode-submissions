# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0 
        
        right_depth = self.max_depth(root.right)
        left_depth = self.max_depth(root.left)

        right_diameter = self.diameterOfBinaryTree(root.right)
        left_diameter = self.diameterOfBinaryTree(root.left)

        return max (right_depth+left_depth,right_diameter,left_diameter)
    
    def max_depth(self,root):
        #find depth
        if root == None:
            return 0
        
        return max(self.max_depth(root.right),self.max_depth(root.left))+1