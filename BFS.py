from collections import deque

# Maze representation
# S = Start, G = Goal, # = Wall, . = Free path
maze = [
    ['S', '.', '.', '#', '.'],
    ['#', '#', '.', '#', '.'],
    ['.', '.', '.', '.', '#'],
    ['.', '#', '#', '.', 'G']
]

rows = len(maze)
cols = len(maze[0])

# Find start and goal positions
for i in range(rows):
    for j in range(cols):
        if maze[i][j] == 'S':
            start = (i, j)
        if maze[i][j] == 'G':
            goal = (i, j)

def bfs(maze, start, goal):
    queue = deque([start])
    visited = set()
    parent = {}

    visited.add(start)

    while queue:
        current = queue.popleft()

        if current == goal:
            break

        x, y = current
        moves = [(-1,0), (1,0), (0,-1), (0,1)]

        for dx, dy in moves:
            nx, ny = x + dx, y + dy
            next_node = (nx, ny)

            if 0 <= nx < rows and 0 <= ny < cols:
                if maze[nx][ny] != '#' and next_node not in visited:
                    queue.append(next_node)
                    visited.add(next_node)
                    parent[next_node] = current

    # Reconstruct path
    path = []
    node = goal
    while node != start:
        path.append(node)
        node = parent.get(node)
        if node is None:
            print("No path found")
            return
    path.append(start)
    path.reverse()

    print("Path:", path)
    print("Steps:", len(path) - 1)
    print("Visited Nodes:", len(visited))

bfs(maze, start, goal)
