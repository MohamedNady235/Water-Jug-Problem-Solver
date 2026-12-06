
import time
from jug_core import START, is_goal, successors, solution_exists


def depth_limited_search(state, cap1, cap2, target, limit, path_states, expanded):
    """
    Perform Depth-Limited Search up to a given depth.
    """

    expanded[0] += 1

    if is_goal(state, target):
        return []

   
    if limit == 0:
        return None

    for action, nxt, cost in successors(state, cap1, cap2):

        if nxt not in path_states:

            path_states.add(nxt)

            result = depth_limited_search(
                nxt, cap1, cap2, target,
                limit - 1, path_states, expanded
            )

            if result is not None:
                return [(action, nxt)] + result

            path_states.remove(nxt)

    return None


def ids(cap1, cap2, target):

    started = time.perf_counter()
    total_expanded = 0


    if not solution_exists(cap1, cap2, target):
        elapsed = time.perf_counter() - started
        return [], total_expanded, elapsed

   
    max_depth = (cap1 + 1) * (cap2 + 1) - 1

  
    for depth in range(max_depth + 1):

        expanded = [0]

        path = depth_limited_search(
            START,
            cap1,
            cap2,
            target,
            depth,
            {START},
            expanded
        )

        total_expanded += expanded[0]

     
        if path is not None:
            elapsed = time.perf_counter() - started
            return path, total_expanded, elapsed

    elapsed = time.perf_counter() - started
    return [], total_expanded, elapsed



if __name__ == "__main__":

    cap1 = 4
    cap2 = 3
    target = 2

    path, expanded, elapsed = ids(cap1, cap2, target)

    print("IDS - Water Jug Problem")
    print("-----------------------")

    if path:
        for action, state in path:
            print(action, "->", state)

        print("Steps:", len(path))
    else:
        print("No solution found.")

    print("Expanded Nodes:", expanded)
    print("Running Time:", round(elapsed * 1000, 3), "ms")
