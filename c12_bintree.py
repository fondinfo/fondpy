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

def preorder_traversal(tree: TreeNode | None):
    if tree is not None:
        print(tree.data, end=" ")       # visit the root
        preorder_traversal(tree.left)   # traverse the left subtree
        preorder_traversal(tree.right)  # traverse the right subtree

def inorder_traversal(tree: TreeNode | None):
    if tree is not None:
        inorder_traversal(tree.left)    # traverse the left subtree
        print(tree.data, end=" ")       # visit the root
        inorder_traversal(tree.right)   # traverse the right subtree

def postorder_traversal(tree: TreeNode | None):
    if tree is not None:
        postorder_traversal(tree.left)   # traverse the left subtree
        postorder_traversal(tree.right)  # traverse the right subtree
        print(tree.data, end=" ")        # visit the root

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

    print("preorder: ", end=""); preorder_traversal(t); print()
    print("inorder:  ", end=""); inorder_traversal(t); print()
    print("postorder:", end=""); postorder_traversal(t); print()
    print("bfs:      ", end=""); bfs_traversal(t); print()

if __name__ == "__main__":
    main()
