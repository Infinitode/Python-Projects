"""A small graph toolkit: shortest paths, spanning trees, and traversal orders.

Every algorithm works on a `Graph` that stores adjacency lists made of
`(neighbour, weight)` pairs. Graphs can be directed or undirected, and they
can be built in code, parsed from a text file, or generated randomly.

Algorithms:
    bfs               -- shortest path by number of edges (unweighted)
    dijkstra          -- shortest path with non-negative weights
    bellman_ford      -- shortest path that also tolerates negative weights,
                         and detects negative cycles
    topological_sort  -- dependency order for a directed acyclic graph
    connected_components / strongly_connected_components (Tarjan)
    kruskal / prim    -- minimum spanning tree of an undirected graph
    cycle detection   -- for directed and undirected graphs

Run with:
    python Advanced/4_graph_algorithms.py --demo
    python Advanced/4_graph_algorithms.py --file graph.txt --source A --sink D
    python Advanced/4_graph_algorithms.py --random 12 --edges 20 --seed 4
    python Advanced/4_graph_algorithms.py --test

Graph file format (one edge per line, '#' starts a comment):
    A B 4
    B C 1
    A C 7

Only the Python standard library is used.
"""

import argparse
import heapq
import random
import sys


class Graph:
    """An adjacency-list graph supporting directed and undirected edges."""

    def __init__(self, directed=False):
        self.directed = directed
        self.adjacency = {}
        self.edge_count = 0

    # -- construction ------------------------------------------------------
    def add_node(self, node):
        self.adjacency.setdefault(node, [])

    def add_edge(self, source, target, weight=1):
        if weight is None:
            raise ValueError("edge weight cannot be None")
        self.add_node(source)
        self.add_node(target)
        self.adjacency[source].append((target, weight))
        if not self.directed:
            self.adjacency[target].append((source, weight))
        self.edge_count += 1

    def nodes(self):
        return list(self.adjacency)

    def neighbours(self, node):
        return list(self.adjacency.get(node, []))

    def edges(self):
        """Return unique (u, v, w) edges; for undirected graphs u < v by name."""
        seen = set()
        result = []
        for source, neighbours in self.adjacency.items():
            for target, weight in neighbours:
                key = (source, target) if self.directed else tuple(sorted((source, target)))
                if key in seen:
                    continue
                seen.add(key)
                result.append((source, target, weight))
        return result

    def __len__(self):
        return len(self.adjacency)


def parse_graph(text, directed=False):
    """Build a graph from text with one 'A B weight' edge per line."""
    graph = Graph(directed=directed)
    for number, raw in enumerate(text.splitlines(), start=1):
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        parts = line.replace(",", " ").split()
        if len(parts) == 1:
            graph.add_node(parts[0])
            continue
        if len(parts) not in (2, 3):
            raise ValueError("line {}: expected 'A B [weight]'".format(number))
        weight = 1
        if len(parts) == 3:
            try:
                weight = float(parts[2])
            except ValueError:
                raise ValueError("line {}: '{}' is not a number".format(number, parts[2]))
            if weight.is_integer():
                weight = int(weight)
        graph.add_edge(parts[0], parts[1], weight)
    return graph


def random_graph(node_count, edge_count, rng, directed=False, max_weight=9):
    """Build a random connected graph with the requested number of edges."""
    graph = Graph(directed=directed)
    names = [chr(ord("A") + index) if index < 26 else "N{}".format(index)
             for index in range(node_count)]
    # A random spanning path first, so the graph is always connected.
    rng.shuffle(names)
    for index in range(len(names) - 1):
        graph.add_edge(names[index], names[index + 1], rng.randint(1, max_weight))
    pairs = [(a, b) for a in names for b in names if a != b]
    rng.shuffle(pairs)
    for source, target in pairs:
        if len(graph.edges()) >= edge_count:
            break
        if not graph.directed and source > target:
            source, target = target, source
        if any(True for n, _ in graph.adjacency[source] if n == target):
            continue
        graph.add_edge(source, target, rng.randint(1, max_weight))
    return graph


# ---------------------------------------------------------------------------
# Traversal helpers
# ---------------------------------------------------------------------------

def _unweighted_neighbours(graph, node):
    return [neighbour for neighbour, _ in graph.neighbours(node)]


