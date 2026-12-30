#!/usr/bin/env python3
"""
@author  Michele Tomaiuolo - https://tomamic.github.io/
@license This software is free - https://opensource.org/license/mit
"""

class AVLNode:
    def __init__(self, data, left=None, right=None):
        self.data = data
        self.left = left      # AVLNode | None
        self.right = right    # AVLNode | None
        self.height = 1

    def __str__(self) -> str:
        return f"<{self.data} {self.left} {self.right}>"

def _height(node: AVLNode | None) -> int:
    return 0 if node is None else node.height

def _update_height(node: AVLNode):
    node.height = 1 + max(_height(node.left), _height(node.right))

def _balance(node: AVLNode | None) -> int:
    return 0 if node is None else _height(node.left) - _height(node.right)

def _rotate_right(y: AVLNode) -> AVLNode:
    x = y.left
    y.left = x.right
    x.right = y
    _update_height(y)
    _update_height(x)
    return x

def _rotate_left(x: AVLNode) -> AVLNode:
    y = x.right
    x.right = y.left
    y.left = x
    _update_height(x)
    _update_height(y)
    return y

def avl_insert(node: AVLNode | None, val) -> AVLNode:
    if node is None:
        return AVLNode(val)
    if val < node.data:
        node.left = avl_insert(node.left, val)
    elif val > node.data:
        node.right = avl_insert(node.right, val)
    else:
        return node

    _update_height(node)
    bal = _balance(node)
    if bal > 1:  # left-heavy
        if val > node.left.data:  # LR case
            node.left = _rotate_left(node.left)
        return _rotate_right(node)  # LL case
    if bal < -1:  # right-heavy
        if val < node.right.data:  # RL case
            node.right = _rotate_right(node.right)
        return _rotate_left(node)  # RR case
    return node

def contains(node: AVLNode | None, val) -> bool:
    if node is None:
        return False
    if val == node.data:
        return True
    return contains(node.left if val < node.data else node.right, val)

def flatten(node: AVLNode | None) -> list:
    if node is None:
        return []
    return flatten(node.left) + [node.data] + flatten(node.right)

def main():
    # Inserting sorted keys: a plain BST would have height 7, AVL has height 3
    t = None
    for v in [10, 20, 30, 40, 50, 60, 70]:
        t = avl_insert(t, v)
    print("tree:  ", t)
    print("height:", _height(t), "| flatten:", flatten(t))
    print("contains 40:", contains(t, 40), "| contains 25:", contains(t, 25))

    # Double rotation (LR case)
    t2 = None
    for v in [30, 10, 20]:
        t2 = avl_insert(t2, v)
    print("LR [30, 10, 20] ->", t2, "| height:", _height(t2))

if __name__ == "__main__":
    main()
