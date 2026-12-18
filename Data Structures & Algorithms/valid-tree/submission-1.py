class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        #cycle detection
        graph = {i:[] for i in range (n)}
        for n1, n2 in edges:
            graph[n1].append(n2)
            graph[n2].append(n1)
        path = set()
        def dfs(node):
            if node in path:
                return False
            path.add(node)
            for nbrs in graph[node]:
                if nbrs == node:
                    continue
                if not dfs(nbrs):
                    return False
            return True
        if len(edges) > n - 1:
            return False
        for i in range (n):
            if not dfs(i):
                return False
        if len(visited) != n:
            return False
        return True