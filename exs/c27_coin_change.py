#!/usr/bin/env python3
"""
@author  Michele Tomaiuolo - https://tomamic.github.io/
@license This software is free - https://opensource.org/license/mit
"""

from functools import lru_cache
from math import inf

def coin_change_topdown(coins: list[int], amount: int) -> int:
    @lru_cache()
    def solve(a: int) -> float:
        if a == 0:
            return 0
        best = inf
        for c in coins:
            if c <= a:
                best = min(best, 1 + solve(a - c))
        return best

    res = solve(amount)
    return -1 if res == inf else int(res)

def coin_change_bottomup(coins: list[int], amount: int) -> tuple[int, list[int]]:
    dp = [inf] * (amount + 1)
    choice = [-1] * (amount + 1)
    dp[0] = 0

    for a in range(1, amount + 1):
        for c in coins:
            if c <= a and dp[a - c] + 1 < dp[a]:
                dp[a] = dp[a - c] + 1
                choice[a] = c

    if dp[amount] == inf:
        return -1, []

    used, a = [], amount
    while a > 0:
        used.append(choice[a])
        a -= choice[a]
    return int(dp[amount]), used

def main():
    coins, amount = [1, 3, 4], 6
    print("top-down:", coin_change_topdown(coins, amount))
    print("bottom-up:", coin_change_bottomup(coins, amount))

if __name__ == "__main__":
    main()
