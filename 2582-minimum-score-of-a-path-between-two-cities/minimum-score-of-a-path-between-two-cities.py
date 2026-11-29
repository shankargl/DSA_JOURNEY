class Solution:
    def minScore(self, n: int, roads: list[list[int]]) -> int:
        adj=defaultdict(list)
        res=float('inf')
        for i,j,k in roads:
            adj[i].append((j,k))
            adj[j].append((i,k))

        q=deque()
        q.append(1)
        vis=set()
        vis.add(1)
        while q:
            path=q.popleft()

            for nei,dist in adj[path]:
                res=min(res,dist)
                if nei not in vis:
                    vis.add(path)
                    q.append(nei)

        return res