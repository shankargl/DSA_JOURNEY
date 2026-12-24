
from collections import deque

class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:

        if root is None:
            return []

        q = deque([root])

        level = 0
        res = []

        while q:
            N = len(q)
            ans = []

            for _ in range(N):
                node = q.popleft()
                ans.append(node.val)

                if node.left:
                    q.append(node.left)

                if node.right:
                    q.append(node.right)

            if level % 2 == 0:
                res.append(ans)
            else:
                res.append(ans[::-1])

            level += 1

        return res

        