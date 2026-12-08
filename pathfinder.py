"""
Project 2: USI Pathfinder -- starter.

Complete Graph, dijkstra, and campus_route below. See
Project 2 USI Pathfinder.pdf for the assignment requirements.
"""

import heapq
from typing import Dict, List, Optional, Set, Tuple

Node = str
Edge = Tuple[Node, Node, float]


class Graph:
    """Weighted, undirected graph as an adjacency list."""

    def __init__(self) -> None:
        self.adjacency: Dict[Node, List[Tuple[Node, float]]] = {}
        # Keep closed pairs separate so reopening an edge restores access
        # without rebuilding the adjacency list.
        self.closed_edges: Set[frozenset[Node]] = set()

    def add_node(self, node: Node) -> None:
        """Add a node if it does not already exist."""
        if node not in self.adjacency:
            self.adjacency[node] = []

    def add_edge(self, a: Node, b: Node, weight: float) -> None:
        """Add an undirected edge in both directions."""
        if weight < 0:
            raise ValueError("Edge weights cannot be negative.")

        self.add_node(a)
        self.add_node(b)

        # Remove existing connection if one is already present.
        self.adjacency[a] = [
            (neighbor, w)
            for neighbor, w in self.adjacency[a]
            if neighbor != b
        ]

        self.adjacency[b] = [
            (neighbor, w)
            for neighbor, w in self.adjacency[b]
            if neighbor != a
        ]

        # Add connection in both directions.
        self.adjacency[a].append((b, weight))
        self.adjacency[b].append((a, weight))

    def close_edge(self, a: Node, b: Node) -> None:
        """Mark the edge between a and b as closed (does not remove it from adjacency)."""
        self.closed_edges.add(frozenset((a, b)))

    def reopen_edge(self, a: Node, b: Node) -> None:
        """Reopen the connection between a and b."""
        self.closed_edges.discard(frozenset((a, b)))

    def neighbors(self, node: Node) -> List[Tuple[Node, float]]:
        """Return (neighbor, weight) pairs for edges that are currently open."""
        return [
            (neighbor, weight)
            for neighbor, weight in self.adjacency.get(node, [])
            if frozenset((node, neighbor)) not in self.closed_edges
        ]


def dijkstra(graph: Graph, start: Node, end: Node) -> Optional[Tuple[float, List[Node]]]:
    """
    Dijkstra's algorithm using a min-priority queue (heapq). Return
    (total_travel_time, ordered_path) or None if `end` is unreachable
    from `start`. Must skip stale priority-queue entries -- a popped
    distance that no longer matches the current best-known distance
    for that node.
    """
    # If the start is the goal, return immediately.
    if start == end:
        if start in graph.adjacency:
            return (0, [start])
        return None

    # Check that both locations exist.
    if start not in graph.adjacency or end not in graph.adjacency:
        return None

    # Store shortest known distance to each node.
    distances = {start: 0}

    # Store previous node in shortest path.
    parents = {}

    # Priority queue stores (distance, node).
    priority_queue = [(0, start)]

    while priority_queue:
        # Get node with lowest travel time.
        current_distance, current_node = heapq.heappop(priority_queue)

        # Skip outdated entries in priority queue.
        if current_distance != distances.get(current_node):
            continue

        # Stop once destination has been reached optimally.
        if current_node == end:
            break

        # Examine all currently open connections.
        for neighbor, weight in graph.neighbors(current_node):

            # Calculate new possible travel time.
            new_distance = current_distance + weight

            # Only update if shorter path found.
            if new_distance < distances.get(neighbor, float("inf")):
                distances[neighbor] = new_distance
                parents[neighbor] = current_node

                # Add improved path to priority queue.
                heapq.heappush(
                    priority_queue,
                    (new_distance, neighbor)
                )
    # If destination isn't reached, return None.
    if end not in distances:
        return None

    # Reconstruct path by following parent nodes backward.
    path = []
    current_node = end

    while current_node != start:
        path.append(current_node)
        current_node = parents[current_node]

    path.append(start)

    # Reverse path so it starts at the requested location.
    path.reverse()

    return (distances[end], path)


def campus_route(map_graph: Graph, src: Node, dest: Node) -> Optional[Tuple[float, List[Node]]]:
    """
    Primary entry point tying the graph and Dijkstra together. Given
    the current state of `map_graph` (including any active closures),
    return the shortest route from `src` to `dest`.
    """
    return dijkstra(map_graph, src, dest)
