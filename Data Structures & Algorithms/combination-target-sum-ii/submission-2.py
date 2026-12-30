class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        candidates.sort()
        def dfs(i, cur, total):
            if total > target or i > len(candidates) - 1:
                return
            if total == target:
                res.append(cur)
                return
            cur.append(candidates[i])
            dfs(i + 1, cur, total + candidates[i])
            cur.pop()

        dfs(0, [], 0)
        return res
