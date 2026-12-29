#!/usr/bin/env python3
"""
@author  Michele Tomaiuolo - https://tomamic.github.io/
@license This software is free - https://opensource.org/license/mit
"""

T = str | list["T"]

def longest(tree: T) -> str:
    if not isinstance(tree, list):
        return tree
    max_word = ""
    for n in tree:
        word = longest(n)
        if len(word) > len(max_word):
            max_word = word
    return max_word

if __name__ == "__main__":
    tree: T = [["spam"], [["egg", "sausage"], [], "spam"]]
    print(longest(tree))
