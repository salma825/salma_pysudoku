class SudokuError(Exception):
    pass
class InvalidBoardFormatError(SudokuError):
    pass
class InvalidBoardError(SudokuError):
    def __init__(self, conflicts):
        self.conflict = conflicts
        super().__init__(f"invalid board with conflicts: {conflicts}")
        
        