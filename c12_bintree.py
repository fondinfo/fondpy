#!/usr/bin/env python3
"""
@author  Michele Tomaiuolo - https://tomamic.github.io/
@license This software is free - https://opensource.org/license/mit
"""
from collections import deque

class TreeNode:
    def __init__(self, data, left=None, right=None):
        self.data = data
        self.left = left    # TreeNode | None
        self.right = right  # TreeNode | None

    def __str__(self) -> str:
        return f"<{self.data} {self.left} {self.right}>"

def insert(tree, val) -> TreeNode:
    if tree is None:
        tree = TreeNode(val)
    elif val < tree.data:
        tree.left = insert(tree.left, val)
    elif val > tree.data:
        tree.right = insert(tree.right, val)
    return tree

def contains(tree, val) -> bool:
    if tree is None:
        return False
    if val == tree.data:
        return True
    subtree = tree.left if val < tree.data else tree.right
    return contains(subtree, val)

def flatten(tree) -> list:
    if tree is None:
        return []
    return flatten(tree.left) + [tree.data] + flatten(tree.right)

def bfs_traversal(tree: TreeNode | None):
    queue = deque([tree]) if tree is not None else deque()
    while queue:
        node = queue.popleft()
        print(node.data, end=" ")
        if node.left is not None:
            queue.append(node.left)
        if node.right is not None:
            queue.append(node.right)

def main():
    t = None
    for v in [7, 5, 5, 9, 6, 2, 3, 11]:
        t = insert(t, v)
    print(t)
    print("flatten:", flatten(t))
    print("contains 4:", contains(t, 4), "| contains 5:", contains(t, 5))
    print("bfs:    ", end=""); bfs_traversal(t); print()

if __name__ == "__main__":
    main()
