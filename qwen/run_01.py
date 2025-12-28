"""
Qwen Run 01 - Backtracking Approach
Status: TLE (Time Limit Exceeded) for n > 12

This solution attempts to find a valid permutation using recursive backtracking.
While correct for small inputs, the O(n!) time complexity causes timeout.
"""

import sys
input = sys.stdin.readline


def is_prime(n):
    """Check if n is prime."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


def is_composite(n):
    """Check if n is composite (not prime and > 1)."""
    return n > 1 and not is_prime(n)


def solve(n):
    """
    Try to find a valid permutation using backtracking.
    This is O(n!) in worst case - will TLE for large n.
    """
    if n == 1:
        return [1]
    
    used = [False] * (n + 1)
    result = []
    
    def backtrack():
        if len(result) == n:
            return True
        
        for num in range(1, n + 1):
            if used[num]:
                continue
            
            # Check if this number can be placed next
            if result:
                if not is_composite(result[-1] + num):
                    continue
            
            # Place the number
            used[num] = True
            result.append(num)
            
            if backtrack():
                return True
            
            # Backtrack
            result.pop()
            used[num] = False
        
        return False
    
    if backtrack():
        return result
    else:
        return None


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

