#!/usr/bin/env python3

"""

freightRouting.py

-------------

Implements a routing optimization system for global freight using Dynamic Programming.

Solves the all-pairs shortest path problem with the Floyd-Warshall algorithm,

considering a network of distribution centers with possible negative edge weights and cycle detection.

Algorithm:

- Initialize a distance matrix with direct routes and infinity for unreachable pairs.

- Apply Floyd-Warshall to compute shortest paths between all pairs of nodes.

- Detect negative cycles by checking if any diagonal element becomes negative.

Author: Jose Rodriguez

Date: 07/25/2025

"""

from typing import List

def freight_routing(distances: List[List[float]]) -> List[List[float]]:
    """
    Optimize freight routing using the Floyd-Warshall algorithm.

    Args:
        distances: 2D list where distances[i][j] is the cost/distance from node i to j;
                   use float('inf') for no direct connection.

    Returns:
        2D list of shortest distances between all pairs of nodes.

    Time Complexity: O(V^3) where V is the number of nodes.
    Space Complexity: O(V^2) for the distance matrix.
    """
    n = len(distances)
    if n == 0:
        return []

    # Create a copy of the distance matrix to avoid modifying the input
    dist = [[distances[i][j] for j in range(n)] for i in range(n)]
    
    # Floyd-Warshall algorithm
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] != float('inf') and dist[k][j] != float('inf'):
                    dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
    
    # Detect negative cycles
    for i in range(n):
        if dist[i][i] < 0:
            raise ValueError("Negative cycle detected in the network")
    
    return dist

# Example usage (replace with actual data)
if __name__ == "__main__":
    """
    Driver function to test the freight routing with sample data.

    Prints the shortest distance matrix for a given network of distribution centers.
    """
    # Sample network: 3 nodes, some with infinite distances (no direct route)
    distances = [
        [0, 4, float('inf')],
        [float('inf'), 0, -2],
        [3, float('inf'), 0]
    ]
    try:
        result = freight_routing(distances)
        for row in result:
            print(row)
    except ValueError as e:
        print(f"Error: {e}")