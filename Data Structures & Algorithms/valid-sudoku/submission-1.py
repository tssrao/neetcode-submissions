class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        squares = [set() for _ in range(9)]


        for i in range(9):
            for j in range(9):

                curr_num = board[i][j]

                square_id = (i // 3) * 3 + (j // 3)

                if curr_num == ".":
                    continue

                if (curr_num in rows[i]
                    or curr_num in cols[j]
                    or curr_num in squares[square_id]):
                        return False
                
                else:
                    rows[i].add(curr_num)
                    cols[j].add(curr_num)
                    squares[square_id].add(curr_num)
        
        return True