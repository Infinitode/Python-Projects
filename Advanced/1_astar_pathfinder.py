"""Compare A* search with Dijkstra and greedy best-first on a weighted grid.

Given a grid where every cell has a terrain cost, we want the cheapest route
from a start cell to a goal cell, moving in four directions. Three informed
searches are implemented with one shared priority-queue skeleton:

* Dijkstra  -- cost so far only. Correct, but explores in every direction.
* A*        -- cost so far plus a heuristic. Correct with an admissible
               heuristic, and explores far fewer cells.
* Greedy    -- heuristic only. Fast, but not guaranteed to be optimal.

The heuristic is the octile distance scaled by the cheapest possible terrain
cost, which never overestimates the real cost -- the property that makes A*
safe.

Run with:
    python Advanced/1_astar_pathfinder.py --size 25 --seed 3
    python Advanced/1_astar_pathfinder.py --size 40 --terrain 0.3 --output path.png
    python Advanced/1_astar_pathfinder.py --algorithm astar --show-path
    python Advanced/1_astar_pathfinder.py --test

Only the Python standard library is used.
"""

import argparse
import heapq
import random
import struct
import sys
import time
import zlib

# Terrain: character -> (movement cost, RGB colour for the PNG export)
TERRAIN = {
    ".": (1, (232, 236, 244)),   # plains
    ",": (3, (196, 216, 160)),   # grass
    "~": (6, (120, 168, 224)),   # water
    "^": (12, (110, 96, 88)),    # mountain
    "#": (None, (28, 32, 44)),   # wall -- impassable
}

NEIGHBOURS = ((1, 0), (-1, 0), (0, 1), (0, -1))


class Grid:
    """A weighted grid of terrain characters."""

    def __init__(self, rows):
        if not rows or not rows[0]:
            raise ValueError("grid must not be empty")
        width = len(rows[0])
        if any(len(row) != width for row in rows):
            raise ValueError("all rows must have the same length")
        self.rows = [list(row) for row in rows]
        self.height = len(self.rows)
        self.width = width

    def cost(self, pos):
        """Movement cost of entering pos, or None if it is a wall."""
        row, col = pos
        char = self.rows[row][col]
        if char not in TERRAIN:
            raise ValueError("unknown terrain character: {!r}".format(char))
        return TERRAIN[char][0]

    def passable(self, pos):
        row, col = pos
        if not (0 <= row < self.height and 0 <= col < self.width):
            return False
        return self.cost(pos) is not None

    def neighbours(self, pos):
        row, col = pos
        for dr, dc in NEIGHBOURS:
            candidate = (row + dr, col + dc)
            if self.passable(candidate):
                yield candidate

    def min_cost(self):
        """Cheapest terrain cost on the grid (used to keep the heuristic safe)."""
        costs = [cost for cost, _ in TERRAIN.values() if cost]
        return min(costs)


def octile_heuristic(a, b, scale=1):
    """Distance that assumes diagonal moves cost sqrt(2) (still admissible)."""
    dr = abs(a[0] - b[0])
    dc = abs(a[1] - b[1])
    return (max(dr, dc) + (2 ** 0.5 - 1) * min(dr, dc)) * scale


def manhattan_heuristic(a, b, scale=1):
    """Four-direction distance, multiplied by the cheapest terrain cost."""
    return (abs(a[0] - b[0]) + abs(a[1] - b[1])) * scale


def search(grid, start, goal, algorithm="astar", heuristic=manhattan_heuristic):
    """Run a graph search and return a dict describing the result.

    The result contains the path (or None), its cost, how many cells were
    visited, the peak frontier size, and the elapsed time in milliseconds.
    """
    if not grid.passable(start):
        raise ValueError("start cell is not passable")
    if not grid.passable(goal):
        raise ValueError("goal cell is not passable")

    scale = grid.min_cost()
    begin = time.perf_counter()
    counter = 0  # tie-breaker so heap entries never compare positions

    if algorithm == "dijkstra":
        priority = lambda pos, cost: cost
    elif algorithm == "astar":
        priority = lambda pos, cost: cost + heuristic(pos, goal, scale)
    elif algorithm == "greedy":
        priority = lambda pos, cost: heuristic(pos, goal, scale)
    else:
        raise ValueError("unknown algorithm: {!r}".format(algorithm))

    start_cost = 0
    frontier = [(priority(start, start_cost), counter, start)]
    best = {start: start_cost}
    parent = {start: None}
    settled = set()
    visited = 0
    peak = 1

    while frontier:
        _, _, pos = heapq.heappop(frontier)
        if pos in settled:
            continue
        settled.add(pos)
        visited += 1
        if pos == goal:
            break

        cost_so_far = best[pos]
        for neighbour in grid.neighbours(pos):
            new_cost = cost_so_far + grid.cost(neighbour)
            if new_cost < best.get(neighbour, float("inf")):
                best[neighbour] = new_cost
                parent[neighbour] = pos
                counter += 1
                heapq.heappush(frontier, (priority(neighbour, new_cost),
                                          counter, neighbour))
                peak = max(peak, len(frontier))

    elapsed = (time.perf_counter() - begin) * 1000.0
    path = reconstruct(parent, start, goal) if goal in settled or goal in parent else None
    return {
        "algorithm": algorithm,
        "path": path,
        "cost": best.get(goal) if path else None,
        "visited": visited,
        "peak_frontier": peak,
        "milliseconds": elapsed,
    }


