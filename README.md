# PySudoku

My Sudoku engine and solver, written in pure Python (3.10+, standard library only).
It reads a puzzle from a text file, checks that it follows the rules, solves it with a
backtracking algorithm that I wrote myself, tells me if the solution is unique, and checks
a player's answer cell by cell.

I did not use any third-party package. There is nothing to install.

## What the program does

| Command | What it does |
|---|---|
| `solve` | Validates the board, solves it, and says if it has 0, 1 or several solutions |
| `verify` | Compares a player's grid with the puzzle and lists every mistake |
| `solve_mrv` | Same as `solve`, but with a faster search (see below) |

Both `solve` and `solve_mrv` accept `--stats` to print the number of recursive calls and the time taken.

## How to run

Run everything from the project root (the folder that contains `pysudoku/`, `tests/` and `data/`).

```bash
python -m pysudoku solve --file data/puzzle.txt
python -m pysudoku solve_mrv --file data/puzzle.txt
python -m pysudoku verify --puzzle data/puzzle.txt --submission data/player_submission.txt
python -m pysudoku --help
```

### `solve`

```
[+] Loading puzzle from: data/puzzle.txt
[+] Validating board configuration... OK
[+] Running Sudoku solver...

=== SOLUTION FOUND ===
5 3 4 | 6 7 8 | 9 1 2
6 7 2 | 1 9 5 | 3 4 8
1 9 8 | 3 4 2 | 5 6 7
------+-------+------
8 5 9 | 7 6 1 | 4 2 3
4 2 6 | 8 5 3 | 7 9 1
7 1 3 | 9 2 4 | 8 5 6
------+-------+------
9 6 1 | 5 3 7 | 2 8 4
2 8 7 | 4 1 9 | 6 3 5
3 4 5 | 2 8 6 | 1 7 9

[+] Solution analysis: UNIQUE SOLUTION (exactly 1 solution exists).
```

The last line can be one of three results:

| Result | Meaning |
|---|---|
| `NO SOLUTION (the clues contradict each other).` | Nothing can be solved, so no grid is printed |
| `UNIQUE SOLUTION (exactly 1 solution exists).` | A proper Sudoku puzzle |
| `MULTIPLE SOLUTIONS (at least 2 solutions exist; one is shown above).` | The puzzle is ambiguous |

If the starting board repeats a digit, the program refuses to solve it and prints the conflicts:

```
[+] Validating board configuration... FAILED
[!] Row 1: number 5 appears in columns 1 and 4.
[!] Box 2: number 5 appears at (1, 4) and (2, 6).
```

Exit codes for `solve`: `0` solved, `1` invalid board or no solution, `2` file not found.

### `verify`

```
=== VERIFICATION RESULT ===
Status: INVALID SOLUTION
Problems found (4):
- Row 9, Column 1: cell is empty.
- Row 2: number 8 appears in columns 3 and 9.
- Column 3: number 8 appears in rows 2 and 3.
- Box 1: number 8 appears at (2, 3) and (3, 3).
```

Problems are always listed in the same order: changed givens, then empty cells, then duplicates.

| Status | When |
|---|---|
| `VALID SOLUTION` | No problems at all |
| `INCOMPLETE` | Only empty cells, no rule broken so far |
| `INVALID SOLUTION` | A given was changed, or a digit is repeated |

Rows and columns are 1-based in every message (players count from 1). Inside the code I use 0-based `(row, col)`.

## The `--stats` option

Add `--stats` to `solve` or `solve_mrv` to see how hard the solver worked:

```bash
python -m pysudoku solve --file data/puzzle.txt --stats
```

It prints two extra lines after the analysis:

```
[+] Recursive calls: 4209
[+] Time taken: 0.4446 s
```

- **Recursive calls:** how many times the search function called itself while solving. Fewer calls means the solver wasted less effort on wrong guesses.
- **Time taken:** the time of the solving step, measured with `time.perf_counter()`. The time depends on my computer, but the number of calls is always the same for the same board.
- The counter only counts the `solve()` search, not the extra run of `count_solutions()` that checks uniqueness.

## Difference between `solve` and `solve_mrv`

Both commands give the same answer in the same format. They only differ in **which empty cell the search fills next**.

| | `solve` | `solve_mrv` |
|---|---|---|
| Class | `Solver` in `solver.py` | `SolverMrv` in `solver_mrv.py` |
| Cell choice | The first empty cell, in reading order | The empty cell with the **fewest legal digits** (MRV = minimum remaining values) |
| Dead ends | Found only after several wrong guesses | Found immediately: a cell with 0 legal digits stops that branch |
| Speed | Slower, many wrong guesses | Much faster, very few wrong guesses |

Why MRV is faster: a cell with only one legal digit is forced, so filling it first costs nothing and
makes the other cells easier. A cell with no legal digit means the current branch is already wrong,
so the solver can go back at once instead of exploring further.

Results with `--stats` on the same boards:

