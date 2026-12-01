from collections import deque


def word_ladder(start: str, end: str, sentence: list[str]) -> int:
    words = set(sentence)
    if start == end:
        return 1
    if end not in words:
        return 0
    queue = deque([(start, 1)])
    visited = {start}
    while queue:
        word, distance = queue.popleft()
        for candidate in words:
            if candidate in visited or len(candidate) != len(word):
                continue
            differences = sum(a != b for a, b in zip(word, candidate))
            if differences != 1:
                continue
            if candidate == end:
                return distance + 1
            visited.add(candidate)
            queue.append((candidate, distance + 1))
    return 0
