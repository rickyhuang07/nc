class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        res = [0] * len(temperatures)
        for i in range (len(temperatures) - 1, -1, -1):
            if stack and res[i] < stack[-1]:
                res[i] = stack[-1] - i
            if i != 0 and temperatures[i] > temperatures[i - 1]:
                stack.append(i)
        return res

                