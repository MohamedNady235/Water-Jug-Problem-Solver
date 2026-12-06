import tkinter as tk
from tkinter import ttk, messagebox

from jug_core import START, solution_exists, successors
from bfs_dfs import bfs, dfs
from ids import ids
from ucs import ucs as _ucs


def ucs(cap1, cap2, target):
    """ucs.py returns 4 values (path, expanded, elapsed, cost); the GUI needs 3."""
    path, expanded, elapsed, _cost = _ucs(cap1, cap2, target)
    return path, expanded, elapsed


def path_cost(path, cap1, cap2):
    """Total liters moved along a path (works for every algorithm)."""
    state, total = START, 0
    for action, nxt in path:
        for a, s, cost in successors(state, cap1, cap2):
            if a == action and s == nxt:
                total += cost
        state = nxt
    return total


# ---- Algorithms: each is f(cap1, cap2, target) -> (path, expanded, elapsed) ----
ALGOS = {"BFS": bfs, "DFS": dfs, "IDS": ids, "UCS": ucs}

# ---- Settings ----
W, H = 560, 380
WATER, GLASS, BG = "#3b9be8", "#555555", "#f7f9fc"
FRAMES = 20  # frames per move


class JugApp:
    def __init__(self, root):
        self.root = root
        root.title("Water Jug Problem")
        self.caps = (4, 3)
        self.target = 2
        self.path = [("Start", START)]   # list of (action, state)
        self.index = 0
        self.shown = [0.0, 0.0]          # water levels currently drawn
        self.action = ""                 # action being animated
        self.animating = False
        self.playing = False
        self.build_ui()
        self.draw()

    # ---------- 1) User interface ----------
    def build_ui(self):
        top = ttk.Frame(self.root, padding=6)
        top.pack(fill="x")
        self.e1, self.e2, self.et = (tk.StringVar(value=v) for v in ("4", "3", "2"))
        for text, var in (("Jug 1", self.e1), ("Jug 2", self.e2), ("Target", self.et)):
            ttk.Label(top, text=text).pack(side="left", padx=(6, 2))
            ttk.Entry(top, textvariable=var, width=5).pack(side="left")
        self.algo = tk.StringVar(value="BFS")
        ttk.Combobox(top, textvariable=self.algo, values=list(ALGOS), width=6,
                     state="readonly").pack(side="left", padx=8)
        ttk.Button(top, text="Solve", command=self.solve).pack(side="left")
        ttk.Button(top, text="Compare all", command=self.compare).pack(side="left", padx=4)

        self.canvas = tk.Canvas(self.root, width=W, height=H, bg=BG, highlightthickness=0)
        self.canvas.pack()

        bar = ttk.Frame(self.root, padding=6)
        bar.pack(fill="x")
        self.btn_play = ttk.Button(bar, text="Play", command=self.toggle_play)
        self.btn_play.pack(side="left")
        ttk.Button(bar, text="Next", command=self.next_step).pack(side="left", padx=4)
        ttk.Button(bar, text="Reset", command=self.reset).pack(side="left")
        ttk.Label(bar, text="Speed").pack(side="left", padx=(12, 2))
        self.speed = tk.IntVar(value=25)  # ms per frame (smaller = faster)
        ttk.Scale(bar, from_=60, to=5, variable=self.speed, length=120).pack(side="left")

        self.info = ttk.Label(self.root, text="", padding=6, justify="left")
        self.info.pack(fill="x")
        self.steps = tk.Listbox(self.root, height=6)
        self.steps.pack(fill="x", padx=6, pady=(0, 6))

    # ---------- 2) Drawing the jugs ----------
    def draw(self):
        c = self.canvas
        c.delete("all")
        unit = 260 / max(self.caps)        # same pixels-per-liter for both jugs
        base, jug_w = H - 50, 110
        xs = (130, 330)
        parts = {}
        for i in (0, 1):
            x, h = xs[i], self.caps[i] * unit
            water = self.shown[i] * unit
            c.create_rectangle(x, base - water, x + jug_w, base, fill=WATER, width=0)
            c.create_rectangle(x, base - h, x + jug_w, base, outline=GLASS, width=4)
            for L in range(1, self.caps[i] + 1):   # liter marks
                y = base - L * unit
                c.create_line(x, y, x + 12, y, fill=GLASS)
                c.create_text(x - 12, y, text=str(L), fill=GLASS, font=("Arial", 9))
            c.create_text(x + jug_w / 2, base + 18, font=("Arial", 12, "bold"),
                          text=f"Jug {i + 1} ({self.caps[i]}L): {self.shown[i]:.1f}")
            parts[i] = (x, base - h, water, base)
        self.draw_stream(parts, base)

    def draw_stream(self, parts, base):
        """Small effect that shows what the current move is doing."""
        if not self.animating:
            return
        a, c = self.action, self.canvas
        if a.startswith("Fill"):
            x, top, water, _ = parts[int(a[-1]) - 1]
            c.create_line(x + 55, top - 40, x + 55, base - water, fill=WATER, width=5)
        elif a.startswith("Empty"):
            x = parts[int(a[-1]) - 1][0]
            c.create_line(x + 55, base, x + 55, base + 14, fill=WATER, width=5)
        elif a.startswith("Pour"):
            src, dst = int(a[5]) - 1, int(a[-1]) - 1
            sx, stop = parts[src][0], parts[src][1]
            dx, _, dwater, _ = parts[dst]
            side = 110 if src == 0 else 0     # pour from the edge facing the other jug
            c.create_line(sx + side, stop, dx + 55, stop, dx + 55, base - dwater,
                          fill=WATER, width=5)

    # ---------- 3) Animation: slide both levels from old state to new state ----------
    def animate(self, idx, done=None):
        self.animating = True
        self.action, end = self.path[idx]
        start = list(self.shown)

        def frame(i):
            t = i / FRAMES
            self.shown = [start[k] + (end[k] - start[k]) * t for k in (0, 1)]
            self.draw()
            if i < FRAMES:
                self.root.after(int(self.speed.get()), frame, i + 1)
            else:
                self.animating = False
                self.draw()
                if done:
                    done()
        frame(0)

    # ---------- 4) Playing the solution ----------
    def next_step(self, done=None):
        if self.animating or self.index >= len(self.path) - 1:
            return
        self.index += 1
        self.steps.selection_clear(0, "end")
        self.steps.selection_set(self.index)
        self.steps.see(self.index)
        self.animate(self.index, done)
        a, b = self.path[self.index][1]
        if self.index == len(self.path) - 1 and self.target in (a, b):
            self.info.config(text=self.info.cget("text") + "\nGoal reached!")

    def tick(self):
        if not self.playing:
            return
        if self.index >= len(self.path) - 1:
            self.stop()
        elif self.animating:
            self.root.after(100, self.tick)
        else:
            self.next_step(lambda: self.root.after(250, self.tick))

    def stop(self):
        self.playing = False
        self.btn_play.config(text="Play")

    def toggle_play(self):
        if self.playing:
            self.stop()
            return
        if self.index >= len(self.path) - 1:
            self.reset()
        self.playing = True
        self.btn_play.config(text="Pause")
        self.tick()

    def reset(self):
        self.stop()
        self.index, self.animating, self.action = 0, False, ""
        self.shown = [float(v) for v in self.path[0][1]]
        self.steps.selection_clear(0, "end")
        self.draw()

    # ---------- 5) Reading input, running algorithms, statistics ----------
    def read_input(self):
        try:
            c1, c2, t = int(self.e1.get()), int(self.e2.get()), int(self.et.get())
        except ValueError:
            messagebox.showerror("Error", "Please enter whole numbers only.")
            return None
        if c1 <= 0 or c2 <= 0 or t < 0:
            messagebox.showerror("Error", "Capacities must be > 0 and target >= 0.")
            return None
        if not solution_exists(c1, c2, t):
            messagebox.showinfo("No solution", "No solution exists for these values.")
            return None
        return c1, c2, t

    def solve(self):
        data = self.read_input()
        if not data:
            return
        c1, c2, t = data
        name = self.algo.get()
        path, expanded, elapsed = ALGOS[name](c1, c2, t)
        self.caps, self.target = (c1, c2), t
        self.path = [("Start", START)] + path
        self.steps.delete(0, "end")
        for n, (action, state) in enumerate(self.path):
            self.steps.insert("end", f"{n}. {action} -> {state}")
        self.info.config(text=f"{name}: {len(path)} steps | cost {path_cost(path, c1, c2)} L"
                              f" | {expanded} nodes expanded | {elapsed * 1000:.3f} ms")
        self.reset()

    def compare(self):
        data = self.read_input()
        if not data:
            return
        lines = ["Algorithm   Steps   Cost(L)   Expanded   Time (ms)"]
        for name, fn in ALGOS.items():
            path, expanded, elapsed = fn(*data)
            lines.append(f"{name:<11} {len(path):<7} {path_cost(path, *data[:2]):<9} "
                         f"{expanded:<10} {elapsed * 1000:.3f}")
        messagebox.showinfo("Comparison", "\n".join(lines))


if __name__ == "__main__":
    root = tk.Tk()
    JugApp(root)
    root.mainloop()
