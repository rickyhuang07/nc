class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        res = 0
        for i in range (len(heights)):
            count = 1
            height = heights[i]
            j = i - 1
            while j >= 0 and heights[j] >= height:
                j -= 1
                count += 1
            j = i + 1
            while j < len(heights) and heights[j] >= height:
                j += 1
                count += 1
            res = max(res, count * height)
        return res

        


        