class Node:
    def __init__ (self, key = 0, val = 0):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None
class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.mapping = {}
        self.left = Node()
        self.right = Node()
        self.left.next = self.right
        self.right.prev = self.left

    def get(self, key: int) -> int:
        if key not in self.mapping:
            return -1
        v = self.mapping[key]
        v.prev.next = v.next
        v.next.prev = v.prev
        self.right.prev.next = v
        v.prev = self.right.prev
        v.next = self.right
        self.right.prev = v
        return v.val
        

    def put(self, key: int, value: int) -> None:
        if key in self.mapping:
            v = self.mapping[key]
            v.prev.next = v.next
            v.next.prev = v.prev
        elif len(self.mapping) == self.capacity:
            self.mapping.pop(self.left.next.key)
            self.left.next = self.left.next.next
            self.left.next.prev = self.left
        self.mapping[key] = Node(key, value)
        v = self.mapping[key]
        self.right.prev.next = v
        v.prev = self.right.prev
        v.next = self.right
        self.right.prev = v
       
        
       


        
