from collections import deque
import time

# ===== Maze Drawing (Representation) =====
# 0 -> free cell
# 1 -> wall

maze = [
    [0, 0, 1],
    [1, 0, 0],
    [0, 0, 0]
]

start = (0, 0)
goal = (2, 2)

# ===== BFS Algorithm =====
def bfs(maze, start, goal):
    rows = len(maze)
    cols = len(maze[0])

    queue = deque([start])
    visited = set([start])
    parent = {}

    explored_nodes = 0
    start_time = time.time()

    while queue:
        current = queue.popleft()
        explored_nodes += 1

        if current == goal:
            path = []
            while current != start:
                path.append(current)
                current = parent[current]
            path.append(start)
            path.reverse()

            end_time = time.time()
            return {
                "path": path,
                "path_length": len(path),
                "explored_nodes": explored_nodes,
                "execution_time": end_time - start_time
            }

        x, y = current
        for dx, dy in [(0,1), (1,0), (0,-1), (-1,0)]:
            nx, ny = x + dx, y + dy

            if 0 <= nx < rows and 0 <= ny < cols:
                if maze[nx][ny] == 0 and (nx, ny) not in visited:
                    visited.add((nx, ny))
                    parent[(nx, ny)] = current
                    queue.append((nx, ny))

    end_time = time.time()
    return {
        "path": None,
        "path_length": 0,
        "explored_nodes": explored_nodes,
        "execution_time": end_time - start_time
    }

# ===== Run BFS =====
result = bfs(maze, start, goal)

print("Path:", result["path"])
print("Path length:", result["path_length"])
print("Explored nodes:", result["explored_nodes"])
print("Execution time:", result["execution_time"])
