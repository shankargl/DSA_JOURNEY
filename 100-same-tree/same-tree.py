
from collections import deque

class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:

        if p is None and q is None:
            return True

        if p is None or q is None:
            return False

        que1 = deque([p])
        que2 = deque([q])

        while que1 and que2:
            M = len(que1)
            N = len(que2)

            if M != N:
                return False

            for i in range(N):
                val1 = que1.popleft()
                val2 = que2.popleft()

                if val1.val != val2.val:
                    return False

                if val1.left and val2.left:
                    que1.append(val1.left)
                    que2.append(val2.left)

                elif val1.left or val2.left:
                    return False

                if val1.right and val2.right:
                    que1.append(val1.right)
                    que2.append(val2.right)

                elif val1.right or val2.right:
                    return False

        return not que1 and not que2



