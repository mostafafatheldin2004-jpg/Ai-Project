════════════════════════════════════════════════════
🧠 Maze Pathfinding Problem – AI Search Algorithms
════════════════════════════════════════════════════

────────────────────────────────────────────
📌 1. Introduction
────────────────────────────────────────────
This project focuses on solving a maze pathfinding problem using classical
Artificial Intelligence search algorithms on a small 3 × 3 maze.

The objective is to find the shortest path from a predefined start cell
to a predefined goal cell while avoiding walls, and to compare the
performance of uninformed search algorithms (BFS and DFS) with an
informed search algorithm (A*).

────────────────────────────────────────────
🧩 2. Maze Description (3 × 3 Grid)
────────────────────────────────────────────
• Maze size: 3 × 3 grid

• Cell representation:
   ▸ 0 → Free cell (walkable)
   ▸ 1 → Wall (blocked cell)

• Start position: (0, 0)
• Goal position: (2, 2)

• Allowed movements:
   ↑ Up   ↓ Down   ← Left   → Right

• Movement cost:
   ▸ All moves have equal cost = 1

Since diagonal movement is not allowed, Manhattan distance is an
appropriate heuristic for grid-based pathfinding in this maze.

────────────────────────────────────────────
⚙️ 3. Implemented Algorithms
────────────────────────────────────────────
The following search algorithms were implemented and tested on the same
3 × 3 maze configuration:

🔹 3.1 Breadth-First Search (BFS)
• Explores the maze level by level starting from the start cell
• Guarantees the shortest path in an unweighted grid
• Explores unnecessary nodes due to lack of heuristic guidance

🔹 3.2 Depth-First Search (DFS)
• Explores one path as deeply as possible before backtracking
• Does not guarantee the shortest path
• The resulting path depends on the exploration order

🔹 3.3 A* Search Algorithm
• Informed search algorithm
• Uses a heuristic function to guide the search toward the goal
• Combines actual cost and estimated cost to prioritize nodes closer
  to the target

────────────────────────────────────────────
🧮 4. A* Algorithm Details
────────────────────────────────────────────
For each node n in the 3 × 3 maze, A* computes:

• g(n): Actual cost from the start cell to node n
• h(n): Estimated cost from node n to the goal cell
• f(n): Total estimated cost

   f(n) = g(n) + h(n)

────────────────────────────────────────────
📐 Heuristic Function (Manhattan Distance)
────────────────────────────────────────────
The heuristic used in this project is Manhattan Distance:

   h(n) = |x₁ − x₂| + |y₁ − y₂|

Where:
• (x₁, y₁) → current cell
• (x₂, y₂) → goal cell (2, 2)

This heuristic is suitable for the 3 × 3 maze because:
• Movement is restricted to four directions
• It never overestimates the actual shortest path cost

────────────────────────────────────────────
⭐ 5. Characteristics of A*
────────────────────────────────────────────
• Informed search: Uses heuristic knowledge
• Optimal: Always finds the shortest path
• Complete: Guaranteed to find a solution if one exists
• Admissible heuristic: Manhattan distance ensures correctness

As a result, A* guarantees finding the optimal (shortest) path from
(0, 0) to (2, 2).

────────────────────────────────────────────
📊 6. Heuristic Effectiveness Analysis
────────────────────────────────────────────
In the 3 × 3 maze, Manhattan distance efficiently guides the search
toward the goal.

Compared to BFS and DFS:
• A* explores fewer unnecessary cells
• The search is more focused
• Execution time is minimal due to the small maze size

────────────────────────────────────────────
📈 7. Performance Evaluation Metrics
────────────────────────────────────────────
Each algorithm was evaluated on the same 3 × 3 maze using:

• Path length – Number of steps from (0, 0) to (2, 2)
• Number of explored nodes – Total visited cells
• Execution time – Time required to find a solution

────────────────────────────────────────────
🎨 8. Visualization
────────────────────────────────────────────
• Blue cells → Explored nodes
• Red path → Final path from start to goal
• Start cell (0, 0) → Highlighted with a unique color
• Goal cell (2, 2) → Highlighted with a unique color

────────────────────────────────────────────
🏁 9. Conclusion
────────────────────────────────────────────
This project demonstrates how different AI search algorithms behave on
a small 3 × 3 maze.

While BFS guarantees the shortest path and DFS explores deeply without
optimality guarantees, A* achieves the best balance between efficiency
and optimality.

By using Manhattan distance as an admissible heuristic, A* successfully
finds the shortest path with minimal exploration.

────────────────────────────────────────────
📝 10. Notes
────────────────────────────────────────────
• All moves have equal cost (cost = 1)
• Walls are blocked and cannot be traversed
• The maze environment is static and deterministic