def bfs(graph, source):
    """Breadth-first search: return (distance in edges, parent) dictionaries."""
    distance = {source: 0}
    parent = {source: None}
    queue = [source]
    head = 0
    while head < len(queue):
        node = queue[head]
        head += 1
        for neighbour in _unweighted_neighbours(graph, node):
            if neighbour not in distance:
                distance[neighbour] = distance[node] + 1
                parent[neighbour] = node
                queue.append(neighbour)
    return distance, parent


def dfs_order(graph, source):
    """Depth-first search visiting order (iterative to avoid deep recursion)."""
    seen = set()
    order = []
    stack = [source]
    while stack:
        node = stack.pop()
        if node in seen:
            continue
        seen.add(node)
        order.append(node)
        for neighbour in reversed(_unweighted_neighbours(graph, node)):
            if neighbour not in seen:
                stack.append(neighbour)
    return order


def dijkstra(graph, source):
    """Shortest path costs from source with non-negative weights.

    Returns (distance, parent). Unreachable nodes are absent from distance.
    """
    for _, _, weight in graph.edges():
        if weight < 0:
            raise ValueError("dijkstra requires non-negative weights; use bellman_ford")

    distance = {source: 0}
    parent = {source: None}
    settled = set()
    counter = 0
    frontier = [(0, counter, source)]
    while frontier:
        cost, _, node = heapq.heappop(frontier)
        if node in settled:
            continue
        settled.add(node)
        for neighbour, weight in graph.neighbours(node):
            new_cost = cost + weight
            if new_cost < distance.get(neighbour, float("inf")):
                distance[neighbour] = new_cost
                parent[neighbour] = node
                counter += 1
                heapq.heappush(frontier, (new_cost, counter, neighbour))
    return distance, parent


def bellman_ford(graph, source):
    """Shortest paths that tolerate negative weights; raises on negative cycles.

    Returns (distance, parent) like dijkstra. The graph is treated as
    directed for negative weights unless it was built undirected.
    """
    distance = {node: float("inf") for node in graph.nodes()}
    parent = {node: None for node in graph.nodes()}
    distance[source] = 0

    for _ in range(len(graph) - 1):
        changed = False
        for source_node, target_node, weight in graph.edges():
            if distance[source_node] + weight < distance[target_node]:
                distance[target_node] = distance[source_node] + weight
                parent[target_node] = source_node
                changed = True
            elif not graph.directed and distance[target_node] + weight < distance[source_node]:
                distance[source_node] = distance[target_node] + weight
                parent[source_node] = target_node
                changed = True
        if not changed:
            break

    for source_node, target_node, weight in graph.edges():
        if distance[source_node] + weight < distance[target_node]:
            raise ValueError("graph contains a negative-weight cycle")
        if (not graph.directed
                and distance[target_node] + weight < distance[source_node]):
            raise ValueError("graph contains a negative-weight cycle")
    return distance, parent


def reconstruct(parent, target):
    """Turn a parent map into a path from the source to target, or None."""
    if target not in parent:
        return None
    path = []
    node = target
    while node is not None:
        path.append(node)
        node = parent.get(node)
    path.reverse()
    return path


def topological_sort(graph):
    """Kahn's algorithm: order nodes so every edge points forward.

    Raises ValueError if the (directed) graph contains a cycle.
    """
    indegree = {node: 0 for node in graph.nodes()}
    for _, target, _ in graph.edges():
        indegree[target] += 1

    queue = sorted(node for node, degree in indegree.items() if degree == 0)
    order = []
    while queue:
        node = queue.pop(0)
        order.append(node)
        for neighbour, _ in graph.neighbours(node):
            indegree[neighbour] -= 1
            if indegree[neighbour] == 0:
                queue.append(neighbour)
                queue.sort()
    if len(order) != len(graph):
        raise ValueError("graph has a cycle, so it cannot be topologically sorted")
    return order


def has_cycle(graph):
    """Detect a cycle in a directed or undirected graph."""
    if graph.directed:
        white, grey, black = 0, 1, 2
        colour = {node: white for node in graph.nodes()}

        def visit(node):
            colour[node] = grey
            for neighbour, _ in graph.neighbours(node):
                if colour[neighbour] == grey:
                    return True
                if colour[neighbour] == white and visit(neighbour):
                    return True
            colour[node] = black
            return False

        return any(colour[node] == white and visit(node) for node in graph.nodes())

    seen = set()
    for start in graph.nodes():
        if start in seen:
            continue
        stack = [(start, None)]
        while stack:
            node, parent = stack.pop()
            if node in seen:
                continue
            seen.add(node)
            for neighbour, _ in graph.neighbours(node):
                if neighbour == parent:
                    continue
                if neighbour in seen:
                    return True
                stack.append((neighbour, node))
    return False


