# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> list[list[int]]:
        if root is None:
            return []

        count = []
        def dfs(root,cur,sumi):
            nonlocal count

            if root is None:
                return 

            cur.append(root.val)
            sumi+=root.val

            if root.left is None and root.right is None:
                ans= sumi==targetSum
                if ans==True:
                    count.append(cur.copy())
                sumi-=root.val
            left = dfs(root.left,cur,sumi)

            right = dfs(root.right,cur,sumi)

            sumi -= root.val
            if cur:
                cur.pop()

        dfs(root,[],0)

        return count