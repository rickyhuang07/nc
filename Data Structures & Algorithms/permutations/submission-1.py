class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        def dfs(cur, rem):
            if len(cur) == len(nums):
                res.append(cur)
                return
            for num in rem:
                cur.append(num)
                temp = rem.copy()
                temp.remove(num)
                dfs(cur, temp)
                cur.pop()
        a = nums.copy()
        dfs([], a)
        return res
        