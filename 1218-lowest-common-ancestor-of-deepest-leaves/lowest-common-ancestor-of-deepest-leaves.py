# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def lcaDeepestLeaves(self, root: TreeNode | None) -> TreeNode | None:
        if not root:
            return None
        q = deque()
        q.append(root)
        res =[]

        while q:
            level = []
            for i in range(len(q)):
                curr = q.popleft()
                if curr:
                    level.append(curr)
                    q.append(curr.left)
                    q.append(curr.right)
            if level:
                res.append(level)
        a = res[-1][0]
        b = res[-1][-1]

        def lca(root, p , q):
            if not root or root is p or root is q:
                return root

            left = lca(root.left, p, q)
            right = lca(root.right, p, q)

            if left and right:  
                return root
            return left or right
        
        return lca(root,a,b)