from collections import deque

def OI_matrix(mat):
    if not mat:
        return []

    m, n = len(mat), len(mat[0])
    dist = [[float('inf')] * n for _ in range(m)]
    queue = deque()

    for r in range(m):
        for c in range(n):
            if mat[r][c] == 0:
                dist[r][c] = 0
                queue.append((r, c))

    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    while queue:
        r, c = queue.popleft()

        for dr, dc in directions:
            nr, nc = r + dr, c + dc

            if 0 <= nr < m and 0 <= nc < n:
                if dist[nr][nc] > dist[r][c] + 1:
                    dist[nr][nc] = dist[r][c] + 1
                    queue.append((nr, nc))

    return dist


if __name__ == "__main__":
    _in = [
        [0, 0, 0],
        [0, 1, 0],
        [1, 1, 1]
    ]

    out = [
        [0, 0, 0],
        [0, 1, 0],
        [1, 2, 1]
    ]

    assert OI_matrix(_in) == out
