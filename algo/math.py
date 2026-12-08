import sys
from math import *
from bisect import *
from collections import *
from heapq import *
from itertools import *

INF = 10 ** 18
MOD = 10 ** 9 + 7
ZERO = 10 ** -9


#  modular arithmetic ###################################


class ModOps:
    def __init__(self, mod=MOD):
        self.mod = mod

    def add(self, a, b):
        return (a + b) % self.mod

    def sub(self, a, b):
        return (a - b) % self.mod

    def mul(self, a, b):
        return (a * b) % self.mod

    def pow(self, a, b):
        a %= self.mod
        res = 1

        while b > 0:
            if b & 1:
                res = (res * a) % self.mod
            a = (a * a) % self.mod
            b >>= 1

        return res

    def inv(self, a):
        # MOD must be prime
        return self.pow(a, self.mod - 2)

    def div(self, a, b):
        return self.mul(a, self.inv(b))


#  number theory  ###############################################


class Prime: # divisor
    def __init__(self, n: int):
        self.is_prime = [ 1 for _ in range(n+1) ]
        self.primes = []

        for i in range(2, n+1):
            if( self.is_prime[i] ):
                self.primes.append(i)
                j = i*i
                while j<=n:
                    self.is_prime[j] = 0
                    j+=i

class SmallesPrimeFactors:

    def __init__(self, n: int):
        self.spf = [ i for i in range(n+1) ]
        self.primes = []

        for i in range(2, n+1):
            if ( self.spf[i] == i  ):
                self.primes.append(i)

                for j in range( i*i, n+1, i ):
                    self.spf[j]= i



#   Combi   ###################################3

class Counting:


    def __init__(self, n, mod=MOD):
        self.n = n
        self.mod = mod

        self.factorials = [1] * (n + 1)
        self.invFactorials = [1] * (n + 1)
        self.modOps = ModOps()

        self._build()

    

    def _build(self):
        # factorials
        for i in range(1, self.n + 1):
            self.factorials[i] = (self.factorials[i - 1] * i) % self.mod

        # inverse factorials
        self.invFactorials[self.n] = self.modOps.pow(
            self.factorials[self.n], self.mod - 2
        )

        for i in range(self.n, 0, -1):
            self.invFactorials[i - 1] = (
                self.invFactorials[i] * i
            ) % self.mod

    def nCr(self, n, r):
        if r < 0 or r > n:
            return 0

        return (
            (self.factorials[n] * self.invFactorials[r] % self.mod)
            * self.invFactorials[n - r]
            % self.mod
        )

    def nPr(self, n, r):
        if r < 0 or r > n:
            return 0

        return (
            self.factorials[n]
            * self.invFactorials[n - r]
            % self.mod
        )





