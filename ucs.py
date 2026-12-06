

import time
import heapq
from itertools import count

from jug_core import START, is_goal, successors, solution_exists


def build_path(parent, node):
    """Reconstruct the solution path from goal to start."""

    steps = []

    while parent[node] is not None:
        previous, action = parent[node]
        steps.append((action, node))
        node = previous

    steps.reverse()
    return steps


def ucs(cap1, cap2, target):
    """Find the least-cost solution using Uniform Cost Search."""

    started = time.perf_counter()

    if not solution_exists(cap1, cap2, target):
        elapsed = time.perf_counter() - started
        return [],  0, elapsed,None

    order = count()
    frontier = [(0, next(order), START)]

    best_cost = {START: 0}

    parent = {START: None}

    expanded = 0

    while frontier:

        current_cost, _, state = heapq.heappop(frontier)

        if current_cost != best_cost.get(state):
            continue

        expanded += 1

        if is_goal(state, target):
            elapsed = time.perf_counter() - started

            path = build_path(parent, state)

            return path, expanded, elapsed, current_cost

        for action, nxt, cost in successors(state, cap1, cap2):

            new_cost = current_cost + cost

            if new_cost < best_cost.get(nxt, float("inf")):

                best_cost[nxt] = new_cost
                parent[nxt] = (state, action)

                heapq.heappush(
                    frontier,
                    (new_cost, next(order), nxt)
                )

    elapsed = time.perf_counter() - started
    return [], expanded, elapsed, None


if __name__ == "__main__":

    cap1 = 4
    cap2 = 3
    target = 2

    path, expanded, elapsed, total_cost = ucs(
    cap1, cap2, target
)

    print("UCS - Water Jug Problem")
    print("-----------------------")

    if total_cost is not None:

        for action, state in path:
            print(action, "->", state)

        print("Steps:", len(path))
        print("Total Cost:", total_cost, "liters")

    else:
        print("No solution found.")

    print("Expanded Nodes:", expanded)
    print("Running Time:", round(elapsed * 1000, 3), "ms")
