class CountSquares:

    def __init__(self):
        self.points: dict[tuple[int, int], int] = defaultdict(int)

    def add(self, point: List[int]) -> None:
        self.points[tuple(point)] += 1

    def count(self, point: List[int]) -> int:
        count = 0
        qx, qy = point
        for (x, y), cnt in self.points.items():
            if abs(qx - x) != abs(qy - y) or qx == x:
                continue
            count += cnt * self.points.get((x, qy), 0) * self.points.get((qx, y), 0)
        
        return count
