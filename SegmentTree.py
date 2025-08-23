if not __debug__:
    from icecream import ic
else:
    def ic(a=None, b=None, c=None, d=None): return None

#coding: utf-8
from math import *
from itertools import combinations,accumulate
from collections import defaultdict,deque,Counter
from heapq import heapify,heappush,heappop
from bisect import bisect_left,insort
from sortedcontainers import SortedSet,SortedList
import sys
sys.setrecursionlimit(10**6)

def II(): return int(input())
def LI(): return list(map(int,input().split()))
def zeroIndexed(x): return list(map(lambda x:x-1, x))
def matrix1(n1,v):return [v for _ in range(n1)]
def matrix2(n1,n2,v):return [matrix1(n2,v) for _ in range(n1)]
def matrix3(n1,n2,n3,v):return [matrix2(n2,n3,v) for _ in range(n1)]
def matrix4(n1,n2,n3,n4,v):return [matrix3(n2,n3,n4,v) for _ in range(n1)]
#def inside(i, j):return 0<=i<h and 0<=j<w
#dir={"U":(-1,0),"D":(1,0),"L":(0,-1),"R":(0,1)

class SegmentTree:
    def __init__(self, op, e, f, n):
        self.op = op
        self.e = e
        self.f = f
        self.n = n
        self.innerN = 1
        while self.innerN < n:
            self.innerN *= 2
        self.vec = [self.e() for _ in range(2 * self.innerN)]

    def set(self, p, x):
        assert(0 <= p < self.n)
        p += self.innerN
        self.vec[p] = x
        p //= 2
        while p >= 1:
            self.vec[p] = self.op(self.vec[2 * p], self.vec[2 * p + 1])
            p //= 2

    def get(self, p):
        assert(0 <= p < self.n)
        return self.vec[self.innerN + p]

    def prod(self, l, r):
        assert(0 <= l < self.n)
        assert(0 <= r <= self.n)
        if l >= r:
            return self.e()
        l += self.innerN
        r += self.innerN - 1
        result = self.e()
        while l <= r:
            #ic("prod", l, r)
            if l == r:
                result = self.op(result, self.vec[l])
                break
            if l % 2 == 1:
                result = self.op(result, self.vec[l])
                l = l // 2 + 1
            else:
                l = l // 2
            if r % 2 == 0:
                result = self.op(result, self.vec[r])
                r = r // 2 - 1
            else:
                r = r // 2
        return result

    def max_right(self, l):
        ok = l - 1
        ng = self.n + 1
        while ng - ok > 1:
            mid = (ok + ng) // 2
            #ic("min_left", ng, ok, mid, self.f(self.prod(l, mid)))
            if self.f(self.prod(l, mid)):
                ok = mid
            else:
                ng = mid
        return ok
        
    def min_left(self, r):
        ng = -1
        ok = r + 1
        while ok - ng > 1:
            mid = (ng + ok) // 2
            #ic("min_left", ng, ok, mid, self.f(self.prod(mid, r)))
            if self.f(self.prod(mid, r)):
                ok = mid
            else:
                ng = mid
        return ok

    def __repr__(self):
        return str(self.vec[self.innerN : self.innerN + self.n])

inf = 10**20
def op(x, y):
    return max(x, y)

def e():
    return -inf

target = 0
def f(x):
    return x < target

w, n = LI()
lrv = [LI() for _ in range(n)]
seg = SegmentTree(op, e, f, w + 1)
seg.set(0, 0)

for i in range(n):
    l, r, v = lrv[i]
    vec = [-inf for _ in range(w + 1)]
    for j in range(w + 1):
        vec[j] = seg.prod(max(0, j - r), max(0, j - l + 1)) + v
        #ic(max(0, j - r), max(0, j - l + 1), vec[j])
    for j in range(w + 1):
        if seg.get(j) <= vec[j]:
            seg.set(j, vec[j])
    #ic(seg)
ans = seg.get(w)
print(ans if ans >= 0 else -1)
