# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if root is None:
            return 0
        ans=0
        def dfs(root,count):
            nonlocal ans
            if root is None:
                ans=max(ans,count)
                return 

            dfs(root.left,count+1)
            dfs(root.right,count+1)


        dfs(root,0)
        return ans