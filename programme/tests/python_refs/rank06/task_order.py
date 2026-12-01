import heapq


def task_order(n: int, prereqs: list[list[int]]) -> list[int]:
    graph = [[] for _ in range(n)]
    indegree = [0] * n
    for task, prerequisite in prereqs:
        if 0 <= task < n and 0 <= prerequisite < n:
            graph[prerequisite].append(task)
            indegree[task] += 1
    ready = [task for task in range(n) if indegree[task] == 0]
    heapq.heapify(ready)
    result = []
    while ready:
        task = heapq.heappop(ready)
        result.append(task)
        for dependent in graph[task]:
            indegree[dependent] -= 1
            if indegree[dependent] == 0:
                heapq.heappush(ready, dependent)
    return result if len(result) == n else []
