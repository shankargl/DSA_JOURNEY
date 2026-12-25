# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def distanceK(self, root: TreeNode, target: TreeNode, k: int) -> List[int]:
        def upword(root,parent_node):
            q=deque([root])
            while q:
                N=len(q)
                for i in range(N):
                    node=q.popleft()
                    if node.left:
                        q.append(node.left)
                        parent_node[node.left]=node

                    if node.right:
                        q.append(node.right)
                        parent_node[node.right]=node

            return parent_node


        parent_node=upword(root,{})

        vis={target}
        dist=0
        q=deque([target])
        while q:
            
            if dist==k:
                break
            dist+=1
            N=len(q)
            for _ in range(N):
                node=q.popleft()

                if node.left and node.left not in vis:
                    q.append(node.left)
                    vis.add(node.left)

                if node.right and node.right not in vis:
                    q.append(node.right)
                    vis.add(node.right)

                if node in parent_node:
                    par=parent_node[node]
                    if par not in vis:
                        q.append(parent_node[node])
                        vis.add(parent_node[node])


        return [node.val for node in q]