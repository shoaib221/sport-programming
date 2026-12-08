import sys
from math import *
from bisect import *
from collections import *
from heapq import *
from itertools import *

INF = 10 ** 18
MOD = 10 ** 9 + 7
ZERO = 10 ** -9


class DSU:
    def __init__(self, n: int):
        self.parent = list(range(n+1))
        self.size = [1] * (n+1)
        self.num_components = n
 
    def find_parent(self, x: int) -> int:
        if (self.parent[x] != x ):
            self.parent[x] = self.find_parent( self.parent[x] )
        return self.parent[x]
        
 
    def union(self, x: int, y: int) -> bool:
        x = self.find_parent(x)
        y = self.find_parent(y)
 
        if x == y:
            return False
 
        self.num_components -=1
 
        if self.size[x] < self.size[y]:
            t = x
            x=y
            y=t
 
 
        self.parent[y] = x
        self.size[x] += self.size[y]
        self.size[y] = 0
 
        return True
 
    def connected(self, x: int, y: int) -> bool:
        return self.find_parent(x) == self.find_parent(y)
        
 
class SegmentTree:
    def __init__(self, data: list[int], default: int = 0, merge=lambda a, b: a + b):
        self.n = len(data)
        self.default = default
        self.merge = merge
        self.tree = [default] * (4 * self.n) if self.n > 0 else []
        if self.n > 0:
            self._build(1, 0, self.n - 1, data)

    def _build(self, node: int, start: int, end: int, data: list[int]) -> None:
        if start == end:
            self.tree[node] = data[start]
            return
        mid = (start + end) // 2
        self._build(2 * node, start, mid, data)
        self._build(2 * node + 1, mid + 1, end, data)
        self.tree[node] = self.merge(self.tree[2 * node], self.tree[2 * node + 1])

    def update(self, idx: int, value: int) -> None:
        """Set element at index idx to value."""
        if not (0 <= idx < self.n):
            raise IndexError("Index out of range")
        self._update(1, 0, self.n - 1, idx, value)

    def _update(self, node: int, start: int, end: int, idx: int, value: int) -> None:
        if start == end:
            self.tree[node] = value
            return
        mid = (start + end) // 2
        if idx <= mid:
            self._update(2 * node, start, mid, idx, value)
        else:
            self._update(2 * node + 1, mid + 1, end, idx, value)
        self.tree[node] = self.merge(self.tree[2 * node], self.tree[2 * node + 1])

    def query(self, left: int, right: int) -> int:
        """Query inclusive range [left, right]."""
        if left > right or left < 0 or right >= self.n:
            return self.default
        return self._query(1, 0, self.n - 1, left, right)

    def _query(self, node: int, start: int, end: int, left: int, right: int) -> int:
        if right < start or end < left:
            return self.default
        if left <= start and end <= right:
            return self.tree[node]
        mid = (start + end) // 2
        p1 = self._query(2 * node, start, mid, left, right)
        p2 = self._query(2 * node + 1, mid + 1, end, left, right)
        return self.merge(p1, p2)


class FenwickTree:
    def __init__(self, data_or_size: list[int] | int):
        if isinstance(data_or_size, list):
            self.n = len(data_or_size)
            self.tree = [0] * (self.n + 1)
            # O(n) build
            for i in range(1, self.n + 1):
                self.tree[i] += data_or_size[i - 1]
                parent = i + (i & -i)
                if parent <= self.n:
                    self.tree[parent] += self.tree[i]
        else:
            self.n = data_or_size
            self.tree = [0] * (self.n + 1)

    def add(self, idx: int, delta: int) -> None:
        """Add delta to 0-indexed element at idx."""
        if not (0 <= idx < self.n):
            raise IndexError("Index out of range")
        i = idx + 1
        while i <= self.n:
            self.tree[i] += delta
            i += i & -i

    def prefix_sum(self, idx: int) -> int:
        """Sum of 0-indexed elements in [0, idx] inclusive."""
        if idx < 0:
            return 0
        if idx >= self.n:
            idx = self.n - 1
        i = idx + 1
        total = 0
        while i > 0:
            total += self.tree[i]
            i -= i & -i
        return total

    def range_sum(self, left: int, right: int) -> int:
        """Sum of 0-indexed elements in [left, right] inclusive."""
        if left > right:
            return 0
        return self.prefix_sum(right) - self.prefix_sum(left - 1)

    def set_value(self, idx: int, value: int) -> None:
        """Set 0-indexed element at idx to value."""
        current = self.range_sum(idx, idx)
        self.add(idx, value - current)




