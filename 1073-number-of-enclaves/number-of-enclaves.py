class Solution:
    def numEnclaves(self, grid: List[List[int]]) -> int:
        q=deque()
        m=len(grid)
        n=len(grid[0])

        vis=set()
        for i in range(m):
            for j in range(n):
                if i==0 or j==0 or i==m-1 or j==n-1:
                    if grid[i][j]==1:
                        vis.add((i,j))
                        q.append((i,j))
        while q:
            r,c=q.popleft()
            dire=[(0,1),(0,-1),(1,0),(-1,0)]
            for dr,dc in dire:
                nr=r+dr
                nc=c+dc
                if 0<=nr<m and 0<=nc<n and (nr,nc) not in vis and grid[nr][nc]==1:
                    vis.add((nr,nc))
                    q.append((nr,nc))

        count=0
        for k in range(m):
            for l in range(n):
                if grid[k][l]==1 and (k,l) not in vis:
                    count+=1
        return count