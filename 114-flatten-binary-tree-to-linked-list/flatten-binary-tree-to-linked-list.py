# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def flatten(self, root: TreeNode | None) -> None:
        """
        Do not return anything, modify root in-place instead.
        """
        arr=[]
        def dfs(root):
            nonlocal arr
            if root is None:
                return 

            arr.append(root)
            dfs(root.left)
            dfs(root.right)

        dfs(root)
        temp=root
        for i in range(1,len(arr)):
            temp.right = arr[i]
            temp.left=None
            temp=temp.right

