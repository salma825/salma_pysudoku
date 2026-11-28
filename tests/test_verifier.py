import unittest
from pysudoku.board import Board
from pysudoku.verifier import Verifier

def verify(submission_file):
    puzzle = Board.from_file("tests/data/puzzle_spaced.txt")
    submission = Board.from_file("tests/data/" + submission_file)
    return Verifier(puzzle, submission).verify()
class TestVerifier(unittest.TestCase):
    def test_9(self):
        """case 9: INVALID SOLUTION, the 4 problems shown in Mode"""
        report = verify("submission_sample.txt")
        self.assertEqual(report.status, "INVALID SOLUTION")
        self.assertEqual(len(report.problems), 4, report.problems)
    
        self.assertIn("Row 9, Column 1", report.problems[0])
        self.assertIn("empty", report.problems[0])
        
        self.assertIn("Row 2", report.problems[1])
        
        self.assertIn("Column 3", report.problems[2])
        self.assertIn("Box 1", report.problems[3])

    def test_10(self):
        """case 10: VALID SOLUTION, 0 problems"""
        report =verify("solution.txt")
        self.assertEqual(report.status, "VALID SOLUTION")
        
        self.assertEqual(report.problems,[])

    def test_11_one_empty_non_given_cell_is_incomplete(self):
        """case 11: the correct solution with one non-given cell set to 0"""
        report = verify("submission_incomplete.txt")
        
        self.assertEqual(report.status, "INCOMPLETE")
        self.assertEqual(len(report.problems), 1)

    def test_12_changed_given_is_invalid_and_reported_first(self):
        """case 12: the correct solution with row 1, column 1 changed from 5 to 3"""
        report = verify("submission_changed_given.txt")
        self.assertEqual(report.status, "INVALID SOLUTION")
        
        self.assertEqual(report.problems[0],"Row 1, Column 1: value 3 overwrites the given number 5.",)

if __name__ == "__main__":
    unittest.main()