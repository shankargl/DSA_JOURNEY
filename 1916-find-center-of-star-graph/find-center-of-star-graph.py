class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        N=len(edges)
        graph = [[] for _ in range(N+2)]

        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)


        ans=0
        leng=0
        for i in range(N+2):
            if len(graph[i])>leng:
                ans=i
                leng=len(graph[i])


        return ans