class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = set()
        candidates.sort()
        def dfs(idx, cur, total):
            if total == target:
                res.append(tuple(cur.copy()))
                return
            for i in range (idx + 1, len(candidates)):
                if total + candidates[i] > target:
                    break
                cur.append(candidates[i])
                dfs(i, cur, total + candidates[i])
                cur.pop()

        dfs(-1, [], 0)   
        actualres = []
        for tup in res:
            actualres.append(list(tup))
        return actualres