def reconstruct(parent, start, goal):
    """Walk parent pointers back from goal to start, or return None."""
    if goal not in parent:
        return None
    path = []
    node = goal
    while node is not None:
        path.append(node)
        node = parent[node]
    path.reverse()
    return path if path and path[0] == start else None


def path_cost(grid, path):
    """Total terrain cost of a path, excluding the start cell's own cost."""
    if not path:
        return float("inf")
    return sum(grid.cost(pos) or float("inf") for pos in path[1:])


def random_grid(size, rng, wall_chance=0.18, start=(0, 0), goal=None):
    """Build a random terrain map, keeping the start and goal passable."""
    goal = goal or (size - 1, size - 1)
    weights = [("." , 60), (",", 18), ("~", 12), ("^", 5), ("#", int(wall_chance * 100))]
    chars = [char for char, weight in weights for _ in range(weight)]
    rows = []
    for row in range(size):
        line = []
        for col in range(size):
            char = rng.choice(chars)
            if (row, col) in (start, goal):
                char = "."
            line.append(char)
        rows.append("".join(line))
    return Grid(rows)


def render(grid, path=None, start=None, goal=None, marks=None):
    """Render the grid as text, drawing a path and start/goal markers."""
    path = path or []
    path_set = set(path)
    lines = []
    for row in range(grid.height):
        line = []
        for col in range(grid.width):
            pos = (row, col)
            if pos == start:
                line.append("S")
            elif pos == goal:
                line.append("G")
            elif pos in path_set:
                line.append("*")
            else:
                line.append(grid.rows[row][col])
        lines.append("".join(line))
    return "\n".join(lines)


def _write_png(filename, width, height, pixels):
    """Write an 8-bit RGB PNG from a flat row-major list of (r, g, b) tuples."""

    def chunk(tag, data):
        return (struct.pack(">I", len(data)) + tag + data
                + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))

    raw = bytearray()
    for rgb in pixels:
        raw.extend(rgb)
    stride = width * 3
    scanlines = b"".join(
        b"\x00" + bytes(raw[y * stride:(y + 1) * stride]) for y in range(height)
    )
    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(scanlines, 9))
           + chunk(b"IEND", b""))
    with open(filename, "wb") as handle:
        handle.write(png)


def save_image(filename, grid, paths, cell=14):
    """Save the map with one coloured path per algorithm."""
    colours = {"astar": (232, 74, 74), "dijkstra": (60, 140, 240),
               "greedy": (240, 170, 40)}
    width, height = grid.width * cell, grid.height * cell
    pixels = [(0, 0, 0)] * (width * height)

    def rect(x0, y0, x1, y1, colour):
        for y in range(max(0, y0), min(height, y1)):
            for x in range(max(0, x0), min(width, x1)):
                pixels[y * width + x] = colour

    for row in range(grid.height):
        for col in range(grid.width):
            colour = TERRAIN[grid.rows[row][col]][1]
            rect(col * cell, row * cell, (col + 1) * cell, (row + 1) * cell, colour)

    for name, path in paths.items():
        if not path:
            continue
        colour = colours.get(name, (255, 255, 255))
        for row, col in path:
            rect(col * cell + 3, row * cell + 3,
                 (col + 1) * cell - 3, (row + 1) * cell - 3, colour)

    for pos, colour in (((0, 0), (50, 200, 110)), ((grid.height - 1, grid.width - 1), (250, 250, 250))):
        if pos in ((0, 0), (grid.height - 1, grid.width - 1)):
            rect(pos[1] * cell, pos[0] * cell,
                 (pos[1] + 1) * cell, (pos[0] + 1) * cell, colour)
    for name, path in paths.items():
        if path:
            for pos, colour in ((path[0], (50, 200, 110)), (path[-1], (230, 60, 60))):
                rect(pos[1] * cell, pos[0] * cell,
                     (pos[1] + 1) * cell, (pos[0] + 1) * cell, colour)

    _write_png(filename, width, height, pixels)


