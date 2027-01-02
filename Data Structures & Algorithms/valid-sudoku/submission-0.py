class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        

        #check rows
        for i in range(len(board)): 
            rows = []
            for j in range(len(board)): 
                if board[i][j] != ".":
                    rows.append(board[i][j])
            if len(rows)!=len(set(rows)): 
                return False
        
        #check columns 
        for j in range(len(board)): 
            cols = []
            for i in range(len(board)): 
                if board[i][j] != ".":
                    cols.append(board[i][j])
            if len(cols) != len(set(cols)): 
                return False
        
        #check each of the nine 3x3 sub-boxes. 
        for i in range(0, len(board), 3): 
            for j in range(0, len(board), 3): 
                #create numbers contained in 3x3 
                boardin3x3 = []
                for k in range(i, i+3):
                    for l in range(j, j+3): 
                        if board[k][l] != ".":
                            boardin3x3.append(board[k][l])
                print(boardin3x3)
                #check 3by3 contains no duplicate
                if len(boardin3x3) != len(set(boardin3x3)): 
                    return False

                
                #check if any number exist out of 1-9 range 
                validNumbers = set([k for k in range(1,10)])

                print(validNumbers)
                for num in boardin3x3: 
                    if int(num) not in validNumbers: 
                        print("yp")
                        return False

                

        
        return True

                




