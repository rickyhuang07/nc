class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = set()
        def dfs (idx, cur):
            if idx == len(nums):
                a = cur.copy()
                a.sort()
                res.add(tuple(a))
                return
            cur.append(nums[idx])
            dfs(idx + 1, cur)
            cur.pop()
            dfs(idx + 1, cur)
        dfs(0, [])
        actualres = []
        for el in res:
            actualres.append(list(el))
        return actualres


        