def dfs(graph, start):
    visited = set()
    order = []

    def _dfs(node): #재귀함수 자기 자신 다시 호출
        visited.add(node)
        order.append(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                _dfs(neighbor)

    _dfs(start)
    return order