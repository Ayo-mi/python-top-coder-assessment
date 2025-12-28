# Composite Neighbors

**Time Limit:** 2 seconds  
**Memory Limit:** 256 MB

---

## Problem Statement

You are given a positive integer $n$. Your task is to construct a **permutation** of integers from $1$ to $n$ such that for every pair of adjacent elements in the permutation, their sum is a **composite number** (i.e., not a prime).

Recall that:
- A **permutation** of length $n$ is an array containing each integer from $1$ to $n$ exactly once.
- A **composite number** is a positive integer greater than $1$ that has at least one positive divisor other than $1$ and itself. For example, $4$, $6$, $8$, $9$, $10$ are composite numbers. Note that $1$ is neither prime nor composite.
- A **prime number** is a positive integer greater than $1$ that has no positive divisors other than $1$ and itself. For example, $2$, $3$, $5$, $7$, $11$ are prime numbers.

If multiple valid permutations exist, you may output any of them. If no valid permutation exists, output $-1$.

---

## Input

The first line contains a single integer $t$ $(1 \le t \le 10^4)$ — the number of test cases.

Each test case consists of a single line containing one integer $n$ $(1 \le n \le 10^5)$ — the length of the required permutation.

It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \times 10^5$.

---

## Output

For each test case, print one of the following:
- If a valid permutation exists, print $n$ space-separated integers representing the permutation.
- If no valid permutation exists, print $-1$.

---

## Examples

### Example 1

**Input:**
```
5
1
2
4
5
8
```

**Output:**
```
1
-1
-1
1 3 5 4 2
1 3 7 5 4 2 6 8
```

---

## Note

**Test case 1:** For $n = 1$, the only permutation is $[1]$. Since there are no adjacent pairs, the condition is trivially satisfied.

**Test case 2:** For $n = 2$, we must arrange $[1, 2]$. The only possible permutations are $[1, 2]$ and $[2, 1]$. In both cases, $1 + 2 = 3$, which is prime. Therefore, no valid permutation exists.

**Test case 3:** For $n = 4$, we need to arrange $[1, 2, 3, 4]$. Consider all possible adjacent sums:
- $1 + 2 = 3$ (prime)
- $1 + 4 = 5$ (prime)
- $2 + 3 = 5$ (prime)
- $3 + 4 = 7$ (prime)
- $1 + 3 = 4$ (composite ✓)
- $2 + 4 = 6$ (composite ✓)

Only $(1,3)$ and $(2,4)$ are valid adjacent pairs, but they form two disconnected pairs and cannot be extended into a permutation of length $4$. Therefore, no valid permutation exists.

**Test case 4:** For $n = 5$, the permutation $[1, 3, 5, 4, 2]$ works:
- $1 + 3 = 4$ (composite ✓)
- $3 + 5 = 8$ (composite ✓)
- $5 + 4 = 9$ (composite ✓)
- $4 + 2 = 6$ (composite ✓)

**Test case 5:** For $n = 8$, the permutation $[1, 3, 7, 5, 4, 2, 6, 8]$ works:
- $1 + 3 = 4$ (composite ✓)
- $3 + 7 = 10$ (composite ✓)
- $7 + 5 = 12$ (composite ✓)
- $5 + 4 = 9$ (composite ✓)
- $4 + 2 = 6$ (composite ✓)
- $2 + 6 = 8$ (composite ✓)
- $6 + 8 = 14$ (composite ✓)

---

## Constraints Summary

| Parameter | Range |
|-----------|-------|
| $t$ | $1 \le t \le 10^4$ |
| $n$ | $1 \le n \le 10^5$ |
| $\sum n$ | $\le 2 \times 10^5$ |

---

## Scoring

This is not a partial scoring problem. Your solution will be accepted if and only if it produces correct output for all test cases within the time and memory limits.

