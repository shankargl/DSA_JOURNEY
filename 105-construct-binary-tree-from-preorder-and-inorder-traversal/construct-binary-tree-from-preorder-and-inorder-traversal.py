class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:

        index=0
        def dfs(start,end,mp):
            nonlocal index
            if start>end :
                return None
            
            val=preorder[index]
            index=index+1
            tree=TreeNode(val)

            mid=mp[val]
            tree.left=dfs(start,mid-1,mp)
            tree.right=dfs(mid+1,end,mp)

            return tree


        mp={}
        for i in range(len(inorder)):
            mp[inorder[i]]=i


        return dfs(0,len(inorder)-1,mp)

    
        
