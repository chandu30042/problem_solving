class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        def solve(i,j):
            if i<0 or j<0 or i>=len(grid) or j>= len(grid[0]) or grid[i][j]=='0' or grid[i][j]=='2':
                return 
            grid[i][j]='2'
            solve(i+1,j)
            solve(i,j+1)
            solve(i,j-1)
            solve(i-1,j)
        c=0 
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]=='1':
                    c+=1
                solve(i,j)
        return c
