#!/usr/bin/env python3
"""
@author  Michele Tomaiuolo - https://tomamic.github.io/
@license This software is free - https://opensource.org/license/mit
"""

from functools import lru_cache


@lru_cache()
def best_path(grid: tuple[int, ...], w: int, h: int,
              x=0, y=0) -> int:
    if x == w - 1 and y == h - 1:
        return grid[y * w + x]
    choices = []
    if x + 1 < w:
        choices.append(best_path(grid, w, h, x + 1, y))
    if y + 1 < h:
        choices.append(best_path(grid, w, h, x, y + 1))
    return grid[y * w + x] + max(choices)


def best_path_iter(grid: tuple[int, ...], w: int, h: int) -> tuple[int, list[tuple[int, int]]]:
    dp = [0] * (w * h)

    # 1. Tabulation: bottom-right back to (0, 0)
    for y in reversed(range(h)):
        for x in reversed(range(w)):
            choices = []
            if x + 1 < w:
                choices.append(dp[y * w + x + 1])
            if y + 1 < h:
                choices.append(dp[(y + 1) * w + x])
            dp[y * w + x] = grid[y * w + x] + (max(choices) if choices else 0)

    # 2. Reconstruction: follow optimal choices from (0, 0)
    path = [(0, 0)]
    x, y = 0, 0
    while (x, y) != (w - 1, h - 1):
        if x + 1 < w and (y + 1 == h or dp[y * w + x + 1] >= dp[(y + 1) * w + x]):
            x += 1
        else:
            y += 1
        path.append((x, y))
    return dp[0], path


def main():
    grid = (
        1, 5, 1,
        2, 1, 1,
        9, 2, 1,
    )
    w, h = 3, 3
    print("top-down:", best_path(grid, w, h))
    print("bottom-up:", best_path_iter(grid, w, h))


if __name__ == "__main__":
    main()
