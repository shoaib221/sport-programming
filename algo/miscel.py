

import sys
from math import *
from bisect import *
from collections import *
from heapq import *
from itertools import *

INF = 10 ** 18
MOD = 10 ** 9 + 7
ZERO = 10 ** -9
YES = "YES"
NO = "NO"

try:
    # sys.stdin = open("input.txt", "r")
    pass
except Exception as e:
    print(f"Error: {e}")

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



############################################################################################


class Interactive:

    def ask(self, u,v,d):
        print(f"? {u} {v} {d}", flush=True)
        response = take("int")
        if(response == -1) : sys.exit()
        return response

    def ans(self, u,v,d):
        print(f"! {u} {v} {d}", flush=True)