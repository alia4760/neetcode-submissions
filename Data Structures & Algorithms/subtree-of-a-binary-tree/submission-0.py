# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool: 
        if not root or not subRoot:
            return False
        if self.isSameTree(root, subRoot):
            return True
        else:
      
            right = self.isSubtree(root.right, subRoot)
            left = self.isSubtree(root.left, subRoot)
        
        return any([right,left])


    def isSameTree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        if not root and not subRoot:
            return True 
        if not root or not subRoot or root.val != subRoot.val: 
            return False

        
        left = self.isSameTree(root.left,subRoot.left)
        right = self.isSameTree(root.right,subRoot.right)

        return all([left,right])
            
        