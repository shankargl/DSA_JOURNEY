class Solution:
    def swimInWater(self, grid: list[list[int]]) -> int:

        def helper(grid,time):
            n=len(grid)

            vis=[[False]*n for _ in range(n)]
            q=deque([[0,0]])
            vis[0][0]=True
            while q:
                row,col=q.popleft()
                if row==n-1 and col==n-1:
                    return True
                dist=((0, 1), (1, 0), (0, -1), (-1, 0))
                for dr,dc in dist:
                    nr=dr+row
                    nc=dc+col

                    if 0<=nr<n and 0<=nc<n and not vis[nr][nc] and grid[nr][nc]<=time:
                        vis[nr][nc]=True
                        q.append([nr,nc])


            return False

        n=len(grid)
        time=max(grid[0][0],grid[n-1][n-1])

        while not helper(grid,time):
            time+=1

        return time