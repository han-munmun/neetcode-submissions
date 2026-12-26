# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        if not root and not subRoot:
            return True

        if not root or not subRoot:
            return False

        if self.isSameTree(root, subRoot):
            return True

        left_side = self.isSubtree(root.left, subRoot)
        right_side = self.isSubtree(root.right, subRoot)

        return left_side or right_side


    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
            if not p and not q:
                return True

            if not p or not q:
                return False

            if p.val != q.val:
                return False

            left_side = self.isSameTree(p.left, q.left)
            right_side = self.isSameTree(p.right, q.right)

            return left_side and right_side
        