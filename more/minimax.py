#!/usr/bin/env python3
"""
@author  Michele Tomaiuolo - https://tomamic.github.io/
@license This software is free - https://opensource.org/license/mit
"""

def minimax(node, depth: int, maximizing: bool) -> float:
    if depth == 0 or node.is_terminal():
        return node.evaluate()

    if maximizing:
        best = float("-inf")
        for child in node.children():
            best = max(best, minimax(child, depth - 1, False))
        return best
    else:
        best = float("inf")
        for child in node.children():
            best = min(best, minimax(child, depth - 1, True))
        return best

def negamax(node, depth: int, color: int) -> float:
    if depth == 0 or node.is_terminal():
        return color * node.evaluate()

    best = float("-inf")
    for child in node.children():
        val = -negamax(child, depth - 1, -color)
        best = max(best, val)
    return best

def alphabeta(node, depth: int, alpha: float, beta: float,
              maximizing: bool) -> float:
    if depth == 0 or node.is_terminal():
        return node.evaluate()

    if maximizing:
        best = float("-inf")
        for child in node.children():
            best = max(best, alphabeta(child, depth - 1, alpha, beta, False))
            alpha = max(alpha, best)
            if alpha >= beta:
                break  # beta cut-off
        return best
    else:
        best = float("inf")
        for child in node.children():
            best = min(best, alphabeta(child, depth - 1, alpha, beta, True))
            beta = min(beta, best)
            if beta <= alpha:
                break  # alpha cut-off
        return best

def negamax_ab(node, depth: int, alpha: float, beta: float,
               color: int) -> float:
    if depth == 0 or node.is_terminal():
        return color * node.evaluate()

    best = float("-inf")
    for child in node.children():
        val = -negamax_ab(child, depth - 1, -beta, -alpha, -color)
        best = max(best, val)
        alpha = max(alpha, best)
        if alpha >= beta:
            break  # cut-off
    return best

def best_move(node, depth: int, color: int):
    best_val, best_child = float("-inf"), None
    for child in node.children():
        val = -negamax_ab(child, depth - 1, float("-inf"), -best_val, -color)
        if val > best_val:
            best_val, best_child = val, child
    return best_child
