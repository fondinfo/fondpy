#!/usr/bin/env python3
"""
@author  Michele Tomaiuolo - https://tomamic.github.io/
@license This software is free - https://opensource.org/license/mit
"""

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

def height(tree: TreeNode | None) -> int:
    if tree is None:
        return 0
    return 1 + max(height(tree.left), height(tree.right))

def is_balanced(tree: TreeNode | None) -> bool:
    if tree is None:
        return True
    diff = abs(height(tree.left) - height(tree.right))
    return diff <= 1 and is_balanced(tree.left) and is_balanced(tree.right)

def build_balanced(vals: list, beg: int = 0, end: int | None = None) -> TreeNode | None:
    if end is None:
        end = len(vals)
    if beg >= end:
        return None
    mid = (beg + end) // 2
    left = build_balanced(vals, beg, mid)
    right = build_balanced(vals, mid + 1, end)
    return TreeNode(vals[mid], left, right)

def is_bst(tree: TreeNode | None,
           low: float = float("-inf"),
           high: float = float("inf")) -> bool:
    if tree is None:
        return True
    if not (low < tree.data < high):
        return False
    return (is_bst(tree.left, low, tree.data) and
            is_bst(tree.right, tree.data, high))

def main():
    t = None
    for v in [7, 5, 5, 9, 6, 2, 3, 11]:
        t = insert(t, v)

    print("preorder: ", end=""); preorder_traversal(t); print()
    print("inorder:  ", end=""); inorder_traversal(t); print()
    print("postorder:", end=""); postorder_traversal(t); print()
    print("height:", height(t), "| balanced:", is_balanced(t), "| bst:", is_bst(t))

    bt = build_balanced(flatten(t))
    print("rebuilt:", bt)
    print("rebuilt height:", height(bt), "| balanced:", is_balanced(bt), "| bst:", is_bst(bt))

    bad = TreeNode(5, TreeNode(3, None, TreeNode(8)), TreeNode(9))
    print("bad bst:", is_bst(bad))

if __name__ == "__main__":
    main()
