class Solution:
    def closedIsland(self, grid: list[list[int]]) -> int:
        row=len(grid)
        col=len(grid[0])
        vis=set()

        def bfs(r,c):
            q=deque()
            q.append((r,c))
            vis.add((r,c))

            ans=True

            dir=[(0,1),(1,0),(-1,0),(0,-1)]
            while q:
                r,c=q.popleft()
                if r==0 or c==0 or r==row-1 or c==col-1:
                    ans=False
                for dr,dc in dir:
                    nr=dr+r
                    nc=dc+c
                    if (nr<0 or nc<0 or nr>=row or nc>=col):
                        continue

                    if grid[nr][nc]==1 or (nr,nc) in vis:
                        continue
                    
                    vis.add((nr,nc))
                    q.append((nr,nc))

            return ans

        res=0
        for r in range(row):
            for c in range(col):
                if grid[r][c]==0 and (r,c) not in vis:
                    res+=1 if bfs(r,c) else 0
        return res