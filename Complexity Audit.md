# Complexity Audit

## Adjacency List

An adjacency list stores the campus graph, which is helpful because it only stores existing connections and their travel times. This makes it memory efficient for a graph with few connections. Connections that are temporairily closed are still kept track of in a set called closed_edges, so they aren't removed from the graph.

## Min-Heap

A min-heap priority queue allows the Dijkstra's algorithm to process the location with the lowest known travel time first, so route calculations are more efficient.

## Big O

The space complexity of storing the graph with an adjacency list is O(V + E) because it stores all vertices and connections.

The time complexity of finding one route using Dijkstra's algorithm is O((V + E) log V). This accounts for processing the graph's connections and maintaining the priority queue while finding the shortest route.

## V and E

V represents the number of vertices (campus locations), and E represents the number of edges (connections).