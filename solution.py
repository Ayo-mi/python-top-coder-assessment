"""
Composite Neighbors - Optimal Solution
Time Complexity: O(n) per test case
Space Complexity: O(n)

Key insight: 
- Odd + Odd = Even >= 4 (always composite for distinct elements)
- Even + Even = Even >= 6 (always composite)
- We only need to find a "bridge" between odds and evens that sums to composite
- For n >= 5, the pair (5, 4) works since 5 + 4 = 9 (composite)
- For n = 2, 3, 4: impossible (all odd-even bridges sum to primes)
"""

import sys
input = sys.stdin.readline


def solve():
    n = int(input())
    
    # Special case: n = 1
    if n == 1:
        print(1)
        return
    
    # Impossible cases: n = 2, 3, 4
    if n <= 4:
        print(-1)
        return
    
    # For n >= 5, construct the permutation
    # Strategy: Group odds together, group evens together
    # Use 5-4 as the bridge (5 + 4 = 9, composite)
    
    # Collect odd numbers (excluding 5 for now)
    odds = []
    for i in range(1, n + 1, 2):
        if i != 5:
            odds.append(i)
    
    # Collect even numbers (excluding 4 for now)
    evens = []
    for i in range(2, n + 1, 2):
        if i != 4:
            evens.append(i)
    
    # Build result: [odds..., 5, 4, evens...]
    result = odds + [5, 4] + evens
    
    print(' '.join(map(str, result)))


def main():
    t = int(input())
    for _ in range(t):
        solve()


if __name__ == "__main__":
    main()

