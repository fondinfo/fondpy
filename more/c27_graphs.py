#!/usr/bin/env python3
"""
@author  Michele Tomaiuolo - https://tomamic.github.io/
@license This software is free - https://opensource.org/license/mit
"""
from collections import Counter, deque
import heapq
import random


def sparse_to_adj(edges: dict[tuple[str, str], float],
                  directed=False) -> dict[str, list[str]]:
    adj: dict[str, list[str]] = {}
    for (u, v) in edges:
        if u not in adj:
            adj[u] = []
        if v not in adj:
            adj[v] = []
        adj[u].append(v)
        if not directed:
            adj[v].append(u)
    return adj


def bfs_distances(adj: dict[str, list[str]], start: str) -> dict[str, int]:
    dist = {start: 0}
    queue = deque([start])
    while queue:
        u = queue.popleft()
        for v in adj[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                queue.append(v)
    return dist


def dfs_reachable(adj: dict[str, list[str]], u: str,
                  visited: set[str] | None = None) -> set[str]:
    if visited is None:
        visited = set()
    visited.add(u)
    for v in adj[u]:
        if v not in visited:
            dfs_reachable(adj, v, visited)
    return visited


def dijkstra(adj_w: dict[str, list[tuple[str, float]]],
             start: str) -> dict[str, float]:
    dist = {start: 0.0}
    heap = [(0.0, start)]
    while heap:
        d, u = heapq.heappop(heap)
        if d <= dist[u]:
            for v, w in adj_w[u]:
                nd = d + w
                if nd < dist.get(v, float("inf")):
                    dist[v] = nd
                    heapq.heappush(heap, (nd, v))
    return dist


def label_propagation(adj: dict[str, list[str]],
                      steps=10, seed=0) -> dict[str, str]:
    rng = random.Random(seed)
    labels = {u: u for u in adj}
    nodes = list(adj)
    for _ in range(steps):
        rng.shuffle(nodes)
        changed = False
        for u in nodes:
            if not adj[u]:
                continue
            counts = Counter(labels[v] for v in adj[u])
            top = max(counts.values())
            best = [lbl for lbl, c in counts.items() if c == top]
            new_lbl = rng.choice(best)
            if new_lbl != labels[u]:
                labels[u] = new_lbl
                changed = True
        if not changed:
            break
    return labels


def main():
    # Rete sociale non orientata (due comunità collegate da un ponte Dario-Elena)
    friendships = {
        ("Anna", "Bruno"): 1, ("Anna", "Carla"): 1, ("Anna", "Dario"): 1,
        ("Bruno", "Carla"): 1, ("Bruno", "Dario"): 1, ("Carla", "Dario"): 1,
        ("Dario", "Elena"): 1,  # ponte tra le due comunità
        ("Elena", "Fabio"): 1, ("Elena", "Gaia"): 1, ("Elena", "Hugo"): 1,
        ("Fabio", "Gaia"): 1, ("Fabio", "Hugo"): 1, ("Gaia", "Hugo"): 1,
    }
    adj = sparse_to_adj(friendships, directed=False)
    print("Gradi di separazione da Anna (BFS):", bfs_distances(adj, "Anna"))
    print("Nodi raggiungibili da Anna (DFS):", sorted(dfs_reachable(adj, "Anna")))

    labels = label_propagation(adj)
    communities: dict[str, list[str]] = {}
    for u, lbl in labels.items():
        if lbl not in communities:
            communities[lbl] = []
        communities[lbl].append(u)
    print("Comunità (Label Propagation):", [sorted(c) for c in communities.values()])

    # Piccolo grafo pesato per Dijkstra
    roads = {
        "A": [("B", 4), ("C", 2)],
        "B": [("D", 5)],
        "C": [("B", 1), ("D", 8)],
        "D": [],
    }
    print("Distanze minime da A (Dijkstra):", dijkstra(roads, "A"))


if __name__ == "__main__":
    main()
