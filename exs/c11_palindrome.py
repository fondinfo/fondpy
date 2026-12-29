#!/usr/bin/env python3
"""
@author  Michele Tomaiuolo - https://tomamic.github.io/
@license This software is free - https://opensource.org/license/mit
"""

def palindrome(text: str) -> bool:
    if len(text) <= 1:
        return True
    return text[0] == text[-1] and palindrome(text[1:-1])

def palindrome_idx(text: str, i: int = 0, j: int | None = None) -> bool:
    if j is None:
        j = len(text) - 1
    if i >= j:
        return True
    return text[i] == text[j] and palindrome_idx(text, i + 1, j - 1)

if __name__ == "__main__":
    print(palindrome("radar"))
    print(palindrome("tata"))
    print(palindrome_idx("radar"))
    print(palindrome_idx("tata"))
