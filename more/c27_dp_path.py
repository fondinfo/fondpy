#!/usr/bin/env python3
"""
@author  Michele Tomaiuolo - https://tomamic.github.io/
@license This software is free - https://opensource.org/license/mit
"""

from functools import lru_cache

def best_path(grid: list[list[int]]) -> int:
    h, w = len(grid), len(grid[0])

    @lru_cache()
    def solve(x: int, y: int) -> int:
        if x == w - 1 and y == h - 1:
            return grid[y][x]
        best = 0
        if x + 1 < w:
            best = max(best, solve(x + 1, y))
        if y + 1 < h:
            best = max(best, solve(x, y + 1))
        return grid[y][x] + best

    return solve(0, 0)

def best_path_iter(grid: list[list[int]]) -> tuple[int, list[tuple[int, int]]]:
    h, w = len(grid), len(grid[0])
    dp = [[0] * w for _ in range(h)]

    # 1. Tabulation: bottom-right back to (0, 0)
    for y in reversed(range(h)):
        for x in reversed(range(w)):
            down = dp[y + 1][x] if y + 1 < h else 0
            right = dp[y][x + 1] if x + 1 < w else 0
            dp[y][x] = grid[y][x] + max(down, right)

    # 2. Reconstruction: follow optimal choices from (0, 0)
    path = [(0, 0)]
    x, y = 0, 0
    while (x, y) != (w - 1, h - 1):
        if y + 1 < h and (x + 1 == w or dp[y + 1][x] >= dp[y][x + 1]):
            y += 1
        else:
            x += 1
        path.append((x, y))
    return dp[0][0], path

def main():
    grid = [
        [1, 5, 1],
        [2, 1, 1],
        [9, 2, 1],
    ]
    print("top-down:", best_path(grid))
    print("bottom-up:", best_path_iter(grid))

if __name__ == "__main__":
    main()
