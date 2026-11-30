class Solution:
    def buildMatrix(self, k: int, rowConditions: List[List[int]], colConditions: List[List[int]]) -> List[List[int]]:
        # visited: 0 -> not been seen yet, 1 -> seen but not finised
        # 2 -> completed
        def dfs(u: int, adjList: list[list[int]], visited: list[int],
                finList: list[int]):
            if visited[u] == 1:
                return False
            elif visited[u] == 2:
                return True

            visited[u] = 1

            for v in adjList[u]:
                if not dfs(v, adjList, visited, finList):
                    return False

            visited[u] = 2
            finList.append(u)
            return True

        def createAdjList(conditions: list[list[int]]):
            adjList = [[] for _ in range(k)]

            for v, u in conditions:
                adjList[u - 1].append(v - 1)
            
            return adjList
        

        rowFinList = []
        adjList = createAdjList(rowConditions)
        visited = [0] * k

        for u in range(k):
            if not dfs(u, adjList, visited, rowFinList):
                return []
        
        colFinList = []
        visited = [0] * k
        adjList = createAdjList(colConditions)

        for u in range(k):
            if not dfs(u, adjList, visited, colFinList):
                return []

        indices = [[] for _ in range(k)]

        for i, u in enumerate(rowFinList):
            indices[u].append(i)
        
        for i, u in enumerate(colFinList):
            indices[u].append(i)
        
        res = [[0] * k for _ in range(k)]

        for i in range(k):
            res[indices[i][0]][indices[i][1]] = i + 1

        return res

