class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        res = 0
        pre = []
        post = []
        for i in range(len(heights)):
            if i == 0 or i == len(heights) - 1:
                pre.append(0)
            elif heights[i - 1] >= heights[i]:
                pre.append(1 + pre[i - 1])
            else:
                pre.append(0)
        for i in range(len(heights) - 1, -1, -1):
            if i == 0 or i == len(heights) - 1:
                post.append(0)
            elif heights[i + 1] >= heights[i]:
                post.append(1 + post[len(heights) - 2 - i])
            else:
                post.append(0)
        
        for i in range (len(heights)):
            count = 1 + pre[i] + post[len(heights - 1 - i)]
            height = heights[i]
            res = max(res, count * height)
        return res

        


        