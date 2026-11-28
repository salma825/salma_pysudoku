import unittest
from pysudoku.board import Board
from pysudoku.exceptions import InvalidBoardFormatError

test_board= [[5,3,0,0,7,0,0,0,0],
               [6,0,0,1,9,5,0,0,0],
               [0,9,8,0,0,0,0,6,0],
               [8,0,0,0,6,0,0,0,3],
               [4,0,0,8,0,3,0,0,1],
               [7,0,0,0,2,0,0,0,6],
               [0,6,0,0,0,0,2,8,0],
               [0,0,0,4,1,9,0,0,5],
               [0,0,0,0,8,0,0,7,9]]

def grid_of(board):
    """return the board as list of list as the booard is protecred"""
    return [[board.get(r, c) for c in range(9)] for r in range(9)]
def read_text(name):
    """return the text of a file"""
    with open("tests/data/" + name) as f:
        return f.read()

class TestParsing(unittest.TestCase):
    def test_2(self):
        """case 2:The same board written compactly, with dots, must parse to the same grid"""
        compact = Board.from_file("tests/data/puzzle_compact.txt")
        spaced =Board.from_file("tests/data/puzzle_spaced.txt")
        
        self.assertEqual(grid_of(compact), grid_of(spaced))
        self.assertEqual(grid_of(compact),test_board)

    def test_6(self):
        """case 6: a file with 8 rows"""
        with self.assertRaises(InvalidBoardFormatError):
            Board.from_file("tests/data/eight_rows.txt")

    def test_7(self):
        """case 7: a row that contain letter x"""
        with self.assertRaises(InvalidBoardFormatError):
            Board.from_file("tests/data/bad_character.txt")
            
    def test_extra1(self):
        """ test for two digit numbers """
        
        rows = read_text("puzzle_compact.txt").splitlines()
        rows[0] = "10........"
        
        with self.assertRaises(InvalidBoardFormatError):
            Board.from_string("\n".join(rows))

class TestValidation(unittest.TestCase):
    def test_5(self):
        """case 5: the extra 5 at row 1, column 4 clashes in row 1 and box 2 ,an invalid starting board stops before solving"""
        conflicts = Board.from_file("tests/data/conflict_extra5.txt").find_conflicts()
        self.assertTrue(any("Row 1" in msg for msg in conflicts), conflicts)
        self.assertTrue(any("Box 2" in msg for msg in conflicts), conflicts)

    def test_extra2(self):
        """test is_givin and empty cells """
        board = Board.from_file("tests/data/puzzle_spaced.txt")
        self.assertTrue(board.is_given(0, 0))
        self.assertFalse(board.is_given(0, 2))
        
        self.assertEqual(len(board.empty_cells()), 51)

    def test_extra3(self):
        """test the copy do not change the original"""
        board = Board.from_file("tests/data/puzzle_spaced.txt")
        
        clone = board.copy()
        clone.set(0, 2, 4)
        self.assertEqual(board.get(0, 2), 0)

if __name__ == "__main__":
    unittest.main()