def connected_components(graph):
    """Return a list of connected components (as sorted lists of nodes)."""
    seen = set()
    components = []
    for node in graph.nodes():
        if node in seen:
            continue
        block, _ = bfs(graph, node)
        seen.update(block)
        components.append(sorted(block))
    return components


def strongly_connected_components(graph):
    """Tarjan's algorithm: SCCs of a directed graph, largest first."""
    index_of = {}
    lowlink = {}
    on_stack = set()
    stack = []
    counter = [0]
    components = []

    def strongconnect(node):
        # Iterative Tarjan to stay safe on very deep graphs.
        work = [(node, 0)]
        while work:
            current, child_index = work.pop()
            if child_index == 0:
                index_of[current] = counter[0]
                lowlink[current] = counter[0]
                counter[0] += 1
                stack.append(current)
                on_stack.add(current)

            children = graph.neighbours(current)
            recursed = False
            for position in range(child_index, len(children)):
                neighbour = children[position][0]
                if neighbour not in index_of:
                    work.append((current, position + 1))
                    work.append((neighbour, 0))
                    recursed = True
                    break
                if neighbour in on_stack:
                    lowlink[current] = min(lowlink[current], index_of[neighbour])
            if recursed:
                continue

            if lowlink[current] == index_of[current]:
                component = []
                while True:
                    member = stack.pop()
                    on_stack.discard(member)
                    component.append(member)
                    if member == current:
                        break
                components.append(sorted(component))
            if work:
                parent = work[-1][0]
                lowlink[parent] = min(lowlink[parent], lowlink[current])

    for node in graph.nodes():
        if node not in index_of:
            strongconnect(node)
    return sorted(components, key=len, reverse=True)


def kruskal(graph):
    """Minimum spanning forest via Kruskal + union-find.

    Returns (total weight, list of (u, v, w) edges).
    """
    parent = {node: node for node in graph.nodes()}
    rank = {node: 0 for node in graph.nodes()}

    def find(node):
        while parent[node] != node:
            parent[node] = parent[parent[node]]
            node = parent[node]
        return node

    def union(a, b):
        root_a, root_b = find(a), find(b)
        if root_a == root_b:
            return False
        if rank[root_a] < rank[root_b]:
            root_a, root_b = root_b, root_a
        parent[root_b] = root_a
        if rank[root_a] == rank[root_b]:
            rank[root_a] += 1
        return True

    total = 0
    chosen = []
    for source, target, weight in sorted(graph.edges(), key=lambda edge: edge[2]):
        if union(source, target):
            chosen.append((source, target, weight))
            total += weight
    return total, chosen


def prim(graph, start=None):
    """Minimum spanning forest via Prim's algorithm (same shape as kruskal)."""
    remaining = set(graph.nodes())
    total = 0
    chosen = []
    while remaining:
        root = start if start in remaining else min(remaining)
        remaining.discard(root)
        frontier = [(weight, root, neighbour)
                    for neighbour, weight in graph.neighbours(root)
                    if neighbour in remaining]
        heapq.heapify(frontier)
        while frontier:
            weight, source, target = heapq.heappop(frontier)
            if target not in remaining:
                continue
            remaining.discard(target)
            chosen.append((source, target, weight))
            total += weight
            for neighbour, edge_weight in graph.neighbours(target):
                if neighbour in remaining:
                    heapq.heappush(frontier, (edge_weight, target, neighbour))
        start = None
    return total, chosen


def all_pairs_dijkstra(graph):
    """Shortest-path cost from every node to every reachable node."""
    return {node: dijkstra(graph, node)[0] for node in graph.nodes()}


