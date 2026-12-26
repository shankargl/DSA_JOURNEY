# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:
        index=-1
        def dfs(start,end,mp):
            nonlocal index
            if start>end or abs(index)>len(postorder):
                return None
            
            val=postorder[index]
            index=index-1
            tree=TreeNode(val)

            mid=mp[val]
            tree.right=dfs(mid+1,end,mp)
            tree.left=dfs(start,mid-1,mp)

            return tree


        mp={}
        for i in range(len(inorder)):
            mp[inorder[i]]=i


        return dfs(0,len(inorder)-1,mp)