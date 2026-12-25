#!/usr/bin/env python3
"""
@author  Michele Tomaiuolo - https://tomamic.github.io/
@license This software is free - https://opensource.org/license/mit
"""

n = int(input("n? "))
v_first = float(input("First value? "))  # e.g. 10
v_last = float(input("Last value? "))    # e.g. 15
m = (v_last - v_first) / max(n - 1, 1)   # avoid div by 0
for i in range(n):
    v = m * i + v_first
    print(i, v)
