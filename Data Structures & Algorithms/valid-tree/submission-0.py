class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        #cycle detection
        graph = {i:[] for i in range (n)}
        for n1, n2 in edges:
            graph[n1].append(n2)
            graph[n2].append(n1)
        path = set()
        def dfs(node):
            if graph[node] == []:
                return True
            if node in path:
                return False
            path.add(node)
            for nbrs in graph[node]:
                graph[nbrs].remove(node)
                if not dfs(nbrs):
                    return False
            path.remove(node)
            graph[node] = []
            return True
            
        for i in range (n):
            if not dfs(i):
                return False
        return True