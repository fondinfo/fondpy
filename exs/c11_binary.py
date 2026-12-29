#!/usr/bin/env python3
"""
@author  Michele Tomaiuolo - https://tomamic.github.io/
@license This software is free - https://opensource.org/license/mit
"""

def to_binary(n: int) -> str:
    if n < 2:
        return str(n)
    return to_binary(n // 2) + str(n % 2)

if __name__ == "__main__":
    for v in (0, 1, 5, 13, 42):
        print(v, "->", to_binary(v))
