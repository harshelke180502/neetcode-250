class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:

        rows,cols=len(grid),len(grid[0])
        visited=set()
        q=deque()

        def addRow(r,c):
            if r<0 or r>=rows or c<0 or c>=cols or (r,c) in visited or grid[r][c]==-1:
                return 
            visited.add((r,c))
            q.append([r,c])


        for r in range(rows):
            for c in range(cols):
                if grid[r][c]==0:
                    q.append([r,c])
                    visited.add((r,c))

        dist=0
        while q:
            length=len(q)
            for i in range(len(q)):
                row,col=q.popleft()
                grid[row][col]=dist
                addRow(row+1,col)
                addRow(row-1,col)
                addRow(row,col+1)
                addRow(row,col-1)
            dist+=1







        # directions=[[1,0],[-1,0],[0,1],[0,-1]]
        # rows=len(grid)
        # cols=len(grid[0])
        # INF=2 ** 31 - 1
        # visited=set()

        # def dfs(r,c):
        #     if r<0 or r>=rows or c<0 or c>=cols or grid[r][c]==-1 or (r,c) in visited:
        #         return INF
            
        #     if grid[r][c]==0:
        #         return 0
            
        #     visited.add((r,c))
        #     res=INF
        #     for dr, dc in directions:
        #         res=min(res,1+dfs(r+dr,c+dc))
            
        #     visited.remove((r,c))

        #     return res
            
        # for r in range(rows):
        #     for c in range(cols):
        #         if grid[r][c]==INF:
        #             grid[r][c]=dfs(r,c)
        