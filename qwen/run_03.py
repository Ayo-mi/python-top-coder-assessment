"""
Qwen Run 03 - Greedy Parity Approach (Incomplete)
Status: WA (Wrong Answer) on n = 2, 3, 4

This solution recognizes the parity insight (odds together, evens together)
but fails to correctly identify when no valid bridge exists.
It incorrectly assumes that we can always find a valid odd-even transition.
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


def solve(n):
    """
    Use parity observation:
    - Odd + Odd = Even (composite for sum >= 4)
    - Even + Even = Even (composite for sum >= 6)
    - Just need to find valid bridge between odds and evens
    
    BUG: This code doesn't properly check if a valid bridge exists!
    It just assumes the last odd and first even will work.
    """
    if n == 1:
        return [1]
    
    # Separate odds and evens
    odds = [i for i in range(1, n + 1) if i % 2 == 1]
    evens = [i for i in range(2, n + 1) if i % 2 == 0]
    
    # BUG: We assume we can just concatenate odds and evens
    # without checking if the bridge (last odd + first even) is composite!
    
    # This will fail for n = 2, 3, 4 where:
    # n=2: odds=[1], evens=[2], 1+2=3 (prime!) - should output -1
    # n=3: odds=[1,3], evens=[2], 3+2=5 (prime!) - should output -1  
    # n=4: odds=[1,3], evens=[2,4], 3+2=5 (prime!), 3+4=7 (prime!) - should output -1
    
    # For n >= 5, we have 5 in odds and 4 in evens
    # But we don't rearrange to put 5 next to 4!
    
    result = odds + evens
    
    # Verification (too late - already constructed wrong answer)
    for i in range(len(result) - 1):
        if is_prime(result[i] + result[i + 1]):
            # This will catch the error but we already committed to this structure
            # A proper fix would need to rearrange, but this code just fails
            return None
    
    return result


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

# Example failures:
# n=2: Outputs -1 (correct, but by accident via verification)
# n=4: Outputs -1 (correct, but by accident via verification)
# n=5: Outputs "1 3 5 2 4" where 5+2=7 is PRIME! -> WA
#      Should output "1 3 5 4 2" where 5+4=9 is composite
# n=6: Outputs "1 3 5 2 4 6" where 5+2=7 is PRIME! -> WA
#
# The bug is that when verification fails, we return None
# But for n>=5 there IS a valid answer - we just constructed it wrong!
# The code should rearrange to use 5-4 as the bridge, not just give up.

