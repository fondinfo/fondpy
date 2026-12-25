#!/usr/bin/env python3
"""
@author  Michele Tomaiuolo - https://tomamic.github.io/
@license This software is free - https://opensource.org/license/mit
"""

from functools import lru_cache

def best_path_rec(grid: list[list[int]]) -> tuple[int, tuple[tuple[int, int], ...]]:
    h, w = len(grid), len(grid[0])

    @lru_cache()
    def solve(x: int, y: int) -> tuple[int, tuple[tuple[int, int], ...]]:
        if x == w - 1 and y == h - 1:
            return grid[y][x], ((x, y),)
        choices = []
        if x + 1 < w:
            choices.append(solve(x + 1, y))
        if y + 1 < h:
            choices.append(solve(x, y + 1))
        best_val, best_rest = max(choices, key=lambda pair: pair[0])
        return grid[y][x] + best_val, ((x, y),) + best_rest

    return solve(0, 0)

def main():
    grid = [
        [1, 5, 1],
        [2, 1, 1],
        [9, 2, 1],
    ]
    print(best_path_rec(grid))

if __name__ == "__main__":
    main()
