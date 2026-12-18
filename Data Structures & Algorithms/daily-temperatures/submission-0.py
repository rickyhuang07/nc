class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [-1] * len(temperatures)
        for i in range (len(temperatures)):
            for j in range (i + 1, len(temperatures)):
                if temperatures[j] > temperatures[i]:
                    res[i] = j - i
                    break
            res[i] = 0
        return res
                