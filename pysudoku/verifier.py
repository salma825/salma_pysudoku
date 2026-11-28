from dataclasses import dataclass,field
from .board import Board
@dataclass
class VerificationReport:
    status :str
    problems: list = field(default_factory=list)
class Verifier:
    def __init__(self, puzzle : Board, submission : Board):
        self.puzzle = puzzle
        self.submission = submission
    def verify(self):
        """check the submission and return a report.
           status is VALID SOLUTION (no problems), INCOMPLETE (only empty cells)
           or INVALID SOLUTION (a changed given or a duplicate).
        """
        def check_givens():
            """return a list of messages for changed given cells"""
            lst = []
            for r in range(9):
                for c in range(9):
                    if self.puzzle.get(r,c) != 0 and self.puzzle.get(r,c) != self.submission.get(r,c):
                        lst.append(f"Row {r+1}, Column {c+1}: value {self.submission.get(r,c)} overwrites the given number {self.puzzle.get(r,c)}.")
            return lst
        def check_empty():
            """return a list of messages for empty positions"""
            lst = []
            for r in range(9):
                for c in range(9):
                    if self.submission.get(r,c) == 0:
                        lst.append(f"Row {r+1}, Column {c+1}: cell is empty.")
            return lst
        def check_conflicts():
            """reurn a list od messsages if there is a repeated number in a row , column or box"""
            return self.submission.find_conflicts()
            
        givens = check_givens()
        empty = check_empty()
        conflicts = check_conflicts()
        problems = givens + empty + conflicts
        if problems == []:
            return VerificationReport(status="VALID SOLUTION", problems=[])
        elif  len(conflicts) == 0 and len(givens) == 0:
            return VerificationReport(status="INCOMPLETE", problems=problems)
        else:
            return VerificationReport(status="INVALID SOLUTION", problems=problems)
            
