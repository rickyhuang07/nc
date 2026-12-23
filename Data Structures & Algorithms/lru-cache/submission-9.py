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
        if key in self.mapping:
            self.mapping[key] = value
            self.dq.append(self.dq.popleft())
            return None
        if len(self.mapping) == self.capacity:
            self.mapping.pop(self.dq.popleft())
        if key not in self.mapping:
            self.dq.append(key)
        self.mapping[key] = value
       


        
