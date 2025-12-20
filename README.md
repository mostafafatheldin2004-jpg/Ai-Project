# Maze Pathfinding Problem – AI Search Algorithms Project

## 1. Introduction

This project focuses on solving a maze pathfinding problem using classical Artificial Intelligence search algorithms. The objective is to compare **uninformed search algorithms** (BFS and DFS) with an **informed search algorithm** (A*) in terms of efficiency and optimality.

The maze is represented as a two-dimensional grid, and the task is to find the shortest path from a fixed start point to a fixed goal point while avoiding obstacles (walls).

---

## 2. Maze Description

* **Maze size:** 20 × 20 grid
* **Cell representation:**

  * `0` → Free cell (walkable)
  * `1` → Wall (blocked cell)
* **Start position:** (0, 0)
* **Goal position:** (19, 19)
* **Allowed movements:**

  * Up
  * Down
  * Left
  * Right
* **Movement cost:**

  * All moves have equal cost = 1

Since diagonal movement is not allowed, the problem naturally fits grid-based pathfinding using Manhattan distance.


## 3. Implemented Algorithms

The following search algorithms were implemented and evaluated:

### 3.1 Breadth-First Search (BFS)

* Explores the maze level by level.
* Guarantees the shortest path in an unweighted grid.
* Explores a large number of nodes because it does not use any heuristic.

### 3.2 Depth-First Search (DFS)

* Explores one path as deep as possible before backtracking.
* Does **not** guarantee the shortest path.
* Usually explores fewer nodes initially but may get stuck in long or inefficient paths.

### 3.3 A* Search Algorithm

* An informed search algorithm that uses a heuristic function to guide the search toward the goal.
* Combines actual cost and estimated cost to select the best node to explore next.


## 4. A* Algorithm Details

A* uses the following cost functions:

* **g(n):** Actual cost from the start node to node *n*
* **h(n):** Estimated cost from node *n* to the goal
* **f(n):** Total estimated cost

[ f(n) = g(n) + h(n) ]

### Heuristic Function

The heuristic used in this project is **Manhattan Distance**:

[ h(n) = |x_1 - x_2| + |y_1 - y_2| ]

Where:

* ((x_1, y_1)) is the current cell
* ((x_2, y_2)) is the goal cell

This heuristic is suitable because:

* Movement is allowed only in four directions
* It never overestimates the actual path cost


## 5. Characteristics of A*

* **Informed search:** Uses heuristic knowledge to guide the search
* **Optimal:** Always finds the shortest path when the heuristic is admissible
* **Complete:** Guaranteed to find a solution if one exists
* **Admissible heuristic:** Manhattan distance never overestimates the true cost

As a result, A* guarantees finding the optimal (shortest) path in the maze.


## 6. Heuristic Effectiveness Analysis

The Manhattan distance heuristic significantly improves search efficiency in the 20 × 20 maze. Although it does not directly consider walls, it provides a strong directional guide toward the goal.

Compared to BFS and DFS:

* A* explores fewer unnecessary nodes
* The search is more focused toward the target
* Execution time is generally lower

This makes A* more efficient while still guaranteeing optimality.


## 7. Performance Evaluation Metrics

Each algorithm was evaluated using the following criteria:

1. **Path length** – Number of steps from start to goal
2. **Number of explored nodes** – Total visited cells during the search
3. **Execution time** – Time required to find the solution

These metrics clearly show the advantage of heuristic-based search (A*) over uninformed search methods (BFS and DFS).


## 8. Visualization

* **Blue cells:** Explored nodes
* **Red path:** Final path found by the algorithm
* **Start cell:** Highlighted with a unique color
* **Goal cell:** Highlighted with a unique color

The visualization helps illustrate how each algorithm explores the maze differently.


## 9. Conclusion

This project demonstrates how different AI search algorithms perform on the same maze problem. While BFS guarantees the shortest path and DFS explores deeply without guarantees, A* achieves the best balance between efficiency and optimality.

By using an admissible heuristic such as Manhattan distance, A* significantly reduces the number of explored nodes and execution time while still finding the shortest path. This makes A* the most effective algorithm for grid-based maze pathfinding problems.


## 10. Notes

* All moves have equal cost (cost = 1)
* Walls are blocked and do not have traversal costs
* The maze is static and deterministic

