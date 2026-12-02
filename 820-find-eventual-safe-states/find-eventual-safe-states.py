class Solution:
    def eventualSafeNodes(self, graph: list[list[int]]) -> list[int]:
        N=len(graph)
        adj=[[] for _ in range(N)]
        indgree=[0]*N
        for i in range(N):
            for edge in graph[i]:
                adj[edge].append(i)
                indgree[i]+=1


        q=deque()
        for i in range(N):
            if indgree[i]==0:
                q.append(i)


        ans=[]
        while q:
            node=q.popleft()
            ans.append(node)
            for nei in adj[node]:
                indgree[nei]-=1
                if indgree[nei]==0:
                    q.append(nei)


        return sorted(ans)
