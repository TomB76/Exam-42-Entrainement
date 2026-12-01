def py_graph_cycle_detector(graph: dict[int, list[int]]) -> bool:
    if not graph:
        return False
    white, gray, black = 0, 1, 2
    color = {}

    def dfs(node):
        color[node] = gray
        for neighbor in graph.get(node, []):
            state = color.get(neighbor, white)
            if state == gray:
                return True
            if state == white and dfs(neighbor):
                return True
        color[node] = black
        return False

    nodes = set(graph)
    for values in graph.values():
        nodes.update(values)
    for node in nodes:
        if color.get(node, white) == white and dfs(node):
            return True
    return False
