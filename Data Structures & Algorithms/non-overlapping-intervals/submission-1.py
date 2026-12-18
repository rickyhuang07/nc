class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        dp = [[-1] * len(intervals) for _ in range (len(intervals))]
        def dfs(cur, prev):
            if cur == len(intervals):
                return 0
            if prev == -1:
                res = min(1 + dfs(cur+1, prev), dfs(cur+1, cur))
                return res
            if dp[cur][prev] != -1:
                return dp[cur][prev]
            res = 1 + dfs(cur + 1, prev)
            if intervals[cur][0] >= intervals[prev][1]:
                res = min(res, dfs(cur + 1, cur))
            dp[cur][prev] = res
            return res
        return dfs(0, -1)