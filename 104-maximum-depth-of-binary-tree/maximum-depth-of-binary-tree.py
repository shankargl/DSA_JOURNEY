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
                return 

            dfs(root.left,count+1)
            dfs(root.right,count+1)
            ans=max(ans,count)


        dfs(root,0)
        return ans+1