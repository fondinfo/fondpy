#!/usr/bin/env python3
"""
@author  Michele Tomaiuolo - https://tomamic.github.io/
@license This software is free - https://opensource.org/license/mit
"""

with open("_squares.txt", "w", encoding="utf-8") as squares:
    for x in range(10):
        print(x, x ** 2, file=squares)

with open("_groceries.txt", "w", encoding="utf-8") as outf:
    print("spam\negg\nbaked beans\nbacon", file=outf)

with open("_groceries.txt", encoding="utf-8") as groceries:
    for line in groceries:
        # process line
        print(line.strip(), ":", len(line))
