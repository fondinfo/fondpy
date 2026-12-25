#!/usr/bin/env python3
"""
@author  Michele Tomaiuolo - https://tomamic.github.io/
@license This software is free - https://opensource.org/license/mit
"""

from itertools import product

def solve_all_queens(n: int) -> dict[str, int]:
    board: list[int | None] = [None] * n
    stats = {"solutions": 0, "attempts": 0, "checks": 0}

    def under_attack(x: int, y: int) -> bool:
        stats["checks"] += 1
        for r in range(y):
            c = board[r]
            if c == x or abs(c - x) == y - r:
                return True
        return False

    def backtrack(y: int = 0):
        if y == n:
            stats["solutions"] += 1
            return
        for x in range(n):
            if not under_attack(x, y):
                stats["attempts"] += 1
                board[y] = x
                backtrack(y + 1)
                board[y] = None

    backtrack()
    return stats

def generate_and_test(n: int) -> tuple[int, int]:
    solutions, tested = 0, 0
    for board in product(range(n), repeat=n):
        tested += 1
        if all(board[r1] != board[r2] and abs(board[r1] - board[r2]) != r2 - r1
               for r1 in range(n) for r2 in range(r1 + 1, n)):
            solutions += 1
    return solutions, tested

def main():
    for n in (4, 6, 8):
        print(f"N={n} backtracking:", solve_all_queens(n))
    for n in (4, 6):
        print(f"N={n} generate&test:", generate_and_test(n))

if __name__ == "__main__":
    main()
