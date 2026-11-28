from .exceptions import *
class Board():
    def __init__(self,grid:list[list[int]],givens: list[tuple[int, int]] | None = None):
        """class constructor which build a board from 9*9 grid"""
        self._grid = [r[:] for r in grid]
        if givens is not None:
            self._givens = givens
        else:
            self._givens = [(r,c) for r in range(9) for c in range (9) if self._grid[r][c] != 0 ]
    @classmethod
    def from_file(cls,path:str):
        """read a puzzle file and then pass it to from_string which 
           checks for thr board format then return it as a board."""
        with open(path, 'r') as f:
            data = f.read()
        return cls.from_string(data)
  
    @classmethod
    def from_string(cls,text:str):
        """clean and parse board text; raise InvalidBoardFormatError if there is a abnormal character or if it is not 9 rows of 9 cells."""
        data =text.splitlines()
        data[:] = [i.strip().replace(' ', '').replace("+", "").replace("|", "").replace(".", "0").replace("-", "") for i in data]
        data[:] = [i for i in data if i != '' and not i.startswith('#')]
        for r in range(len(data)):
            for ch in data[r]:
                if ch not in "0123456789":
                    raise InvalidBoardFormatError(f"Row {r+1} contains invalid character '{ch}'")
        data[:] = [[int(n) for n in i] for i in data]
        lens = [len(i) for i in data]
        if len(data) == 9 and lens.count(9) == 9:
            return cls(data)
        else:
            if len(data) != 9:
                raise InvalidBoardFormatError(f'Expected 9 rows, found {len(data)}')
            if lens.count(9) != 9:
                errors = []
                massge = ""
                for i in range(len(lens)) :
                    if lens[i] != 9:
                        errors.append([i, lens[i]])
                for i in errors:
                    if i != errors[-1]:
                        massge += f"Row {i[0] +1} has {i[1]} cells, expected 9 \n"
                    else :
                        massge += f"Row {i[0] +1} has {i[1]} cells, expected 9"
                raise InvalidBoardFormatError(massge)   
    def get(self ,r:int, c:int):
        """return the value at specific position in the grid"""
        return self._grid[r][c]
    def set(self, r:int, c:int, value:int):
        """set the value of a specific position in the grid"""
        self._grid[r][c] = value
    def is_given(self, r:int, c:int):
        """return True if the cell was non-zero in the original puzzle."""
        return (r,c) in self._givens
    def empty_cells(self):
        """return he empty cells in the board"""
        return [(r,c) for r in range(9) for c in range (9) if self._grid[r][c] == 0 ]
    def find_conflicts(self):
        """return list of messages for repeated number in the row, repeated numbers in the 
            colums and repeated number in the box 
            if there is no any it return an empty list """
        conflict = False
        rowmsg = []
        colmsg = []
        boxmsg= []
        all_pos= [(r,c) for r in range(9) for c in range (9)]
        box_mapping = {(0,0):1, (0,1):2, (0,2):3, (1,0):4, (1,1):5, (1,2):6, (2,0):7, (2,1):8, (2,2):9}
        for instance in all_pos:
            r , c = instance 
            rowocc = []
            num = self._grid[r][c]
            
            for i in range(9):
                if self._grid[r][i] == num and num!= 0  :
                    rowocc.append(i+1)
            if len(rowocc) > 1:
                rowmsg.append(f'Row {r+1}: number {num} appears in columns {" and ".join(str(i) for i in rowocc)}.')
                conflict = True
            colocc = []
            for j in range(9):
                if self._grid[j][c] == num and num!= 0:
                    colocc.append(j+1)
            if len(colocc) > 1:
                colmsg.append(f'Column {c+1}: number {num} appears in rows {" and ".join(str(i) for i in colocc)}.')
                conflict = True
            box_x = c // 3
            box_y = r // 3
            boxocc = []
            for i in range(box_y*3, box_y*3 + 3):
                for j in range(box_x * 3, box_x*3 + 3):
                    if self._grid[i][j] == num  and num != 0:
                        boxocc.append((i+1,j+1))
            if len(boxocc) > 1:
                boxmsg.append(f'Box {box_mapping.get((box_y, box_x))}: number {num} appears at {" and ".join(str(i) for i in boxocc)}.')
                conflict = True
        if conflict == True:
            return (list(dict.fromkeys(rowmsg)) + list(dict.fromkeys(colmsg)) + list(dict.fromkeys(boxmsg)))
        return []
    
    def copy(self):
        """create a new board from the original so outer classes do not modify the original one """
        new_board = Board(self._grid,self._givens)     
        return new_board
        
        
    def __str__(self):
        """print the board in a readable form"""
        line= []
        for i in range(9):
            if i % 3 == 0 and i != 0:
                line.append("------+-------+------")
            row = []
            for j in range(9):
                if j % 3 == 0 and j != 0:
                     row.append("|")
                row.append(str(self._grid[i][j]))
            line.append(" ".join(row))
        return "\n".join(line)
            
                
                

