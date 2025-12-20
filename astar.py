import time
import heapq

# ===== Maze Drawing (Small Maze) =====
# 0 -> free cell
# 1 -> wall

maze = [
    [0, 0, 1],
    [1, 0, 0],
    [0, 0, 0]
]

start = (0, 0)
goal = (2, 2)

# ===== Manhattan Distance Heuristic =====
def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

# ===== A* Algorithm =====
def astar(maze, start, goal):
    rows = len(maze)
    cols = len(maze[0])

    open_list = []
    heapq.heappush(open_list, (0, start))

    g_cost = {start: 0}
    parent = {}

    explored_nodes = 0
    start_time = time.time()

    while open_list:
        _, current = heapq.heappop(open_list)
        explored_nodes += 1

        if current == goal:
            path = []
            while current != start:
                path.append(current)
                current = parent[current]
            path.append(start)
            path.reverse()

            return {
                "path": path,
                "path_length": len(path),
                "explored_nodes": explored_nodes,
                "execution_time": time.time() - start_time
            }

        x, y = current
        for dx, dy in [(0,1), (1,0), (0,-1), (-1,0)]:
            nx, ny = x + dx, y + dy
            neighbor = (nx, ny)

            if 0 <= nx < rows and 0 <= ny < cols:
                if maze[nx][ny] == 0:
                    tentative_g = g_cost[current] + 1

                    if neighbor not in g_cost or tentative_g < g_cost[neighbor]:
                        g_cost[neighbor] = tentative_g
                        f_cost = tentative_g + manhattan(neighbor, goal)
                        parent[neighbor] = current
                        heapq.heappush(open_list, (f_cost, neighbor))

    return {
        "path": None,
        "path_length": 0,
        "explored_nodes": explored_nodes,
        "execution_time": time.time() - start_time
    }

# ===== Run A* =====
result = astar(maze, start, goal)

print("Path:", result["path"])
print("Path length:", result["path_length"])
print("Explored nodes:", result["explored_nodes"])
print("Execution time:", result["execution_time"])