def describe(graph):
    """Return a multi-line human-readable report about the graph."""
    lines = [
        "Nodes: {}  Edges: {}  Directed: {}".format(
            len(graph), len(graph.edges()), graph.directed),
    ]
    components = connected_components(graph)
    lines.append("Weakly connected components: {} ({})".format(
        len(components), "; ".join(",".join(block) for block in components)))
    for source, target, weight in sorted(graph.edges())[:8]:
        lines.append("  {} -> {} (weight {})".format(source, target, weight))
    if len(graph.edges()) > 8:
        lines.append("  ... and {} more edge(s)".format(len(graph.edges()) - 8))
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Self-test
# ---------------------------------------------------------------------------

def run_self_test():
    """Check every algorithm against hand-verified examples."""
    # A small undirected weighted graph.
    text = """
    A B 4
    A C 2
    B C 1
    B D 5
    C D 8
    C E 10
    D E 2
    D F 6
    E F 3
    """
    graph = parse_graph(text)
    assert len(graph) == 6
    assert len(graph.edges()) == 9

    distance, parent = dijkstra(graph, "A")
    assert distance["D"] == 8, distance      # A-C-B-D = 2+1+5
    assert distance["F"] == 13, distance     # A-C-B-D-E-F = 2+1+5+2+3 beats D-F
    assert reconstruct(parent, "F")[0] == "A"
    assert distance["A"] == 0

    # BFS distances count edges, not weights.
    hops, _ = bfs(graph, "A")
    assert hops["A"] == 0 and hops["D"] == 2 and hops["F"] == 3

    # The graph is connected and acyclic-free (it has cycles).
    assert len(connected_components(graph)) == 1
    assert has_cycle(graph)

    # Both spanning-tree algorithms agree on the total weight.
    kruskal_total, kruskal_edges = kruskal(graph)
    prim_total, prim_edges = prim(graph)
    assert kruskal_total == prim_total == 13, (kruskal_total, prim_total)
    assert len(kruskal_edges) == 5 and len(prim_edges) == 5

    # A tree has no cycles and |V| - 1 edges.
    tree = parse_graph("A B 1\nB C 1\nC D 1\n")
    assert not has_cycle(tree)
    assert kruskal(tree)[0] == 3

    # Directed acyclic graph: topological order respects every edge.
    dag = parse_graph("A B 1\nA C 1\nB D 1\nC D 1\n", directed=True)
    order = topological_sort(dag)
    position = {node: index for index, node in enumerate(order)}
    for source, target, _ in dag.edges():
        assert position[source] < position[target], (source, target, order)
    assert order[0] == "A" and order[-1] == "D"

    # A directed cycle blocks topological sorting.
    cyclic = parse_graph("A B 1\nB C 1\nC A 1\n", directed=True)
    assert has_cycle(cyclic)
    try:
        topological_sort(cyclic)
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError for a cyclic graph")

    # Strongly connected components of a classic example.
    scc_graph = parse_graph(
        "A B 1\nB C 1\nC A 1\nB D 1\nD E 1\nE F 1\nF D 1\n", directed=True)
    components = strongly_connected_components(scc_graph)
    assert sorted(components[0]) == ["A", "B", "C"] or sorted(components[0]) == ["D", "E", "F"]
    assert ["A", "B", "C"] in [sorted(c) for c in components]
    assert ["D", "E", "F"] in [sorted(c) for c in components]

    # Negative weights are fine for Bellman-Ford but rejected by Dijkstra.
    negative = parse_graph("A B 1\nB C -4\nA C 5\n", directed=True)
    cost, _ = bellman_ford(negative, "A")
    assert cost["C"] == -3, cost
    try:
        dijkstra(negative, "A")
    except ValueError:
        pass
    else:
        raise AssertionError("dijkstra should reject negative weights")

    # A negative cycle is reported.
    bad = parse_graph("A B 1\nB C -3\nC A 1\n", directed=True)
    try:
        bellman_ford(bad, "A")
    except ValueError:
        pass
    else:
        raise AssertionError("expected a negative-cycle error")

    # Disconnected graphs give several components and a spanning *forest*.
    split = parse_graph("A B 1\nC D 1\n")
    assert len(connected_components(split)) == 2
    assert kruskal(split)[0] == 2

    # Unreachable nodes are absent from the distance map.
    unreachable = parse_graph("A B 1\nC D 1\n", directed=True)
    cost, _ = dijkstra(unreachable, "A")
    assert "C" not in cost

    # All-pairs output has an entry per node.
    pairs = all_pairs_dijkstra(graph)
    assert pairs["A"]["F"] == distance["F"]

    # The parser rejects malformed lines.
    for bad_text in ("A B notanumber", "A B 1 2"):
        try:
            parse_graph(bad_text)
        except ValueError:
            pass
        else:
            raise AssertionError("expected ValueError for {!r}".format(bad_text))

    # Randomised cross-check: Dijkstra agrees with Floyd-Warshall.
    rng = random.Random(7)
    for _ in range(5):
        random_g = random_graph(7, 12, rng)
        nodes = random_g.nodes()
        infinity = float("inf")
        table = {(a, b): (0 if a == b else infinity) for a in nodes for b in nodes}
        for source, target, weight in random_g.edges():
            table[(source, target)] = min(table[(source, target)], weight)
            table[(target, source)] = min(table[(target, source)], weight)
        for middle in nodes:
            for a in nodes:
                for b in nodes:
                    through = table[(a, middle)] + table[(middle, b)]
                    if through < table[(a, b)]:
                        table[(a, b)] = through
        for source in nodes[:3]:
            cost = dijkstra(random_g, source)[0]
            for target in nodes:
                expected = table[(source, target)]
                actual = cost.get(target, infinity)
                assert actual == expected, (source, target, actual, expected)

    print("All self-tests passed (shortest paths, spanning trees, SCCs, cycles).")


