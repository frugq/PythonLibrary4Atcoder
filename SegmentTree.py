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

    def max_right(self, l):#未確認
        ok = l - 1
        ng = self.n + 1
        while ng - ok > 1:
            mid = (ok + ng) // 2
            if self.f(self.prod(l, mid)):
                ok = mid
            else:
                ng = mid
        return ok
        
    def min_left(self, r):#未確認
        ng = -1
        ok = r + 1
        while ok - ng > 1:
            mid = (ng + ok) // 2
            if self.f(self.prod(mid, r)):
                ok = mid
            else:
                ng = mid
        return ok

    def __repr__(self):
        return str(self.vec[self.innerN : self.innerN + self.n])

inf = 10**18
def op(x, y):
    return max(x, y)

def e():
    return -inf

target = 0
def f(x):
    return x < target
