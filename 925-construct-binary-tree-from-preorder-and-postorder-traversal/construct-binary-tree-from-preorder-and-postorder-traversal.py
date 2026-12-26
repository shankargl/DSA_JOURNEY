class Solution:
    def constructFromPrePost(self, preorder, postorder):

        index = 0
        mp = {val: i for i, val in enumerate(postorder)}

        def dfs(start, end):
            nonlocal index
            if start > end:
                return None

            val = preorder[index]
            index += 1
            root = TreeNode(val)

            if start == end:
                return root
            
            mid = mp[preorder[index]]

            root.left = dfs(start, mid)

            root.right = dfs(mid + 1, end - 1)

            return root

        return dfs(0, len(postorder) - 1)
