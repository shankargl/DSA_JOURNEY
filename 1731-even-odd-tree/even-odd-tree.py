# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isEvenOddTree(self, root: TreeNode | None) -> bool:
        q=deque([root])
        level=0
        while q:
            N=len(q)
            arr=[]
            for _ in range(N):
                node=q.popleft()
                if level%2==1:
                    if node.val%2!=0:
                        return False
                    if arr:
                        if arr[-1]<=node.val:
                            return False

                    arr.append(node.val)

                else:
                    if node.val%2==0:
                        return False
                    if arr:
                        if arr[-1]>=node.val:
                            return False
                    arr.append(node.val)

                if node.left:
                    q.append(node.left)
                
                if node.right:
                    q.append(node.right)

            level+=1

           
        return True