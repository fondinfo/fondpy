#!/usr/bin/env python3
"""
@author  Michele Tomaiuolo - https://tomamic.github.io/
@license This software is free - https://opensource.org/license/mit
"""

from copy import deepcopy
from operator import itemgetter
from random import random
from c27_connect4 import Connect4, gui_play
from c27_minimax import best_move

class Connect4AI(Connect4):
    def is_terminal(self) -> bool:
        return self.finished()

    def evaluate(self) -> float:
        count = self._winner * (10000 + 100 * self._board.count(0))
        for y in range(self._h):
            count += (1 + y) * self._get(self._w // 2, y)  # middle col
            for x in range(self._w):
                for v in (1, -1):
                    if self._get(x, y) == 0 and self._around(x, y, v) >= 3:
                        count += v * 10 * (1 + y)
        return count + random() / 2

    def children(self) -> list["Connect4AI"]:
        scored = []
        for x in range(self._w):
            if self._get(x, 0) == 0:
                child = deepcopy(self)
                child.play(x, 0)
                scored.append((self._turn * child.evaluate(), child))
        return [c for _, c in sorted(scored, key=itemgetter(0), reverse=True)]

    def play(self, x: int, y: int, command=""):
        if command == "flag":
            x, y = best_move(self, 6, self._turn)._move
        super().play(x, y)

if __name__ == "__main__":
    gui_play(Connect4AI(7, 6))
