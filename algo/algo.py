import sys
from math import *
from bisect import *
from collections import *
from itertools import *
import heapq


from .ds import *

INF = 10 ** 18
MOD = 10 ** 9 + 7
ZERO = 10 ** -9





def kruskal(n: int, edges):
    min_tree = []
    edges = sorted( edges, key=lambda x: x[2] )
    dsu = DSU( n )
 
    for edge in edges:
        if( dsu.connected( edge[0], edge[1] ) == False ):
            dsu.union( edge[0], edge[1] )
            min_tree.append(edge)
 
    return min_tree


class Dijkstra:
    def __init__(self, n: int, directed: bool = True):
        """
        Initialize a weighted graph with `n` vertices (0-indexed).
        Set `directed=False` to add undirected edges automatically.
        """
        self.n = n
        self.directed = directed
        self.adj: list[list[tuple[int, int | float]]] = [[] for _ in range(n)]
        self._cache: dict[int, tuple[list[int | float], list[int]]] = {}

    def add_edge(self, u: int, v: int, weight: int | float) -> None:
        """Add edge u -> v with non-negative `weight`."""
        if not (0 <= u < self.n and 0 <= v < self.n):
            raise IndexError("Vertex index out of range")
        if weight < 0:
            raise ValueError("Dijkstra requires non-negative edge weights")
        self.adj[u].append((v, weight))
        if not self.directed:
            self.adj[v].append((u, weight))
        self._cache.clear()

    def run(self, start: int) -> tuple[list[int | float], list[int]]:
        """Compute shortest distances and parent pointers from `start`."""
        if not (0 <= start < self.n):
            raise IndexError("Start vertex out of range")
        if start in self._cache:
            return self._cache[start]

        dist: list[int | float] = [float("inf")] * self.n
        parent: list[int] = [-1] * self.n
        dist[start] = 0

        pq: list[tuple[int | float, int]] = [(0, start)]
        while pq:
            d, u = heapq.heappop(pq)
            if d > dist[u]:
                continue

            for v, w in self.adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    parent[v] = u
                    heapq.heappush(pq, (nd, v))

        self._cache[start] = (dist, parent)
        return dist, parent

    def shortest_distance(self, start: int, target: int) -> int | float:
        """Return shortest distance from `start` to `target` (`float('inf')` if unreachable)."""
        dist, _ = self.run(start)
        if not (0 <= target < self.n):
            raise IndexError("Target vertex out of range")
        return dist[target]

    def shortest_path(self, start: int, target: int) -> list[int]:
        """Return the list of vertices along the shortest path from `start` to `target`."""
        dist, parent = self.run(start)
        if not (0 <= target < self.n) or dist[target] == float("inf"):
            return []

        path: list[int] = []
        cur = target
        while cur != -1:
            path.append(cur)
            if cur == start:
                break
            cur = parent[cur]

        if not path or path[-1] != start:
            return []
        path.reverse()
        return path