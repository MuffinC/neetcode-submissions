# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int, cur: int = 0) -> bool:
        if not root:
            return False
        cur+=root.val
        if not root.left and not root.right:
            return cur==targetSum
        return self.hasPathSum(root.left, targetSum, cur) or self.hasPathSum(root.right, targetSum, cur)


        
        
        