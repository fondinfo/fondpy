#!/usr/bin/env python3
"""
@author  Michele Tomaiuolo - https://tomamic.github.io/
@license This software is free - https://opensource.org/license/mit
"""

def print_board(board: list[int | None]):
    for v in board:
        print("•" * v + "♛" + "•" * (len(board) - v - 1))

def under_attack(board: list[int | None], x: int, y: int) -> bool:
    for r in range(y):  # for all rows above y
        # directions: ↖ ↑ ↗ (no queens below)
        if board[r] in (x - (y - r), x, x + (y - r)):
            return True
    return False

def place_queens(board: list[int | None], y: int = 0) -> bool:
    if y == len(board):
        return True  # all queens already placed
    for x in range(len(board)):
        if not under_attack(board, x, y):
            board[y] = x  # (x, y) is safe: place a queen
            if place_queens(board, y + 1):
                return True
            board[y] = None  # no luck, backtrack
    return False

def main():
    side = int(input("side? "))
    board: list[int | None] = [None] * side
    if place_queens(board):
        print_board(board)

if __name__ == "__main__":
    main()
