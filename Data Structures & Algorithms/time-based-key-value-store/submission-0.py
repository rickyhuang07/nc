class TimeMap:

    def __init__(self):
        self.x = defaultdict(list[tuple(int, str)])

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.x[key].append((timestamp, value))
        

    def get(self, key: str, timestamp: int) -> str:
        g1, g2 = -float('inf'), ""
        lst = self.x[key]
        for e in lst:
            if e[0] <= timestamp:
                if e[0] > g1:
                    g1 = e[0]
                    g2 = e[1]
        return g2
        
