from .exceptions import *
from .board import Board
class Solver:
    def __init__(self, board:Board):
        """this the class constructor that takes a board and make a copy of it """
        self.original_board = board
        self.board = board.copy()
        self.empty_cells = self.board.empty_cells()
        self.calls = 0
        
    @staticmethod    
    def valid(board:Board,num:int, pos:tuple[int,int]):
        """return True if the number can go at a specific position without making conflict """
        r,c = pos
        for i in range(9):
            if board.get(r, i) == num and c != i:
                return False

        for i in range(9):
            if board.get(i, c) == num and r != i:
                return 
            
        box_x = c // 3
        box_y = r // 3
        for i in range(box_y*3, box_y*3 + 3):
            for j in range(box_x * 3, box_x*3 + 3):
                if board.get(i, j) == num and (i,j) != pos:
                    return False
        return True
        
    def solve(self):
        """solve the working copy by backtracking
           Return the solved Board, or None if there is no solution.
           Raise InvalidBoardError if the starting board has duplicates.
        """
        self.calls += 1
        conflict = self.board.find_conflicts()
        if conflict:
            raise InvalidBoardError(conflict)
        
        if self.empty_cells == []:
            return True
        else:
            row, col = self.empty_cells[0]

        for i in range(1,10):
            if self.valid(self.board, i, (row, col)):
                self.board.set(row, col, i)
                self.empty_cells.remove((row, col))
                if self.solve():
                    return self.board

                self.board.set(row, col, 0)
                self.empty_cells.insert(0,(row, col))
        return None
    def count_solutions(self, limit:int =2):
        """it runs the same backtracking search but instead of stopping at the first solution
           keeps searching and stops as soon as it has found limit solutions
           return the number of solution founded"""
        count = 0
        def inner_solve(board:Board, empty:list[tuple[int,int]]):
            nonlocal count
            if empty == []:
                count += 1
                return                                  
            else:
                row, col = empty[0]
            for i in range(1, 10):
                if self.valid(board, i, (row, col)):
                    board.set(row, col, i)
                    empty.remove((row, col))

                    inner_solve(board, empty)          

                    board.set(row, col, 0)         
                    empty.insert(0, (row, col))

                    if count >= limit:                 
                        return

        board = self.original_board.copy()                      
        empty = board.empty_cells()
        inner_solve(board, empty)

        return count
            

        
