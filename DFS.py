import time

maze = [
    [0, 0, 1],
    [1, 0, 0],
    [0, 0, 0]
]

start = (0, 0)
goal = (2, 2)

def dfs(maze, start, goal):
    rows = len(maze)
    cols = len(maze[0])

    stack = [start]
    visited = set([start])
    parent = {}

    explored_nodes = 0
    start_time = time.time()

    while stack:
        current = stack.pop()
        explored_nodes += 1

        if current == goal:
            path = []
            while current != start:
                path.append(current)
                current = parent[current]
            path.append(start)
            path.reverse()

            end_time = time.time()
            return path, explored_nodes, end_time - start_time

        x, y = current
        for dx, dy in [(0,1), (1,0), (0,-1), (-1,0)]:
            nx, ny = x + dx, y + dy

            if 0 <= nx < rows and 0 <= ny < cols:
                if maze[nx][ny] == 0 and (nx, ny) not in visited:
                    visited.add((nx, ny))
                    parent[(nx, ny)] = current
                    stack.append((nx, ny))

    end_time = time.time()
    return None, explored_nodes, end_time - start_time


path, explored, exec_time = dfs(maze, start, goal)

print("Path:", path)
print("Path length:", len(path))
print("Explored nodes:", explored)
print("Execution time:", exec_time)
