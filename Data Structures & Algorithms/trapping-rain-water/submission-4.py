class Solution:
    def trap(self, height: List[int]) -> int:
        total = 0
        for i in range (1, len(height) - 1):
            left, right = i, i
            while left > 0 and height[left - 1] >= height[left]:
                left -= 1
            while right < len(height) - 1 and height[right + 1] >= height[right]:
                right += 1
            total += min(height[left], height[right]) - height[i]
            print(total)
        return total
