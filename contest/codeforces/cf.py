import sys
from math import *
from bisect import *
from collections import *
from heapq import *
from itertools import *

INF = 10 ** 18
# MOD = 10 ** 9 + 7
MOD = 998244353
ZERO = 10 ** -9
YES = "YES"
NO = "NO"

try:
    sys.stdin = open("input.txt", "r")
except Exception as e:
    pass

input = sys.stdin.readline

def take(typ = "str"):
    if (typ=="int"):
        return int(input().strip())
    elif ( typ == "flo" ):
        return float(input().strip())
    elif ( typ == "iar" ):
        return list(map( int, input().strip().split() ))
    elif ( typ == "far" ):
        return list(map( float, input().strip().split() ))
    elif (typ == "car"):
        return list( input().strip() )
    else:
        return input().strip()



#################################################################################################################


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

modOps = ModOps()

class Counting:


    def __init__(self, n, mod=MOD):
        self.n = n
        self.mod = mod

        self.factorials = [1] * (n + 1)
        self.invFactorials = [1] * (n + 1)
        

        self._build()

    

    def _build(self):
        # factorials
        for i in range(1, self.n + 1):
            self.factorials[i] = (self.factorials[i - 1] * i) % self.mod

        # inverse factorials
        modOps = ModOps()
        self.invFactorials[self.n] = modOps.pow(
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

counting = Counting( 10**6 )


def testcase():
    n = take("int")
    s = take("car")

    # print(n, s)

    cnt0, cnt1, seg0, seg1 = 0,0,0,0

    for i in range(n):
        if( s[i] == "0" ):
            if( i == 0  ): seg0 +=1
            elif ( s[i] != s[i-1] ): seg0 += 1
            cnt0 += 1
        else:
            if( i== 0  ): seg1 += 1
            elif ( s[i] != s[i-1] ): seg1 += 1
            cnt1 += 1


    

    ans = 1 
    if (seg1 >1):
        ans = modOps.mul( ans, counting.nCr( cnt1 - 1, seg1 - 1 ) )

    if (seg0 >1):
        ans = modOps.mul( ans, counting.nCr( cnt0 - 1, seg0 - 1 ) )

    print(ans)
    
    

        
    

    


# ###############################################################################################################

t = 1

t= take("int")

for _ in range(t):
    testcase()


