#!/usr/bin/env python3
"""
@author  Michele Tomaiuolo - https://tomamic.github.io/
@license This software is free - https://opensource.org/license/mit
"""

R, L, E = "><_"  # Right/Black, Left/White, Empty

def get_move(board: list[str], x: int) -> int:
    if board[x:x+2] == [R, E]:
        return 1
    elif board[x:x+3] == [R, L, E]:
        return 2
    elif board[x-1:x+1] == [E, L]:
        return -1
    elif board[x-2:x+1] == [E, R, L]:
        return -2
    return 0

def solve(board: list[str], solution: list[str],
          moves: list[str] | None = None) -> bool:
    if moves is None:
        moves = ["".join(board)]
    if board == solution:
        return True

    for x in range(len(board)):
        m = get_move(board, x)
        if m:
            board[x], board[x + m] = board[x + m], board[x]
            moves.append("".join(board))
            if solve(board, solution, moves):
                return True
            moves.pop()
            board[x], board[x + m] = board[x + m], board[x]  # backtrack
    return False

def solve_cindy(n: int) -> list[str] | None:
    board = [R] * n + [E] + [L] * n
    solution = list(reversed(board))
    moves = ["".join(board)]
    return moves if solve(board, solution, moves) else None

def main():
    for n in (2, 3, 4):
        moves = solve_cindy(n)
        print(f"n={n}: {len(moves) - 1} moves")
    print("\n".join(solve_cindy(3)))

if __name__ == "__main__":
    main()
