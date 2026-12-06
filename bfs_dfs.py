import time
from collections import deque
from jug_core import START, is_goal, successors


def build_path(parent, node):
    steps = []
    while parent[node] is not None:
        previous, action = parent[node]
        steps.append((action, node))
        node = previous
    steps.reverse()
    return steps


def bfs(cap1, cap2, target):
    started = time.perf_counter()
    frontier = deque([START])
    explored = {START}
    parent = {START: None}
    expanded = 0

    while frontier:
        state = frontier.popleft()
        expanded += 1
        if is_goal(state, target):
            elapsed = time.perf_counter() - started
            return build_path(parent, state), expanded, elapsed

        for action, nxt, cost in successors(state, cap1, cap2):
            if nxt not in explored:
                explored.add(nxt)
                parent[nxt] = (state, action)
                frontier.append(nxt)

    elapsed = time.perf_counter() - started
    return [], expanded, elapsed


def dfs(cap1, cap2, target):
    started = time.perf_counter()
    frontier = [START]
    explored = set()
    parent = {START: None}
    expanded = 0

    while frontier:
        state = frontier.pop()
        if state in explored:
            continue
        explored.add(state)
        expanded += 1

        if is_goal(state, target):
            elapsed = time.perf_counter() - started
            return build_path(parent, state), expanded, elapsed

        for action, nxt, cost in successors(state, cap1, cap2):
            if nxt not in explored:
                parent[nxt] = (state, action)
                frontier.append(nxt)

    elapsed = time.perf_counter() - started
    return [], expanded, elapsed


if __name__ == "__main__":
    for target in (2, 1):
        for name, search in (("BFS", bfs), ("DFS", dfs)):
            path, expanded, elapsed = search(4, 3, target)
            print(name, "- target", target)
            for action, state in path:
                print("  ", action, "->", state)
            print("  steps:", len(path))
            print("  expanded:", expanded)
            print("  time:", round(elapsed * 1000, 3), "ms")
        print()