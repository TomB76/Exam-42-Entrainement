def island_matrix_counter(matrix: list[list[str]]) -> int:
    if not matrix or not matrix[0]:
        return 0
    rows = len(matrix)
    cols = len(matrix[0])
    visited = set()
    count = 0

    def explore(start_row, start_col):
        stack = [(start_row, start_col)]
        visited.add((start_row, start_col))
        while stack:
            row, col = stack.pop()
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = row + dr, col + dc
                if (0 <= nr < rows and 0 <= nc < cols
                        and (nr, nc) not in visited
                        and matrix[nr][nc] == "1"):
                    visited.add((nr, nc))
                    stack.append((nr, nc))

    for row in range(rows):
        for col in range(cols):
            if matrix[row][col] == "1" and (row, col) not in visited:
                count += 1
                explore(row, col)
    return count
