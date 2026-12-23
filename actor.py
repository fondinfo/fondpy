#!/usr/bin/env python3
"""
@author  Michele Tomaiuolo - https://tomamic.github.io/
@license This software is free - https://opensource.org/license/mit
"""

from collections import defaultdict
from copy import deepcopy

Point = tuple[float, float]

class Actor:
    """Interface to be implemented by each game character.
    """
    def move(self, arena: "Arena"):
        """Called by Arena, at the actor’s turn.
        """
        raise NotImplementedError("Abstract method")

    def pos(self) -> Point:
        """Return the position (x, y) of the actor (left-top corner).
        """
        raise NotImplementedError("Abstract method")

    def size(self) -> Point:
        """Return the size (w, h) of the actor.
        """
        raise NotImplementedError("Abstract method")

    def sprite(self) -> Point | None:
        """Return the position (x, y) of current sprite,
        if it is contained in a larger image, with other sprites;
        Otherwise, simply return None.
        """
        raise NotImplementedError("Abstract method")


def check_collision(a1: Actor, a2: Actor) -> bool:
    """Check two actors (args) for mutual collision or contact,
    according to bounding-box collision detection.
    Return True if actors collide or touch, False otherwise.
    """
    x1, y1 = a1.pos()
    w1, h1 = a1.size()
    x2, y2 = a2.pos()
    w2, h2 = a2.size()
    return (y2 <= y1 + h1 and y1 <= y2 + h2 and
            x2 <= x1 + w1 and x1 <= x2 + w2)


def check_overlap(a1: Actor, a2: Actor) -> bool:
    """Similar to `check_collision`, but excluding the simple
    touch (when actors are adjacent, without any overlap).
    """
    x1, y1 = a1.pos()
    w1, h1 = a1.size()
    x2, y2 = a2.pos()
    w2, h2 = a2.size()
    return (y2 < y1 + h1 and y1 < y2 + h2 and
            x2 < x1 + w1 and x1 < x2 + w2)


class Arena():
    """A generic 2D game, with a given size in pixels and a list of actors.
    """
    def __init__(self, size: Point):
        """Create an arena, with given dimensions in pixels.
        """
        self._w, self._h = size
        self._count = 0
        self._turn = -1
        self._actors = []
        self._curr_keys = self._prev_keys = tuple()
        self._collisions = []

    def spawn(self, a: Actor):
        """Register an actor into this arena.
        Actors are blitted in their order of registration.
        """
        if a not in self._actors:
            self._actors.append(a)

    def kill(self, a: Actor):
        """Remove an actor from this arena.
        """
        if a in self._actors:
            self._actors.remove(a)

    def tick(self, keys=()):
        """Move all actors (through their own move method).
        """
        actors = list(reversed(self._actors))
        self._detect_collisions(deepcopy(actors))
        self._prev_keys = self._curr_keys
        self._curr_keys = keys
        for self._turn, a in enumerate(actors):
            a.move(self)
        self._turn = -1
        self._count += 1

    def _naive_collisions(self, actors):
        # self._collisions = [[a2 for a2 in actors if a1 is not a2 and check_collision(a1, a2)] for a1 in actors]
        self._collisions.clear()
        for a1 in actors:
            colls1 = []
            for a2 in actors:
                if a1 is not a2 and check_collision(a1, a2):
                    colls1.append(a2)
            self._collisions.append(colls1)

    def _detect_collisions(self, actors):
        self._collisions = [[] for _ in actors]
        # divide the arena in tiles, for efficient collision detection
        tile = 40
        cells = defaultdict(list)
        for i, a in enumerate(actors):
            x, y = a.pos()
            w, h = a.size()
            tx1, tx2 = int(x // tile), int((x + w) // tile)
            ty1, ty2 = int(y // tile), int((y + h) // tile)
            neighs = set()
            for tx in range(tx1, tx2 + 1):
                for ty in range(ty1, ty2 + 1):
                    cell = cells[tx, ty]
                    neighs.update(cell)
                    cell.append(i)
            for j in sorted(neighs):
                if check_collision(a, actors[j]):
                    self._collisions[i].append(actors[j])
                    self._collisions[j].append(a)

    def collisions(self) -> list[Actor]:
        """Get list of actors colliding with current actor
        """
        t, colls = self._turn, self._collisions
        return list(colls[t]) if 0 <= t < len(colls) else []

    def actors(self) -> list:
        """Return a copy of the list of actors.
        """
        return list(self._actors)

    def size(self) -> Point:
        """Return the size (w, h) of the arena.
        """
        return (self._w, self._h)

    def count(self) -> int:
        """Return the total count of ticks (or frames).
        """
        return self._count

    def current_keys(self) -> list[str]:
        """Return the currently pressed keys.
        """
        return self._curr_keys

    def previous_keys(self) -> list[str]:
        """Return the keys pressed at last tick.
        """
        return self._prev_keys
