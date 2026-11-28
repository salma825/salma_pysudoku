import time
import unittest
from pysudoku.board import Board
from pysudoku.exceptions import InvalidBoardError
from pysudoku.solver import Solver

def grid_of(board):
    return [[board.get(r, c) for c in range(9)] for r in range(9)]
class TestSolver(unittest.TestCase):
    def test_1(self):
        """case 1: the parser reads from a file and the solver return a puzzle not None and count solution return 1  
        which refers to UNIQUE SOLUTION at the cli"""
        puzzle = Board.from_file( "tests/data/puzzle_spaced.txt") # the parser work
        self.assertEqual(Solver(puzzle).count_solutions(), 1) # find one solution to the board
        solved = Solver(puzzle).solve()
        
        self.assertIsNotNone(solved) # the solver dont return none it actually return a board
        expected = Board.from_file("tests/data/solution.txt")
        
        self.assertEqual(grid_of(solved), grid_of(expected))    # compaing it with the aqual solution 

    def test_3(self):
        """case 3: removing 5 and 3 from the original puzzle make count solution return 2 """
        board = Board.from_file("tests/data/multiple_solutions.txt")
        self.assertEqual(Solver(board).count_solutions(),2)
    def test_4(self):
        """case 4: board is valid but NO SOLUTION (row 1 needs a 9 that column 9 already has)"""
        
        board = Board.from_file("tests/data/no_solution.txt")
        
        self.assertEqual(board.find_conflicts(), [])
        self.assertEqual(Solver(board).count_solutions(), 0)
        
        self.assertIsNone(Solver(board).solve())

    def test_extra_oncase5(self): 
        """case 5 extra : to make sure that the solver dont work on invalid board"""
        board = Board.from_file("tests/data/conflict_extra5.txt")
        with self.assertRaises(InvalidBoardError):
            Solver(board).solve()
    def test_8(self):
        """case 8: an empty board gives 2 which is multiple solution and do this fastly"""
        board = Board.from_file("tests/data/empty_board.txt")
        start= time.perf_counter()
        
        count =Solver(board).count_solutions(limit=2)
        
        elapsed = time.perf_counter() -start
        self.assertEqual(count, 2)
        
        self.assertLess(elapsed, 1.0)

    def test_13(self):
        """case 13: the solver dont change the original board and still have its empty cells"""
        board = Board.from_file("tests/data/puzzle_spaced.txt")
        before = grid_of(board)
        
        Solver(board).solve()
        self.assertEqual(grid_of(board), before)
        self.assertEqual(len(board.empty_cells()), 51)

    def test_extra(self):
        """test that count_solutions doesnt change the original"""
        board = Board.from_file("tests/data/multiple_solutions.txt")
        before =grid_of(board)
        
        Solver(board).count_solutions()
        self.assertEqual(grid_of(board), before)

if __name__ == "__main__":
    unittest.main()
