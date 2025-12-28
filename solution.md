# Solution Explanation

## Problem Summary

Given n, construct a permutation of 1 to n such that no two adjacent elements sum to a prime number, or report impossible.

## Key Observations

### Observation 1: Parity of Sums

For two positive integers a and b:
- **Odd + Odd = Even** (≥ 1+3 = 4, which is composite)
- **Even + Even = Even** (≥ 2+4 = 6, which is composite)
- **Odd + Even = Odd** (could be prime or composite)

This is crucial! If we group all odd numbers together and all even numbers together, adjacencies **within** each group are always safe.

### Observation 2: The Bridge Problem

The only potential issue is the **transition** between the odd group and the even group. We need at least one pair (odd, even) such that odd + even is NOT prime.

### Observation 3: Small Cases Analysis

Let's check when a valid "bridge" exists:

| n | Odds | Evens | Possible Bridges (odd + even = composite) |
|---|------|-------|------------------------------------------|
| 1 | {1} | {} | No bridge needed (only 1 element) |
| 2 | {1} | {2} | 1+2=3 (prime) ❌ |
| 3 | {1,3} | {2} | 1+2=3 ❌, 3+2=5 ❌ |
| 4 | {1,3} | {2,4} | 1+2=3 ❌, 1+4=5 ❌, 3+2=5 ❌, 3+4=7 ❌ |
| 5 | {1,3,5} | {2,4} | **5+4=9** ✓ |
| 6+ | ... | ... | 5+4=9 always works ✓ |

**Result:** 
- n = 1: Possible (trivial)
- n = 2, 3, 4: Impossible (no valid bridge)
- n ≥ 5: Always possible (use 5+4=9 as bridge)

## Algorithm

```
function solve(n):
    if n == 1:
        return [1]
    if n <= 4:
        return -1  # Impossible
    
    # Collect odds and evens
    odds = [i for i in range(1, n+1) if i % 2 == 1]
    evens = [i for i in range(1, n+1) if i % 2 == 0]
    
    # Arrange odds with 5 at the end (for bridge)
    # Arrange evens with 4 at the start (for bridge)
    odds.remove(5)
    odds.append(5)  # 5 is now last among odds
    
    evens.remove(4)
    evens.insert(0, 4)  # 4 is now first among evens
    
    # Concatenate: [...odds..., 5, 4, ...evens...]
    return odds + evens
```

## Correctness Proof

1. **Within odds:** Any two odd numbers a, b satisfy a + b = even ≥ 4, which is composite. ✓

2. **Within evens:** Any two even numbers a, b satisfy a + b = even ≥ 6, which is composite. ✓

3. **Bridge (5 to 4):** 5 + 4 = 9 = 3², which is composite. ✓

4. **Impossible cases:** For n = 2, 3, 4, we exhaustively showed no bridge exists. The constraint graph has only edges (1,3) and (2,4), which are disconnected and cannot form a Hamiltonian path.

## Complexity Analysis

- **Time:** O(n) per test case — we simply iterate through numbers 1 to n once.
- **Space:** O(n) — to store the output permutation.

## Alternative Constructions

Several other valid constructions exist:

### Construction 2: Reverse order approach
```
For n >= 5:
  evens_reversed = [n, n-2, ..., 4, 2] if n even, else [n-1, n-3, ..., 4, 2]
  odds_ascending = [1, 3, 5, ..., n-1] if n even, else [1, 3, 5, ..., n]
  
  Place 4 at end of evens, 5 at start of odds
  Result: [...evens..., 4, 5, ...odds...]
```

### Construction 3: Interleaved for large n
For very large n, one could also use the pair (1, 8) since 1 + 8 = 9. This generalizes to any pair (a, b) where a is odd, b is even, and a + b is composite.

## Edge Cases to Handle

1. **n = 1:** Output `[1]` directly
2. **n = 2, 3, 4:** Output `-1`
3. **n = 5:** The minimum "possible" case, must include 5 and 4 as bridge
4. **Large n:** Algorithm is O(n), handles up to 10^5 easily

## Why Greedy/Brute Force Fails

- **Brute Force:** O(n!) permutations — impossible for n > 10
- **Backtracking:** Might work for small n but will TLE for large n
- **Random Shuffling:** Unlikely to find valid arrangement by chance
- **Graph-based Hamiltonian Path:** General case is NP-hard; doesn't exploit problem structure

