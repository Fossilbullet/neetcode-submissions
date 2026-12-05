class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rowHashmap = defaultdict(set)
        colHashmap = defaultdict(set)
        gridHashmap = defaultdict(set)

        for row in range(len(board)):
            for col in range(len(board[0])):
                value = board[row][col]
                gridnum = (row//3 * 3) + col // 3
                print(row, col, gridnum)
                if (value in rowHashmap[row]) or (value in colHashmap[col]) or (value in gridHashmap[gridnum]):
                    return False
                else:
                    if value != '.':
                        rowHashmap[row].add(value)
                        colHashmap[col].add(value)
                        gridHashmap[gridnum].add(value)
        
        return True



        