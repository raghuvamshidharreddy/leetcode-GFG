class Solution:
    def gameOfLife(self, board: list[list[int]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        from copy import deepcopy
        def isSafe(i,j):
            if i>=0 and j>=0 and i<len(board) and j<len(board[0]):
                return True
            else:
                return False
        def checker(r,c):
            nlc=0
            for i,j in directions:
                if isSafe(r+i,c+j) and dc[r+i][c+j]==1:
                    nlc+=1
            if dc[r][c]==1 and nlc<2:
                board[r][c]=0
            elif dc[r][c]==1 and (nlc==2 or nlc==3):
                board[r][c]=1
            elif board[r][c]==1 and nlc>3:
                board[r][c]=0
            elif board[r][c]==0 and nlc==3:
                board[r][c]=1
        directions=[(0,1),(0,-1),(-1,0),(1,0),(-1,-1),(1,-1),(1,1),(-1,1)]
        dc=deepcopy(board)
        for r in range(len(board)):
            for c in range(len(board[0])):
                checker(r,c)
        return board
        
        