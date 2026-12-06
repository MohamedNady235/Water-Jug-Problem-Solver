from math import gcd

START = (0, 0)


def get_input():
    """Ask the user for cap1, cap2, target (integers only)."""
    while True:
        try:
            cap1 = int(input("Capacity of jug 1: "))
            cap2 = int(input("Capacity of jug 2: "))
            target = int(input("Target amount: "))
            if cap1 > 0 and cap2 > 0 and target >= 0:
                return cap1, cap2, target
            print("Capacities must be > 0 and target >= 0.")
        except ValueError:
            print("Please enter whole numbers only.")


def is_goal(state, target):
    return state[0] == target or state[1] == target


def solution_exists(cap1, cap2, target):
    return target <= max(cap1, cap2) and target % gcd(cap1, cap2) == 0


def successors(state, cap1, cap2):
    """Return a list of (action, new_state, cost). cost = liters moved."""
    a, b = state
    pour12 = min(a, cap2 - b)   # how much can go from jug 1 to jug 2
    pour21 = min(b, cap1 - a)   # how much can go from jug 2 to jug 1
    moves = [
        ("Fill jug 1",   (cap1, b), cap1 - a),
        ("Fill jug 2",   (a, cap2), cap2 - b),
        ("Empty jug 1",  (0, b),    a),
        ("Empty jug 2",  (a, 0),    b),
        ("Pour 1 -> 2",  (a - pour12, b + pour12), pour12),
        ("Pour 2 -> 1",  (a + pour21, b - pour21), pour21),
    ]
    # keep only moves that actually change the state
    return [m for m in moves if m[1] != state]


if __name__ == "__main__":
    c1, c2, t = get_input()
    if not solution_exists(c1, c2, t):
        print("No solution exists.")
    else:
        print("Solution exists. Successors of (0, 0):")
        for action, s, cost in successors(START, c1, c2):
            print(f"  {action:12s} -> {s}  cost={cost}")
