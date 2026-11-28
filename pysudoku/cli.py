import argparse
import time
from .solver import Solver
from .solver_mrv import SolverMrv
from .board import Board
from .verifier import Verifier
#from .exceptions import InvalidBoardFormatError
def main():
    """parse the command line and run solve or verify or solve_mrv"""

    parser = argparse.ArgumentParser(prog="pysudoku",description="Salma Sudoku Solver")
    subparser = parser.add_subparsers(dest="command",help="commands")
    solve_parser = subparser.add_parser("solve",help="validate,solve and checkuniqness")
    solve_parser.add_argument("--file",required = True ,help="the puzzle file path")
    solve_parser.add_argument("--stats", action="store_true", help="print recursive calls and time taken")
    vrefier_parser = subparser.add_parser("verify",help="check player submission")
    vrefier_parser.add_argument("--submission",required = True ,help="the submission file path")
    vrefier_parser.add_argument("--puzzle",required = True ,help="the puzzle file path")
    
    solve_mrv_parser = subparser.add_parser("solve_mrv",help="validate,solve and checkuniqness")
    solve_mrv_parser.add_argument("--file",required = True ,help="the puzzle file path")
    solve_mrv_parser.add_argument("--stats", action="store_true", help="print recursive calls and time taken")

    args = parser.parse_args()

    solutions = {0: "NO SOLUTION (the clues contradict each other).", 1: "UNIQUE SOLUTION (exactly 1 solution exists).", 2: "MULTIPLE SOLUTIONS (at least 2 solutions exist; one is shown above)."}

    if args.command == "solve":
        try:
            obj = Board.from_file(args.file)
            print(f"[+] Loading puzzle from: {args.file}")
            if obj.find_conflicts() == []:
                print("[+] Validating board configuration... OK")
            else:
                print("[+] Validating board configuration... FAILED")
                for msg in obj.find_conflicts():
                    print(f"[!] {msg}")
                exit(1)
            print("[+] Running Sudoku solver... \n")
            solver = Solver(obj)
            count = solver.count_solutions()
            if count == 0:
                print(f"[+] {solutions[0]}")
                exit(1)
            else:
                start= time.perf_counter()
                solved = solver.solve()
                elapsed = time.perf_counter() -start
                print("=== SOLUTION FOUND ===")
                print(solved)
                print(f"\n[+] Solution analysis: {solutions[count]}")
                if args.stats:
                    print(f"[+] Recursive calls: {solver.calls}")
                    print(f"[+] Time taken: {elapsed:.4f} s")
        except FileNotFoundError:
            print(f"[!] File not found: {args.file}")
            exit(2)

    if args.command == "verify":
        print("=== VERIFICATION RESULT ===")
        vreifier_obj = Verifier(Board.from_file(args.puzzle), Board.from_file(args.submission))
        vref = vreifier_obj.verify()
        print(f"Status: {vref.status}")
        print(f'Problems found ({len(vref.problems)}):')
        for j in vref.problems :
            print(f"- {j}")
            
    if args.command == "solve_mrv":
        try:
            obj = Board.from_file(args.file)
            print(f"[+] Loading puzzle from: {args.file}")
            if obj.find_conflicts() == []:
                print("[+] Validating board configuration... OK")
            else:
                print("[+] Validating board configuration... FAILED")
                for msg in obj.find_conflicts():
                    print(f"[!] {msg}")
                exit(1)
            print("[+] Running Sudoku solver... \n")
            solver = SolverMrv(obj)
            count = solver.count_solutions()
            if count == 0:
                print(f"[+] {solutions[0]}")
                exit(1)
            else:
                start= time.perf_counter()
                solved = solver.solve()
                elapsed = time.perf_counter() -start
                print("=== SOLUTION FOUND ===")
                print(solved)
                print(f"\n[+] Solution analysis: {solutions[count]}")
                if args.stats:
                    print(f"[+] Recursive calls: {solver.calls}")
                    print(f"[+] Time taken: {elapsed:.4f} s")
        except FileNotFoundError:
            print(f"[!] File not found: {args.file}")
            exit(2)        


if __name__ == '__main__':
    main()
        

    
    
 


