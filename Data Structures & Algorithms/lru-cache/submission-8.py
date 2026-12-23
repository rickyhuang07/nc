class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.mapping = {}
        self.dq = deque()

    def get(self, key: int) -> int:
        if key not in self.mapping:
            return -1
        self.dq.append(self.dq.popleft())
        return self.mapping[key]
        

    def put(self, key: int, value: int) -> None:
        if len(self.mapping) == self.capacity:
            print(self.mapping)
            print(self.dq)
            self.mapping.pop(self.dq.popleft())
            print(self.mapping)
            print(self.dq)
        if key not in self.mapping:
            self.dq.append(key)
        self.mapping[key] = value
       


        
