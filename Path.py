"""Dijkstra shortest-path implementation.

This file contains a simple graph and an implementation of Dijkstra's
algorithm using a min-heap (priority queue). The script can be run with
command-line arguments `--source` and `--target` or it will prompt
interactively. The output shows the shortest path (node sequence) and
the total path cost.
"""

from heapq import heappush, heappop
import argparse
import sys


def create_graph():
    """Return the graph as an adjacency dictionary.

    Graph representation used here is a dict of dicts: graph[u][v] = weight
    Example: graph = { 'A': {'B': 5, 'C': 2}, ... }
    """
    return {
        'A': {'J': 8, 'C': 10},
        'B': {'C': 3, 'D': 10, 'J': 9},
        'C': {'A': 10, 'B': 3, 'D': 12},
        'D': {'C': 12, 'B': 10, 'H': 5},
        'E': {'G': 6, 'H': 15, 'I': 8},
        'F': {'G': 7, 'J': 5},
        'G': {'F': 7, 'H': 11, 'E': 6},
        'H': {'D': 5, 'E': 15, 'G': 11, 'I': 5},
        'I': {'E': 8, 'H': 5},
        'J': {'A': 8, 'B': 9, 'F': 5},
    }


def dijkstra(graph, source):
    """Compute shortest distances from `source` to all reachable nodes.

    Returns two dicts:
    - dist: mapping node -> shortest distance from source (float('inf') if unreachable)
    - prev: mapping node -> previous node on the shortest path (None if unknown)

    Algorithm notes:
    - We use a min-heap of (distance, node). When we pop a node with
      distance d greater than the recorded dist[node], we skip it (stale entry).
    - When a shorter path to neighbor v is found, update dist[v], set prev[v]=u,
      and push the new (distance, v) onto the heap.
    """
    # Initialize distances and predecessor map
    dist = {node: float('inf') for node in graph}
    prev = {node: None for node in graph}
    dist[source] = 0

    # Min-heap storing (distance, node)
    heap = [(0, source)]

    while heap:
        d, u = heappop(heap)
        # Skip entries that are not up-to-date
        if d > dist[u]:
            continue

        # Relax every outgoing edge u -> v with weight w
        for v, w in graph[u].items():
            nd = d + w  # candidate new distance to v via u
            if nd < dist.get(v, float('inf')):
                dist[v] = nd       # record shorter distance
                prev[v] = u        # record predecessor for path reconstruction
                heappush(heap, (nd, v))

    return dist, prev


def reconstruct_path(prev, source, target):
    """Reconstruct the shortest path from `source` to `target`.

    The `prev` map is produced by `dijkstra`. If `target` is unreachable
    (no predecessor and not equal to source) return None. Otherwise return
    a list of nodes from source to target (inclusive).
    """
    # If target has no predecessor and is not the source, it's unreachable
    if prev[target] is None and source != target:
        return None

    # Walk backwards from target to source using the prev links
    path = []
    node = target
    while node is not None:
        path.append(node)
        node = prev[node]

    # Reverse to get path from source -> target
    path.reverse()

    # Sanity check: ensure reconstructed path starts with the source
    if path[0] != source:
        return None
    return path


def main(argv=None):
    """Parse arguments, validate input, run Dijkstra and print result.

    Behavior:
    - If `--source`/`--target` are provided, use them. Otherwise prompt user.
    - Validate that entered nodes exist in the graph.
    - Print an informative message if target is unreachable.
    """
    if argv is None:
        argv = sys.argv[1:]

    parser = argparse.ArgumentParser(description='Dijkstra shortest path')
    parser.add_argument('--source', '-s', help='Source node (e.g. A)')
    parser.add_argument('--target', '-t', help='Target node (e.g. H)')
    args = parser.parse_args(argv)

    graph = create_graph()
    print('Graph nodes: {}'.format(sorted(graph.keys())))

    source = args.source
    target = args.target

    # Interactive prompts if arguments missing
    if not source:
        source = input('Input Node to start from: {}\n'.format(list(graph.keys())))
    while source not in graph:
        source = input('Invalid node. Please enter a valid node: {}\n'.format(list(graph.keys())))

    if not target:
        target = input('Input Node to end at: {}\n'.format(list(graph.keys())))
    while target not in graph:
        target = input('Invalid node. Please enter a valid node: {}\n'.format(list(graph.keys())))

    # Simple validation: source and target must differ
    if source == target:
        print('Start node and end node cannot be the same.')
        return

    # Run Dijkstra and reconstruct the path
    dist, prev = dijkstra(graph, source)
    path = reconstruct_path(prev, source, target)

    # Print results in a clear format
    if path is None:
        print('No possible path from {} to {}'.format(source, target))
    else:
        cost = dist[target]
        print('The shortest path from {} to {} is:'.format(source, target))
        print(' -> '.join(path))
        print('With a total cost of: {}'.format(cost))


if __name__ == '__main__':
    main()