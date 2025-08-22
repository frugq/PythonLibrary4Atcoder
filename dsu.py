# Union Find Tree
class Node:
    def __init__(self, x: int):
        self.id = x
        self.par = x
        self.size = 1
        self.st = set([x])
    
    def __repr__(self):
        return f"[id:{self.id} par:{self.par} size:{self.size} st:{list(self.st)}]"

class DSU:
    def __init__(self, n: int):
        self.n = n
        self.nodes = [Node(i) for i in range(n)]

    def root(self, x: int) -> int:
        result = x
        tmp = []
        while self.nodes[result].par != result:
            tmp.append(result)
            result = self.nodes[result].par
        for e in tmp:
            self.nodes[e].par = result
        return result

    def same(self, x: int, y: int) -> bool:
        return self.root(x) == self.root(y)

    def marge(self, x: int, y: int):
        x = self.root(x)
        y = self.root(y)
        if x == y: return
        if self.nodes[x].size < self.nodes[y].size:
            x, y = y, x

        # x <- yでマージ
        for e in self.nodes[y].st:
            self.nodes[x].st.add(e)
        self.nodes[y].st = set()
        self.nodes[y].par = x
        self.nodes[x].size += self.nodes[y].size
        self.nodes[y].size = 0

    def size(self, x: int) -> int:
        return self.nodes[x].size

    def groups(self) -> list[list[int]]:
        mp = {}
        result = []
        for i in range(self.n):
            r = self.root(i)
            if r in mp:
                mp[r].append(i)
            else:
                mp[r] = [i]
        for e in mp.values():
            result.append(e)
        return result

    def __repr__(self):
        result = ""
        for e in self.nodes:
            result += "\n" + str(e)
        return result
