def bridge_finder(graph: dict[int, list[int]]) -> list[tuple[int, int]]:
    if not graph:
        return []
    nodes = set(graph)
    for neighbors in graph.values():
        nodes.update(neighbors)
    discovery = {}
    low = {}
    bridges = []
    timer = 0

    def dfs(node, parent):
        nonlocal timer
        discovery[node] = low[node] = timer
        timer += 1
        for neighbor in graph.get(node, []):
            if neighbor == parent:
                continue
            if neighbor not in discovery:
                dfs(neighbor, node)
                low[node] = min(low[node], low[neighbor])
                if low[neighbor] > discovery[node]:
                    bridges.append((min(node, neighbor), max(node, neighbor)))
            else:
                low[node] = min(low[node], discovery[neighbor])

    for node in nodes:
        if node not in discovery:
            dfs(node, None)
    return sorted(bridges)
