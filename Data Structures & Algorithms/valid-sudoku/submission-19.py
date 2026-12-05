class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rowhash = defaultdict(list)
        colhash = defaultdict(list)
        gridhash = defaultdict(list)

        for i in range(0, len(board)):
            for j in range(0, len(board)):
                if(board[i][j] == "."):
                    continue
                if(board[i][j] in rowhash[i]):
                    return False
                else:
                    rowhash[i].append(board[i][j])
                
                if(board[i][j] in colhash[j]):
                    return False
                else:
                    colhash[j].append(board[i][j])

                if(board[i][j] in gridhash[(int(i/3)*3) + int(j/3)]):
                    return False
                else:
                    gridhash[(int(i/3)*3) + int(j/3)].append(board[i][j])
        
        return True
        
