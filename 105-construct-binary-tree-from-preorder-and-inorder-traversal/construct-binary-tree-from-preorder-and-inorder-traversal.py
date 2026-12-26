class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:

        def dfs(preorder, pstart, pend, inorder, istart, iend, mp):
            if pstart > pend or istart > iend:
                return None

            tree = TreeNode(preorder[pstart])
            mid = mp[preorder[pstart]]

            left = mid - istart

            tree.left = dfs(preorder, pstart+1, pstart+left,
                            inorder, istart, mid-1, mp)

            tree.right = dfs(preorder, pstart+left+1, pend,
                             inorder, mid+1, iend, mp)

            return tree

        mp = {}
        for i in range(len(inorder)):
            mp[inorder[i]] = i

        tree = dfs(preorder, 0, len(preorder)-1,
                   inorder, 0, len(inorder)-1, mp)

        return tree

    
        
