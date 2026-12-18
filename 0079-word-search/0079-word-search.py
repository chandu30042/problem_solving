class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        def solve(i,j,k):
            if k>=len(word) or i<0 or j<0 or i>=len(board) or j>=len(board[0]) or board[i][j]!=str(word[k]) :
                return 
            if k==len(word)-1:
                return True
            t=board[i][j]
            board[i][j]="$"
            f=(
                solve(i+1,j,k+1) or
                solve(i,j+1,k+1) or
                solve(i,j-1,k+1) or
                solve(i-1,j,k+1))
            board[i][j]=t
            return f
        k=0
        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j]==str(word[0]):
                    if solve(i,j,k):
                        return True
        return False