| Board | `solve` calls | `solve_mrv` calls | `solve` time | `solve_mrv` time |
|---|---|---|---|---|
| `data/puzzle.txt` | 4209 | 52 | 3.5108 s | 0.0776 s |
| `data/hard.txt` | 4227 | 487 | 3.3834 s | 0.12 s |
| `data/multiple_solutions.txt` | 27214 | 54 | 21.4563 s | 0.0554 s|

On the sample puzzle `solve_mrv` makes about 80 times fewer recursive calls, and on the
multiple-solutions board about 500 times fewer.

## How the solver works

1. Find an empty cell. If there is none, the board is solved.
2. For each digit 1 to 9 that does not clash with its row, column or 3x3 box, place it and recurse.
3. If the recursion fails, set the cell back to `0` (backtrack) and try the next digit.
4. If no digit works, return failure to the caller.

The solver works on a **copy** of the board, so the original puzzle is never changed.

### How `count_solutions` stops early

`count_solutions(limit=2)` uses the same backtracking search, but when it reaches a full board
it does not stop. It adds 1 to a counter, goes back, undoes the last placement and keeps
searching for other solutions. After undoing each placement it checks if the counter reached
`limit`; if yes, it returns and the whole recursion unwinds without trying more digits.
Because the limit is 2, I never count every solution: finding a second one already proves the
puzzle is ambiguous. This is what keeps it fast, even for an empty board that has about
6.7 x 10^21 solutions. The result is `0` (no solution), `1` (unique) or `2` (multiple).

## Input file format

A puzzle or a submission is a text file with 9 rows of 9 cells.

- Empty cells are `0` or `.`
- Digits can be separated by spaces or not: `530070000` and `5 3 0 0 7 0 0 0 0` are the same row
- The characters `|`, `-` and `+` are ignored, and so are lines made only of them
- Blank lines and lines starting with `#` are ignored
- After cleaning there must be exactly 9 rows of 9 cells, otherwise `InvalidBoardFormatError` is raised, for example `Row 4 has 8 cells, expected 9`
- Any other character (a letter, `*`, ...) also raises `InvalidBoardFormatError`

These two files are the same board:

```
5 3 0 | 0 7 0 | 0 0 0          53..7....
6 0 0 | 1 9 5 | 0 0 0          6..195...
0 9 8 | 0 0 0 | 0 6 0          .98....6.
------+-------+------          8...6...3
8 0 0 | 0 6 0 | 0 0 3          4..8.3..1
4 0 0 | 8 0 3 | 0 0 1          7...2...6
7 0 0 | 0 2 0 | 0 0 6          .6....28.
------+-------+------          ...419..5
0 6 0 | 0 0 0 | 2 8 0          ....8..79
0 0 0 | 4 1 9 | 0 0 5
0 0 0 | 0 8 0 | 0 7 9
```

## Run the tests

```bash
python -m unittest discover -s tests -v
```

There are 18 tests: the 13 cases from the project brief and a few extra ones.
Each test board is in its own file under `tests/data/`.

## Project layout

```
pysudoku-project/
├── pysudoku/
│   ├── __init__.py
│   ├── __main__.py        # makes `python -m pysudoku` work
│   ├── board.py           # Board: parsing, validation, printing
│   ├── solver.py          # Solver: plain backtracking + count_solutions
│   ├── solver_mrv.py      # SolverMrv: backtracking with the MRV heuristic
│   ├── verifier.py        # Verifier + VerificationReport
│   ├── exceptions.py      # SudokuError and its subclasses
│   └── cli.py             # argparse subcommands and all console output
├── tests/
│   ├── test_board.py
│   ├── test_solver.py
│   ├── test_verifier.py
│   └── data/              # one file per test board
├── data/
│   ├── puzzle.txt                # the sample puzzle
│   ├── player_submission.txt     # sample submission with two mistakes
│   ├── multiple_solutions.txt    # board with more than one solution
│   ├── unsolvable.txt            # board with no solution
│   └── hard.txt                  # harder puzzle used for the speed table
└── README.md
```

## Classes

| Class | What it does |
|---|---|
| `Board` | Holds the 9x9 grid and the given cells. Parses files, finds conflicts, prints the grid with dividers |
| `Solver` | Plain backtracking. `solve()` and `count_solutions(limit=2)` |
| `SolverMrv` | Same methods as `Solver`, but picks the most constrained cell first |
| `Verifier` | Compares a submission with the puzzle and returns a `VerificationReport` |
| `VerificationReport` | A dataclass with `status` and `problems` |

Exceptions: `SudokuError` (base), `InvalidBoardFormatError` (bad file content) and
`InvalidBoardError` (duplicates in the starting board). A missing file stays Python's own
`FileNotFoundError` and is handled in `cli.py`, which is the only file that prints.

## Pure-Python rule

Only Python 3.10+ and its standard library are used (`argparse`, `time`, `dataclasses`,
`unittest`). No `numpy`, no `pytest`, and no Sudoku or constraint-solver package.
The grid is a `list[list[int]]` with `0` for an empty cell, and every check is a loop or a
set that I wrote myself.