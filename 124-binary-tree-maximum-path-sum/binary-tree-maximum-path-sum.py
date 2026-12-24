# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        def bfs(root):
            nonlocal maxi
            if root is None:
                return 0

            l_max=max(0,bfs(root.left))
            r_max=max(0,bfs(root.right))

            maxi=max(maxi,l_max+r_max+root.val)

            return root.val+max(l_max,r_max)

        maxi=float('-inf')
        bfs(root)

        return maxi