class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        count = 0
        lead = -float('inf')
        for i in range (len(position) - 1, -1, -1):
            if (target - position[i]) / speed[i] < lead:
                lead = (target - position[i]) / speed[i] 
                count += 1
        return count
