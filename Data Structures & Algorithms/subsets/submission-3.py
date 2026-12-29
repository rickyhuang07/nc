class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        # this is considering nums is sorted
        res = set() 
        susbset = []
        def dfs(i):
            if i >= len(nums):
                res.add(subset.copy())
                return
            subset.append(nums[i])
            dfs(i + 1)
            subset.pop()
            dfs(i + 1)
        dfs(0)
        return list(res)
            
        