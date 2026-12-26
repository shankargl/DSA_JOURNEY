# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deepestLeavesSum(self, root: TreeNode | None) -> int:
        deepest=[]
        def dfs(root,count):
            nonlocal deepest
            if root is None:
                return

            if root.left is None and root.right is None:
                deepest.append((root.val,count))
                return 

            dfs(root.left,count+1)
            dfs(root.right,count+1)

        dfs(root,0)

        maxi=max(deepest,key=lambda x: x[1])
        #print(maxi)
        ans=0
        for i,j in deepest:
            if j==maxi[1]:
                ans+=i

        return ans
