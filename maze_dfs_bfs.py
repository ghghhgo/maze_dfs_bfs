# 미로 찾기: 깊이 우선 탐색(DFS) vs 너비 우선 탐색(BFS) 비교
from collections import deque

# S: 출발, G: 도착, #: 벽, .: 길
MAZE = [
    "##########",
    "#S.....#.#",
    "#.##.#.#.#",
    "#.#..#...#",
    "#.#.####.#",
    "#...#....#",
    "###.#.##.#",
    "#...#..#G#",
    "#.###....#",
    "##########",
]

# 이동 방향: 오른쪽, 아래, 왼쪽, 위
DIRS = [(0, 1), (1, 0), (0, -1), (-1, 0)]

def find(ch):
    for r, row in enumerate(MAZE):
        for c, v in enumerate(row):
            if v == ch:
                return (r, c)

START, GOAL = find('S'), find('G')

def can_go(r, c):
    return 0 <= r < len(MAZE) and 0 <= c < len(MAZE[0]) and MAZE[r][c] != '#'

# 도착점에서 parent를 거꾸로 따라가 경로 만들기
def make_path(parent):
    path, cur = [], GOAL
    while cur is not None:
        path.append(cur)
        cur = parent[cur]
    return path[::-1]

# ---------- DFS: 스택 사용 (나중에 넣은 것부터 꺼냄) ----------
def dfs():
    stack = [START]
    parent = {START: None}
    visited_count = 0
    while stack:
        r, c = stack.pop()              # 가장 나중에 넣은 칸
        visited_count += 1
        if (r, c) == GOAL:
            return make_path(parent), visited_count
        for dr, dc in DIRS:
            nr, nc = r + dr, c + dc
            if can_go(nr, nc) and (nr, nc) not in parent:
                parent[(nr, nc)] = (r, c)
                stack.append((nr, nc))
    return None, visited_count

# ---------- BFS: 큐 사용 (먼저 넣은 것부터 꺼냄) ----------
def bfs():
    queue = deque([START])
    parent = {START: None}
    visited_count = 0
    while queue:
        r, c = queue.popleft()          # 가장 먼저 넣은 칸
        visited_count += 1
        if (r, c) == GOAL:
            return make_path(parent), visited_count
        for dr, dc in DIRS:
            nr, nc = r + dr, c + dc
            if can_go(nr, nc) and (nr, nc) not in parent:
                parent[(nr, nc)] = (r, c)
                queue.append((nr, nc))
    return None, visited_count

def show(path):
    grid = [list(row) for row in MAZE]
    for r, c in path[1:-1]:
        grid[r][c] = '*'
    for row in grid:
        print(' '.join(row))

if __name__ == "__main__":
    for name, fn in [("DFS (깊이 우선)", dfs), ("BFS (너비 우선)", bfs)]:
        path, count = fn()
        print(f"=== {name} ===")
        show(path)
        print(f"경로 길이: {len(path) - 1}칸 | 확인한 칸 수: {count}개\n")
