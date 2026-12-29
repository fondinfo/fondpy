#!/usr/bin/env python3
"""
@author  Michele Tomaiuolo - https://tomamic.github.io/
@license This software is free - https://opensource.org/license/mit
"""

import sys; sys.path.append("../")
from collections.abc import Iterator
from expr import Expr, ops, Num, BinaryOp

def to_infix(tokens: Iterator[str]) -> str:
    token = next(tokens)
    if token[0].isdigit():
        return token
    a = to_infix(tokens)
    b = to_infix(tokens)
    res = f"{a} {token} {b}"
    return f"({res})" if token in "+-" else res

def evaluate(tokens: Iterator[str]) -> float:
    token = next(tokens)
    if token[0].isdigit():
        return float(token)
    a = evaluate(tokens)
    b = evaluate(tokens)
    op = ops[token]
    return op(a, b)

def parse(tokens: Iterator[str]) -> Expr:
    token = next(tokens)
    if token[0].isdigit():
        return Num(float(token))
    a = parse(tokens)
    b = parse(tokens)
    return BinaryOp(token, a, b)

def main():
    polish = "* 5 + * 3 2 4".split()

    infix = to_infix(iter(polish))
    value = evaluate(iter(polish))
    tree = parse(iter(polish))
    print(infix, "==", value)
    print(tree.infix(), "==", tree.eval({}))
    # 5 * (3 * 2 + 4) == 50.0

if __name__ == "__main__":
    main()
