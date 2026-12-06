
# 💧 Water Jug Problem Solver

An Artificial Intelligence project that solves the classic Water Jug Problem using four uninformed search algorithms, with a graphical user interface and water animation.

## 📌 Project Overview

The Water Jug Problem is a classic AI search problem. The goal is to measure a specific amount of water using two jugs with different capacities and a set of allowed operations.

This project provides an interactive application that allows users to enter jug capacities, specify a target amount, select a search algorithm, and visualize the solution.

## 🎯 Implemented Algorithms

- **Breadth-First Search (BFS):** Finds a solution using level-by-level exploration.
- **Depth-First Search (DFS):** Explores one path deeply before backtracking.
- **Iterative Deepening Search (IDS):** Repeatedly performs depth-limited search with increasing depth limits.
- **Uniform Cost Search (UCS):** Finds a solution based on the lowest cumulative action cost.

## ⚙️ Available Operations

The application supports six operations:

1. Fill Jug 1.
2. Fill Jug 2.
3. Empty Jug 1.
4. Empty Jug 2.
5. Pour water from Jug 1 to Jug 2.
6. Pour water from Jug 2 to Jug 1.

## 🖥️ Graphical User Interface

The application includes:

- Jug capacity and target input.
- Algorithm selection.
- Solution visualization.
- Water animation.
- Play and Pause controls.
- Next step and Reset controls.
- Algorithm performance comparison.

## 📂 Project Structure

```text
Water-Jug-Problem-Solver/
│
├── bfs_dfs.py
├── gui.py
├── ids.py
├── jug_core.py
├── ucs.py
└── Water_Jug_Problem_Full_Project_Report_CLEAN.pdf
```

## 🚀 How to Run

1. Make sure Python is installed.
2. Download or clone this repository.
3. Open a terminal in the project directory.
4. Run the following command:

```bash
python gui.py
```

## 📊 Performance Evaluation

The project compares the implemented algorithms based on:

- Number of expanded nodes.
- Execution time.
- Number of solution steps.
- Total solution cost.

## 👥 Team Members & Contributions

| Student Name | Student ID | Contribution |
|---|---|---|
| Yasmin Ahmed | 240100100 | User input, state representation, and implementation of the six actions. |
| Hager Hussein | 240100179 | Implementation of BFS and DFS algorithms. |
| Mohamed Nady Mousa | 240100427 | Implementation of IDS and UCS algorithms. |
| Noha Rabie Khalifa | 240100404 | GUI design and water animation. |
| Mostafa Amr Ahmed | 240100024 | Algorithm testing, performance comparison, and project integration. |

## 🎓 Course Project

**Artificial Intelligence**

**Project:** Water Jug Problem Solver
