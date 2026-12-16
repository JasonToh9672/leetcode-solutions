# 1046. Last Stone Weight
# https://leetcode.com/problems/last-stone-weight/
# Pattern: max-heap with the negatives trick (heapq is a min-heap only, so store -stone)
# Time complexity: O(n log n), n = number of stones
# Space complexity: O(n) for the heap
# LeetCode runtime: 0

import heapq


# ---------------------------------------------------------------------------------------------------------------
# The problem in my words
"""
Each turn: take the two heaviest stones, y (heaviest) and x (second heaviest).
- x == y → both are destroyed
- x <  y → x is destroyed, y becomes y - x and goes BACK into the pile
Stop when at most one stone is left: return its weight, or 0 if none are left.

The game on [2, 7, 4, 1, 8, 1]:
Turn  Two heaviest  Result             Pile after
1     8, 7          8 - 7 = 1 back     2, 4, 1, 1, 1
2     4, 2          4 - 2 = 2 back     2, 1, 1, 1
3     2, 1          2 - 1 = 1 back     1, 1, 1
4     1, 1          equal: both gone   1
→ one stone left → 1

Every turn needs the two LARGEST → a max-heap. Python's heapq is a min-heap, so: the negatives trick.
Every heappush / heappop / heap[0] has a minus next to it.
"""


# ---------------------------------------------------------------------------------------------------------------
# First attempt (mine): runs on the example, but crashes when the last two stones are equal
class SolutionFirst:
    def lastStoneWeight(self, stones: list[int]) -> int:
        if not stones:
            return 0
        heap_max = []
        for stone in stones:
            heapq.heappush(heap_max, -stone)
        while len(heap_max) > 1:
            y = -heapq.heappop(heap_max)
            x = -heapq.heappop(heap_max)
            if x < y:
                heapq.heappush(heap_max, -(y - x))
        return -heap_max[0]  # BUG: if the last two stones were equal, the heap is EMPTY here → IndexError
                             # [2, 2] and [5, 3, 2] crash; the problem says return 0 when no stone is left


# ---------------------------------------------------------------------------------------------------------------
# Solution (mine): the same, plus "no stone left → 0"
class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        heap_max = []
        for stone in stones:
            heapq.heappush(heap_max, -stone)       # store -stone: the heaviest becomes the smallest stored value
        while len(heap_max) > 1:                   # at least two stones → one more turn
            y = -heapq.heappop(heap_max)           # heaviest (flip back to the real weight)
            x = -heapq.heappop(heap_max)           # second heaviest
            if x < y:                              # not equal → what's left of y goes back
                heapq.heappush(heap_max, -(y - x))
            # x == y → push nothing: both are destroyed
        return -heap_max[0] if heap_max else 0     # one stone left → its weight; none left (empty list is False) → 0
        # The old "if not stones: return 0" isn't needed: with [] the loop never runs and this line returns 0.


# ---------------------------------------------------------------------------------------------------------------
# Trace tables (real runs)
"""
Test 1: [2, 7, 4, 1, 8, 1]
After the pushes: heap_max = [-8, -7, -4, -1, -2, -1]   (a heap, not sorted; only heap_max[0] is guaranteed)

Turn  y (pop)  x (pop)  Action                 heap_max after
1     8        7        8 - 7 = 1 → push -1    [-4, -2, -1, -1, -1]
2     4        2        4 - 2 = 2 → push -2    [-2, -1, -1, -1]
3     2        1        2 - 1 = 1 → push -1    [-1, -1, -1]
4     1        1        equal → push nothing   [-1]
len(heap_max) = 1 → the loop stops → return -(-1) = 1

Test 2: [2, 2] (the case that crashed SolutionFirst)
After the pushes: [-2, -2]
Turn  y  x  Action                 heap_max after
1     2  2  equal → push nothing   []
len = 0 → the loop stops → heap_max is empty (False) → return 0
(SolutionFirst tried -heap_max[0] on [] → IndexError: list index out of range)
"""


# ---------------------------------------------------------------------------------------------------------------
# Complexity
"""
n = the number of stones.

Part                How many                               Cost of each                    Total
pushes at start     n                                      O(log n): one climb             O(n log n)
turns (while)       at most n - 1                          2 pops + at most 1 push         O(n log n)
                    (each turn removes at least 1 stone:   = O(log n)
                     2 out, at most 1 back in)

- Time: O(n log n). The log comes from each push/pop on a heap of at most n values
  (the heap is always full level by level, so its height is about log2(size)).
- Space: O(n): the heap holds at most n values (the stones list itself isn't counted).
- (Optional: heapify on a list of negatives would build the heap in O(n), but the turns are still O(n log n),
  so the total stays O(n log n).)
"""


if __name__ == "__main__":
    tests = [
        ([2, 7, 4, 1, 8, 1], 1),   # LeetCode example
        ([1], 1),                  # one stone: the loop never runs
        ([3, 7, 2], 2),            # 7 - 3 = 4, then 4 - 2 = 2
        ([2, 2], 0),               # equal pair → nothing left (crashed SolutionFirst)
        ([5, 3, 2], 0),            # 5 - 3 = 2, then 2 and 2 → nothing left (crashed SolutionFirst)
        ([10, 4, 2, 10], 2),       # equal heaviest pair first, then 4 - 2 = 2
    ]
    for cls in (SolutionFirst, Solution):
        print(cls.__name__)
        for stones, expected in tests:
            try:
                got = cls().lastStoneWeight(list(stones))   # list(...) = a copy, so each class gets the same input
            except IndexError as e:
                got = f"IndexError: {e}"
            print(" ", stones, "→", got, "| expected", expected, "✅" if got == expected else "❌")


# What I learned:
# - heapq is a min-heap only. For a max-heap, push -x: flipping the sign reverses the order,
#   so the largest value becomes the smallest stored value and sits at heap[0].
# - Every heappush / heappop / heap[0] in a max-heap needs its minus (push -x, read -heap[0], pop -heappop).
# - Check the end state of a loop: "while len > 1" can stop with 1 OR 0 values left,
#   so reading heap[0] afterwards needs a check (empty list → IndexError).
# - Test the edge cases from the problem text ("return 0 if none are left"): [2, 2], [5, 3, 2].
# - Time O(n log n): n pushes + at most n - 1 turns, each O(log n), because every turn removes at least one stone.