from .exceptions import *

class SolverMrv:
    def __init__(self, board):
        self.original_board = board          
        self.board = board.copy()            
        self.empty_cells = self.board.empty_cells()
        self.calls = 0

    @staticmethod
    def valid(board, num, pos):
        """True if num can go at pos without clashing in its row, column or box."""
        r, c = pos
        for i in range(9):
            if board.get(r, i) == num and c != i:
                return False

        for i in range(9):
            if board.get(i, c) == num and r != i:
                return False

        box_x = c // 3
        box_y = r // 3
        for i in range(box_y * 3, box_y * 3 + 3):
            for j in range(box_x * 3, box_x * 3 + 3):
                if board.get(i, j) == num and (i, j) != pos:
                    return False
        return True

    def available_nums(self, board, pos):
        """Digits that are legal at pos (row, column and box checked by valid)."""
        return [n for n in range(1, 10) if self.valid(board, n, pos)]

    def ranking_empty_cells(self, board, empty):
        """Return [(priority, (row, col)), ...] sorted by priority.
        priority = number of legal digits, so the most constrained cell is first."""
        ranked = []
        for (r, c) in empty:
            ranked.append((len(self.available_nums(board, (r, c))), (r, c)))
        ranked.sort()
        return ranked
    
    def solve(self):
        """Return the solved Board or None if there is no solution.
        Raises InvalidBoardError if the starting board has duplicates."""
        conflict = self.board.find_conflicts()
        if conflict:
            raise InvalidBoardError(conflict)

        def search():
            self.calls += 1
            if not self.empty_cells:
                return True
            ranked = self.ranking_empty_cells(self.board, self.empty_cells)
            priority, (row, col) = ranked[0]
            if priority == 0:
                return False
            for n in self.available_nums(self.board, (row, col)):
                self.board.set(row, col, n)
                self.empty_cells.remove((row, col))

                if search():
                    return True

                self.board.set(row, col, 0)             
                self.empty_cells.append((row, col))
            return False
        return self.board if search() else None

    def count_solutions(self, limit=2):
        """Count solutions, stopping as soon as `limit` have been found."""
        count = 0

        def inner_solve(board, empty):
            nonlocal count
            if not empty:
                count += 1
                return None
            ranked = self.ranking_empty_cells(board, empty)
            priority, (row, col) = ranked[0]
            if priority == 0:
                return None
            for n in self.available_nums(board, (row, col)):
                board.set(row, col, n)
                empty.remove((row, col))
                inner_solve(board, empty)
                board.set(row, col, 0)
                empty.append((row, col))
                if count >= limit:                  
                    return None

        board = self.original_board.copy()
        empty = board.empty_cells()
        inner_solve(board, empty)
        return count