def main():
    parser = argparse.ArgumentParser(
        description="Run classic graph algorithms on a graph."
    )
    parser.add_argument("--file", help="edge list file ('A B weight' per line)")
    parser.add_argument("--random", type=int, metavar="N", help="generate N random nodes")
    parser.add_argument("--edges", type=int, default=None, help="target edge count")
    parser.add_argument("--seed", type=int, default=None, help="random seed")
    parser.add_argument("--directed", action="store_true", help="treat edges as directed")
    parser.add_argument("--source", help="start node for shortest paths")
    parser.add_argument("--sink", help="target node to show a full path to")
    parser.add_argument("--demo", action="store_true", help="run on a built-in example")
    parser.add_argument("--test", action="store_true", help="run self-tests and exit")
    args = parser.parse_args()

    if args.test:
        run_self_test()
        return 0

    DEMO = """
    A B 7
    A C 9
    A F 14
    B C 10
    B D 15
    C D 11
    C F 2
    D E 6
    E F 9
    """
    if args.demo or (not args.file and args.random is None):
        graph = parse_graph(DEMO, directed=args.directed)
        source, sink = "A", "E"
    elif args.file:
        try:
            with open(args.file, "r", encoding="utf-8") as handle:
                graph = parse_graph(handle.read(), directed=args.directed)
        except (OSError, ValueError) as error:
            print("Error: {}".format(error))
            return 2
        source = args.source or min(graph.nodes())
        sink = args.sink
    else:
        rng = random.Random(args.seed)
        edge_count = args.edges or max(args.random, args.random * 2)
        graph = random_graph(args.random, edge_count, rng, directed=args.directed)
        source = args.source or min(graph.nodes())
        sink = args.sink

    if not graph.nodes():
        print("The graph is empty.")
        return 1

    print(describe(graph))
    print()

    if source not in graph.adjacency:
        print("Unknown source node {!r}.".format(source))
        return 2

    hops, _ = bfs(graph, source)
    cost, parent = dijkstra(graph, source)
    print("Shortest distances from {}:".format(source))
    for node in sorted(cost):
        print("  {:<4} cost {:>6}   edges {}".format(node, cost[node], hops.get(node)))

    if sink:
        path = reconstruct(parent, sink)
        if path:
            print("\nCheapest path {} -> {}: {} (cost {})".format(
                source, sink, " -> ".join(path), cost[sink]))
        else:
            print("\nNo path from {} to {}.".format(source, sink))

    if graph.directed:
        if has_cycle(graph):
            print("\nThe directed graph contains a cycle (no topological order).")
        else:
            print("\nTopological order: {}".format(" ".join(topological_sort(graph))))
        print("Strongly connected components:")
        for component in strongly_connected_components(graph):
            print("  {}".format(",".join(component)))
    else:
        total, chosen = kruskal(graph)
        print("\nMinimum spanning tree weight: {}".format(total))
        for source_node, target_node, weight in sorted(chosen):
            print("  {} -- {} ({})".format(source_node, target_node, weight))
        print("Components: {}".format(len(connected_components(graph))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
