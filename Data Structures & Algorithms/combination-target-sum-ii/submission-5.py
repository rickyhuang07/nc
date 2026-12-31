class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        candidates.sort()
        def dfs(idx, cur, total):
            if total > target:
                return
            if total == target:
                res.append(cur.copy())
                return
            for i in range (idx + 1, len(candidates)):
                if total + candidates[i] > target:
                    break
                cur.append(candidates[i])
                dfs(i, cur, total + candidates[i])
                cur.pop()

        dfs(0, [], 0)   
        return res
