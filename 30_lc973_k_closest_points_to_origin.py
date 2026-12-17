# 973. K Closest Points to Origin
# https://leetcode.com/problems/k-closest-points-to-origin/
# Pattern: min-heap of [distance, x, y] (lists/tuples compare element by element → ordered by distance), pop k times
# Time complexity: O(n log n + k log n) = O(n log n), n = number of points, k = how many to return
# Space complexity: O(n) for the heap (+ O(k) for the result)
# LeetCode runtime: 73 ms

import heapq


# ---------------------------------------------------------------------------------------------------------------
# The problem in my words
"""
points = a list of [x, y]. Return the k points closest to (0, 0), in any order.

Distance from (0, 0) = √(x² + y²). I only need to COMPARE distances, so x² + y² is enough:
- squaring keeps the order for numbers ≥ 0, and a distance is never negative
- negative coordinates are fine: x² removes the sign (3 steps left is as far as 3 steps right)
- it's an exact int (no floats, no sqrt)

The heap must order by distance, but I also need the point back → push [distance, x, y]:
the heap compares element by element, so the distance (first) decides; x and y only break ties.
"""


# ---------------------------------------------------------------------------------------------------------------
# First attempt (mine): runs, but has 4 bugs
class SolutionFirst:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        heap = []
        for point in points:
            sum = point[0] ** 2 + point[1] ** 2   # BUG 4 (small): sum is a built-in name
            point.insert(0, sum)                  # BUG 1: changes the CALLER's lists (insert changes the object itself)
            heapq.heappush(heap, point)
        return heap[0:k+1]                        # BUG 2: k + 1 items (the slice end is not included)
                                                  # BUG 3: a heap list isn't sorted: only heap[0] is guaranteed,
                                                  #        so a slice is NOT "the k smallest"
                                                  # (also: the items still have the distance in front: [18, 3, 3])


# ---------------------------------------------------------------------------------------------------------------
# Solution (mine): push [distance, x, y], then pop k times
class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        heap = []
        for x, y in points:                               # unpack each [x, y]; the caller's lists are not changed
            distance = x ** 2 + y ** 2                    # squared distance: same order, exact int
            heapq.heappush(heap, [distance, x, y])        # distance FIRST, so the heap orders by it
        # Only heap[0] is guaranteed to be the smallest, so I can't slice the heap list.
        result = []
        for _ in range(k):
            distance, x, y = heapq.heappop(heap)          # each pop gives the closest point left
            result.append([x, y])                         # LeetCode wants [x, y], without the distance
        return result


# ---------------------------------------------------------------------------------------------------------------
# Trace table (real run)
"""
Test: points = [[3, 3], [5, -1], [-2, 4]], k = 2

Push          heap after
[18, 3, 3]    [[18, 3, 3]]
[26, 5, -1]   [[18, 3, 3], [26, 5, -1]]
[20, -2, 4]   [[18, 3, 3], [26, 5, -1], [20, -2, 4]]    ← not sorted (26 before 20); only heap[0] matters

Pop  Gives          heap after                  result
1    [18, 3, 3]     [[20, -2, 4], [26, 5, -1]]  [[3, 3]]
2    [20, -2, 4]    [[26, 5, -1]]               [[3, 3], [-2, 4]]
→ k = 2 pops done → return [[3, 3], [-2, 4]]

Why SolutionFirst's slice was wrong (points [[5,5],[1,1],[4,4],[2,2],[3,3]], k = 3):
the heap list was [[2,1,1], [8,2,2], [32,4,4], [50,5,5], [18,3,3]] → the slice took 32 and 50,
but [3, 3] (18) was at the end of the list.
"""


# ---------------------------------------------------------------------------------------------------------------
# Complexity
"""
n = the number of points, k = how many points to return (k ≤ n).

Part           Rounds   Cost of one round                  Total
pushes         n        O(log n): one climb                O(n log n)
pops           k        O(log n): one sink                 O(k log n)
The two loops run one after another → add: O(n log n + k log n). k ≤ n, so the biggest part wins → O(n log n).

Space: the heap holds all n points → O(n). The result holds k points → O(k). Together O(n).

Optional, for revision later:
- heapify on a list of [distance, x, y] builds the heap in O(n) → O(n + k log n).
- a max-heap of size k (703 + 1046's negatives) → O(n log k) time, O(k) space.
"""


if __name__ == "__main__":
    tests = [
        ([[3, 3], [5, -1], [-2, 4]], 2, [[3, 3], [-2, 4]]),            # LeetCode example 2
        ([[1, 3], [-2, 2]], 1, [[-2, 2]]),                             # LeetCode example 1 (10 vs 8)
        ([[5, 5], [1, 1], [4, 4], [2, 2], [3, 3]], 3, [[1, 1], [2, 2], [3, 3]]),   # the heap list isn't sorted
        ([[0, 1], [1, 0]], 2, [[0, 1], [1, 0]]),                       # equal distances
    ]
    for cls in (SolutionFirst, Solution):
        print(cls.__name__)
        for points, k, expected in tests:
            given = [list(point) for point in points]                  # a fresh copy for each class (SolutionFirst changes its input)
            got = cls().kClosest(given, k)
            same = sorted(got) == sorted(expected)                     # "any order" → compare sorted
            print(" ", points, "k =", k, "→", got, "| expected", expected, "✅" if same else "❌",
                  "| input unchanged" if given == points else "| INPUT CHANGED")


# What I learned:
# - heapq compares lists/tuples element by element: put the value to order by FIRST ([distance, x, y]);
#   the rest only break ties.
# - Squared distance x² + y² keeps the order (distances are ≥ 0) and is an exact int; negative coordinates are fine.
# - A heap list is NOT sorted: only heap[0] is guaranteed. To get the k smallest, pop k times (never slice).
# - Slice ends are not included: [0:k+1] gives k + 1 items.
# - point.insert(...) changes the caller's list (the object itself); build a new list/tuple instead.
# - Unpacking: for x, y in points and distance, x, y = heappop(heap) read clearer than index numbers.
# - Time = rounds × cost of one round: n pushes × O(log n) + k pops × O(log n) = O(n log n).