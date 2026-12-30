#!/usr/bin/env python3
"""
@author  Michele Tomaiuolo - https://tomamic.github.io/
@license This software is free - https://opensource.org/license/mit
"""

def main():
    counts: dict[str, int] = {}
    text = input("Text? ")
    for c in text:
        counts[c] = counts.get(c, 0) + 1

    for c, n in counts.items():
        print(f"{c!r} (U+{ord(c):04X}) -> {n}")

if __name__ == "__main__":
    main()
