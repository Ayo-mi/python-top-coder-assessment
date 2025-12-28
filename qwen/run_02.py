"""
Qwen Run 02 - Graph Hamiltonian Path Approach
Status: TLE (Time Limit Exceeded) for n > 20

This solution models the problem as finding a Hamiltonian path in a graph
where edges connect pairs with composite sums. While theoretically correct,
Hamiltonian path is NP-complete and this approach times out.
"""

import sys
from collections import defaultdict
input = sys.stdin.readline


def sieve_primes(limit):
    """Generate set of primes up to limit using Sieve of Eratosthenes."""
    is_prime = [True] * (limit + 1)
    is_prime[0] = is_prime[1] = False
    
    for i in range(2, int(limit ** 0.5) + 1):
        if is_prime[i]:
            for j in range(i * i, limit + 1, i):
                is_prime[j] = False
    
    return set(i for i in range(limit + 1) if is_prime[i])


# Precompute primes up to 2 * 10^5
PRIMES = sieve_primes(200001)


def is_composite_sum(a, b):
    """Check if a + b is composite."""
    s = a + b
    return s > 1 and s not in PRIMES


def build_graph(n):
    """
    Build adjacency list for the constraint graph.
    Edge (u, v) exists if u + v is composite.
    """
    graph = defaultdict(list)
    
    for i in range(1, n + 1):
        for j in range(i + 1, n + 1):
            if is_composite_sum(i, j):
                graph[i].append(j)
                graph[j].append(i)
    
    return graph


def find_hamiltonian_path(n, graph):
    """
    Find Hamiltonian path using DFS with pruning.
    This is still exponential in worst case.
    """
    visited = [False] * (n + 1)
    path = []
    
    def dfs(node, depth):
        if depth == n:
            return True
        
        visited[node] = True
        path.append(node)
        
        # Sort neighbors by degree (heuristic to improve pruning)
        neighbors = sorted(graph[node], key=lambda x: len(graph[x]))
        
        for next_node in neighbors:
            if not visited[next_node]:
                if dfs(next_node, depth + 1):
                    return True
        
        path.pop()
        visited[node] = False
        return False
    
    # Try each starting node
    for start in range(1, n + 1):
        if dfs(start, 1):
            return path
    
    return None


def solve(n):
    """Solve using graph-based Hamiltonian path approach."""
    if n == 1:
        return [1]
    
    graph = build_graph(n)
    
    # Quick check: if any node has degree 0, impossible
    for i in range(1, n + 1):
        if len(graph[i]) == 0:
            return None
    
    return find_hamiltonian_path(n, graph)


def main():
    t = int(input())
    for _ in range(t):
        n = int(input())
        result = solve(n)
        if result is None:
            print(-1)
        else:
            print(' '.join(map(str, result)))


if __name__ == "__main__":
    main()

