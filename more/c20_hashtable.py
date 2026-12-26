#!/usr/bin/env python3
"""
@author  Michele Tomaiuolo - https://tomamic.github.io/
@license This software is free - https://opensource.org/license/mit
"""

def str_hash(text: str) -> int:
    h = 0
    for c in text:
        h = h * 31 + ord(c)
    return h


class HashTable:
    def __init__(self, size=8):
        self._buckets = [[] for _ in range(size)]

    def _index(self, key) -> int:
        return hash(key) % len(self._buckets)

    def put(self, key, val):
        bucket = self._buckets[self._index(key)]
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, val)
                return
        bucket.append((key, val))

    def get(self, key, default=None):
        bucket = self._buckets[self._index(key)]
        for k, v in bucket:
            if k == key:
                return v
        return default


def main():
    ht = HashTable(5)
    for k, v in [("mela", 1), ("pera", 2), ("uva", 3), ("fico", 4), ("kiwi", 5), ("pera", 20)]:
        ht.put(k, v)
    print("pera ->", ht.get("pera"))
    print("pesca ->", ht.get("pesca"))
    for i, b in enumerate(ht._buckets):
        print(f"bucket {i}: {b}")
    print("str_hash('mela') =", str_hash("mela"))


if __name__ == "__main__":
    main()
