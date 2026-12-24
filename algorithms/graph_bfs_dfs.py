from collections import deque


def bfs(graph: dict[str, list[str]], start: str) -> list[str]:
    visited = set()
    queue = deque([start])
    visited.add(start)
    order = []

    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order


def dfs(graph: dict[str, list[str]], start: str) -> list[str]:
    visited = set()
    order = []

    def _dfs(node: str):
        visited.add(node)
        order.append(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                _dfs(neighbor)

    _dfs(start)
    return order


def dfs_iterative(graph: dict[str, list[str]], start: str) -> list[str]:
    visited = set()
    stack = [start]
    order = []

    while stack:
        node = stack.pop()
        if node not in visited:
            visited.add(node)
            order.append(node)
            for neighbor in reversed(graph[node]):
                if neighbor not in visited:
                    stack.append(neighbor)
    return order


if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B", "F"],
        "F": ["C", "E"],
    }
    print(f"BFS from A: {bfs(graph, 'A')}")
    print(f"DFS from A: {dfs(graph, 'A')}")
    print(f"DFS iterative from A: {dfs_iterative(graph, 'A')}")
