DIRECTIONS = [
    (1, 0, "H"),
    (-1, 0, "H-"),
    (0, 1, "V"),
    (0, -1, "V-"),
    (1, 1, "D1"),
    (-1, -1, "D1-"),
    (-1, 1, "D2"),
    (1, -1, "D2-"),
]


def prism_detector(grid: list[str], pattern: str):
    if not grid or not pattern:
        return []
    result = []
    for y, row in enumerate(grid):
        for x in range(len(row)):
            for dx, dy, code in DIRECTIONS:
                matches = True
                for offset, char in enumerate(pattern):
                    nx = x + dx * offset
                    ny = y + dy * offset
                    if (ny < 0 or ny >= len(grid)
                            or nx < 0 or nx >= len(grid[ny])
                            or grid[ny][nx] != char):
                        matches = False
                        break
                if matches:
                    result.append((x, y, code))
    return result
