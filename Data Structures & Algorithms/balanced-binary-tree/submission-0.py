# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def height(node: Optional[TreeNode]) -> int:
            if not node:
                return 0

            LH = height(node.left)
            if LH==-1:
                return -1
            RH = height(node.right)
            if RH==-1:
                return -1
            if abs(RH-LH)>1:
                return -1
            return 1 + max(LH,RH)

        return height(root)!=-1
            

        