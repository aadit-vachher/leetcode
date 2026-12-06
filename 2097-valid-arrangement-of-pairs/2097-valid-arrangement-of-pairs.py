class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        graph = defaultdict(list)
        deg = defaultdict(int)


        for start, end in pairs:
            graph[start].append(end)
            deg[start] += 1  
            deg[end] -= 1    

        node = pairs[0][0] 
        for node in deg:
            if deg[node] == 1:
                node = node
                break

        path = []
        def dfs(curr):
            while graph[curr]:
                nextNode = graph[curr].pop()
                dfs(nextNode)
                path.append((curr, nextNode))

        dfs(node)
        return path[::-1]