def run_self_test():
    """Check optimality, heuristic admissibility, and edge cases."""
    simple = Grid([
        "....",
        ".##.",
        "....",
    ])
    start, goal = (0, 0), (2, 3)
    results = {}
    for algorithm in ("dijkstra", "astar", "greedy"):
        result = search(simple, start, goal, algorithm)
        assert result["path"], algorithm
        results[algorithm] = result
        assert result["path"][0] == start and result["path"][-1] == goal
        # Every step of a path is between adjacent passable cells.
        for (r1, c1), (r2, c2) in zip(result["path"], result["path"][1:]):
            assert abs(r1 - r2) + abs(c1 - c2) == 1
            assert simple.passable((r2, c2))
        assert result["cost"] == path_cost(simple, result["path"])

    # Dijkstra and A* agree on the cheapest cost; greedy may not.
    assert results["dijkstra"]["cost"] == results["astar"]["cost"]
    assert results["astar"]["visited"] <= results["dijkstra"]["visited"]
    assert results["greedy"]["cost"] >= results["astar"]["cost"]

    # Terrain costs genuinely matter: the cheap detour beats the direct route.
    costed = Grid([
        ".^.",
        ".^.",
        "...",
    ])
    astar = search(costed, (0, 0), (0, 2), "astar")
    assert astar["cost"] == 6, astar           # the 6-step valley beats 12+1
    assert (0, 1) not in astar["path"]

    # The heuristic never overestimates the remaining true cost.
    heuristic = manhattan_heuristic
    for row in range(costed.height):
        for col in range(costed.width):
            if not costed.passable((row, col)) or not costed.passable((0, 2)):
                continue
            true_cost = search(costed, (row, col), (0, 2), "dijkstra")["cost"]
            if true_cost is None:
                continue
            assert heuristic((row, col), (0, 2), costed.min_cost()) <= true_cost

    # An unreachable goal is reported, not crashed on.
    walled = Grid([
        ".#.",
    ])
    assert search(walled, (0, 0), (0, 2), "astar")["path"] is None

    # A start equal to the goal is a zero-length path.
    same = search(simple, start, start, "astar")
    assert same["path"] == [start]
    assert same["cost"] == 0

    # Unpassable endpoints are rejected.
    for bad in (search, ):
        try:
            bad(simple, (1, 1), goal, "astar")
        except ValueError:
            pass
        else:
            raise AssertionError("expected ValueError for a wall start")

    # Randomised check: A* cost equals Dijkstra cost on many small maps.
    rng = random.Random(99)
    for _ in range(15):
        grid = random_grid(12, rng, wall_chance=0.12)
        goal = (11, 11)
        if not grid.passable(goal):
            continue
        dijkstra = search(grid, (0, 0), goal, "dijkstra")
        astar = search(grid, (0, 0), goal, "astar")
        if dijkstra["path"] is None:
            assert astar["path"] is None
            continue
        assert astar["cost"] == dijkstra["cost"]
        assert astar["visited"] <= dijkstra["visited"]

    print("All self-tests passed (optimality, admissibility, unreachable goals).")


def main():
    parser = argparse.ArgumentParser(
        description="Compare A*, Dijkstra, and greedy best-first search on a grid."
    )
    parser.add_argument("--size", type=int, default=20, help="grid size (default: 20)")
    parser.add_argument("--seed", type=int, default=None, help="random seed")
    parser.add_argument(
        "--terrain", type=float, default=0.18,
        help="fraction of wall cells (default: 0.18)"
    )
    parser.add_argument(
        "--algorithm", choices=["astar", "dijkstra", "greedy", "all"], default="all",
        help="which search to run (default: all)"
    )
    parser.add_argument(
        "--show-path", action="store_true", help="print the grid with the best path drawn"
    )
    parser.add_argument(
        "--output", metavar="FILE", help="save the map with overlaid paths as a PNG"
    )
    parser.add_argument(
        "--test", action="store_true", help="run self-tests and exit"
    )
    args = parser.parse_args()

    if args.test:
        run_self_test()
        return 0
    if args.size < 2:
        parser.error("--size must be at least 2")

    rng = random.Random(args.seed)
    grid = random_grid(args.size, rng, wall_chance=args.terrain)
    start, goal = (0, 0), (args.size - 1, args.size - 1)

    names = ["dijkstra", "astar", "greedy"] if args.algorithm == "all" else [args.algorithm]
    print("Grid: {}x{} (seed: {})  Start: {}  Goal: {}\n".format(
        args.size, args.size, args.seed, start, goal))

    results = []
    for name in names:
        results.append(search(grid, start, goal, name))

    header = "{:<10} {:>8} {:>9} {:>9} {:>10}".format(
        "Search", "Cost", "Visited", "Frontier", "Time (ms)")
    print(header)
    print("-" * len(header))
    for result in results:
        cost = "-" if result["cost"] is None else result["cost"]
        print("{:<10} {:>8} {:>9} {:>9} {:>10.2f}".format(
            result["algorithm"], cost, result["visited"],
            result["peak_frontier"], result["milliseconds"]))

    if all(result["path"] for result in results):
        print("\nAll searches found a path. Dijkstra is the reference cost;"
              "\nA* reaches it while visiting fewer cells.")
        greedy = next((r for r in results if r["algorithm"] == "greedy"), None)
        astar = next((r for r in results if r["algorithm"] == "astar"), None)
        if greedy and astar and greedy["cost"] > astar["cost"]:
            print("Greedy took a cheaper-looking but longer route (cost {} vs {})."
                  .format(greedy["cost"], astar["cost"]))
    else:
        print("\nNo path reaches the goal; the map is split by walls.")

    if args.show_path:
        path = next((r["path"] for r in results if r["path"]), None)
        print("\n" + render(grid, path, start, goal))

    if args.output:
        save_image(args.output, grid, {r["algorithm"]: r["path"] for r in results})
        print("\nSaved map to {}".format(args.output))
    return 0


if __name__ == "__main__":
    sys.exit(main())
