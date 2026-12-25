#!/usr/bin/env python3
"""
@author  Michele Tomaiuolo - https://tomamic.github.io/
@license This software is free - https://opensource.org/license/mit
"""

import sys; sys.path.append("../more")
from c27_minimax import minimax, alphabeta

WIN_LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8),
             (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]

class TicTacToe:
    def __init__(self, board: tuple[str, ...] = (".",) * 9, turn: str = "X"):
        self.board = board
        self.turn = turn

    def winner(self) -> str | None:
        for a, b, c in WIN_LINES:
            if self.board[a] != "." and self.board[a] == self.board[b] == self.board[c]:
                return self.board[a]
        return None

    def is_terminal(self) -> bool:
        return self.winner() is not None or "." not in self.board

    def evaluate(self) -> int:
        w = self.winner()
        return 1 if w == "X" else -1 if w == "O" else 0

    def children(self) -> list["TicTacToe"]:
        nxt = "O" if self.turn == "X" else "X"
        res = []
        for i, v in enumerate(self.board):
            if v == ".":
                b = list(self.board)
                b[i] = self.turn
                res.append(TicTacToe(tuple(b), nxt))
        return res

def main():
    game = TicTacToe()
    print("minimax:", minimax(game, 9, True))
    print("alphabeta:", alphabeta(game, 9, float("-inf"), float("inf"), True))

if __name__ == "__main__":
    main()
