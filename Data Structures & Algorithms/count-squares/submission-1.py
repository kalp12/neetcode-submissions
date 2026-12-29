class CountSquares:

    def __init__(self):
        self.mp = defaultdict(int)
        self.lst = []

    def add(self, point: List[int]) -> None:
        self.mp[tuple(point)] += 1
        self.lst.append(point)

    def count(self, point: List[int]) -> int:
        res = 0
        px, py = point
        for x, y in self.lst:
            if (abs(py - y) != abs(px - x) or x == px or y == py): continue
            res += self.mp[(x, py)] * self.mp[(px, y)]
        return res