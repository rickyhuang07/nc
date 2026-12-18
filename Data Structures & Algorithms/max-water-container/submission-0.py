class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxarea = 0
        lp, rp = 0, len(heights) - 1
        while lp < rp:
            maxarea = max(maxarea, (rp - lp)* min(height[lp], height[rp]))
            if min(height[lp + 1], height[rp]) >= min(height[height[lp], height[rp - 1]]):
                lp += 1
            else:
                rp -= 1
        return maxarea
                

        