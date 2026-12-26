# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if (p == None and q != None) or (q == None and p != None):
            return False
        elif (p != None and q != None):
            if (p.left == None) and (q.left == None) and (p.right == None) and (q.right == None):
                return p.val == q.val
        else:
            return True

        left_side = self.isSameTree(p.left, q.left)
        right_side = self.isSameTree(p.right, q.right)

        return left_side and right_side


# class Solution:
#     def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:

#         if not p and not q:
#             return True

#         if not p or not q:
#             return False

#         if p.val != q.val:
#             return False

#         left_side = self.isSameTree(p.left, q.left)
#         right_side = self.isSameTree(p.right, q.right)

#         return left_side and right_side
        