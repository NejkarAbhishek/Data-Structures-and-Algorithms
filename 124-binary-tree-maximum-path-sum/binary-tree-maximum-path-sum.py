# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        res = [root.val]

        def maxPath(root):
            if not root:
                return 0
            
            left = max(0, maxPath(root.left))
            right = max(0, maxPath(root.right))

            res[0] = max(res[0], root.val + left + right)

            return root.val + max(left, right)
        
        maxPath(root)
        return res[0]