#!/usr/bin/env python3
"""
@author  Michele Tomaiuolo - https://tomamic.github.io/
@license This software is free - https://opensource.org/license/mit
"""

def is_sorted(vals: list[int]) -> bool:
    if len(vals) <= 1:
        return True
    head, tail = vals[0], vals[1:]
    return head <= tail[0] and is_sorted(tail)

def is_sorted_idx(vals: list[int], i: int = 0) -> bool:
    if i >= len(vals) - 1:
        return True
    return vals[i] <= vals[i + 1] and is_sorted_idx(vals, i + 1)

if __name__ == "__main__":
    print(is_sorted([1, 2, 2, 5]))
    print(is_sorted([1, 4, 2, 5]))
    print(is_sorted_idx([1, 2, 2, 5]))
    print(is_sorted_idx([1, 4, 2, 5]))
