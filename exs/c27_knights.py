#!/usr/bin/env python3
"""
@author  Michele Tomaiuolo - https://tomamic.github.io/
@license This software is free - https://opensource.org/license/mit
"""

KNIGHT_MOVES = [(-2, -1), (-2, 1), (-1, -2), (-1, 2),
                (1, -2), (1, 2), (2, -1), (2, 1)]

def knight_domination(n: int) -> list[tuple[int, int]]:
    cells = [(x, y) for y in range(n) for x in range(n)]
    cover = [{(x, y)} | {(x + dx, y + dy) for dx, dy in KNIGHT_MOVES
                         if 0 <= x + dx < n and 0 <= y + dy < n}
             for x, y in cells]
    all_cells = set(cells)

    def place(k: int, start: int, chosen: list[int], covered: set) -> list[int] | None:
        if covered == all_cells:
            return chosen[:]
        if k == 0:
            return None
        for idx in range(start, len(cells)):
            if not (cover[idx] - covered):
                continue  # pruning: knight adds no new covered cells
            chosen.append(idx)
            res = place(k - 1, idx + 1, chosen, covered | cover[idx])
            if res is not None:
                return res
            chosen.pop()
        return None

    for k in range(1, n * n + 1):
        res = place(k, 0, [], set())
        if res is not None:
            return [cells[i] for i in res]
    return []

def main():
    for n in (3, 4, 5):
        sol = knight_domination(n)
        print(f"N={n}: {len(sol)} knights -> {sol}")

if __name__ == "__main__":
    main()
