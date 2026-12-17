# 215. Kth Largest Element in an Array
# https://leetcode.com/problems/kth-largest-element-in-an-array/
# Pattern: min-heap trimmed to k values → heap[0] is the k-th largest (703's __init__, used once)
# Time complexity: O(n + (n - k) log n) → O(n log n) worst case (k = 1); n = len(nums)
# Space complexity: O(n): the heap starts with all n values
# LeetCode runtime: 91 ms

import heapq


# ---------------------------------------------------------------------------------------------------------------
# The problem in my words
"""
Return the k-th LARGEST value of nums: count from the biggest, duplicates count separately.
[3, 2, 3, 1, 2, 4, 5, 5, 6], k = 4 → 6, 5, 5, 4 → 4 (the two 5s are the 2nd and 3rd largest)

It's 703 without the stream: all values arrive at once, so one method is enough (no state on self).
Same idea: keep only the k largest in a MIN-heap; the smallest of them (heap[0]) is the k-th largest.

First attempt: none separate. I went straight to the heap (my 703 __init__ lines).
"""


# ---------------------------------------------------------------------------------------------------------------
# Solution (mine): copy + heapify all, then pop until only k are left
class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        heap = list(nums)               # a COPY, so heapify/heappop don't change the caller's list: O(n)
        heapq.heapify(heap)             # rearrange into a min-heap, in place: O(n)
        while len(heap) > k:            # n - k rounds
            heapq.heappop(heap)         # throw away the smallest: O(log n) each
        return heap[0]                  # the smallest of the k largest = the k-th largest


# ---------------------------------------------------------------------------------------------------------------
# For comparison (tutor-written, the other option): the heap never grows past k
class SolutionSizeK:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        heap = []
        for num in nums:                # n rounds
            heapq.heappush(heap, num)   # O(log k): the heap holds at most k + 1 values
            if len(heap) > k:
                heapq.heappop(heap)     # O(log k)
        return heap[0]
    # Time O(n log k), space O(k). Better when k is small (k = 1, n = 1,000,000: ~1 million steps vs ~21 million).

    # Why O(log k) per push/pop, not O(log n):
    # - Solution puts ALL n values into the heap first (list(nums) + heapify), so the heap size is n
    #   → each pop costs O(log n).
    # - Here I push inside the loop, and as soon as the heap grows past k I pop straight away,
    #   so the heap never holds more than k + 1 values (k + 1 only for a moment, between push and pop).
    # - A push/pop costs about the heap's height, and the height depends on the heap's size NOW
    #   (≤ k + 1), not on len(nums) → O(log k) each.
    # - n values still pass through, one per round → n rounds × O(log k) = O(n log k). Space O(k).


# ---------------------------------------------------------------------------------------------------------------
# Trace tables (real runs), nums = [3, 2, 1, 5, 6, 4], k = 2
"""
Solution (heapify all, then pop until k are left):
heapify → [1, 2, 3, 5, 6, 4]   (6 values; only heap[0] is guaranteed)

Pop  Removes  heap after         len
1    1        [2, 4, 3, 5, 6]    5
2    2        [3, 4, 6, 5]       4
3    3        [4, 5, 6]          3
4    4        [5, 6]             2 = k → stop
return heap[0] = 5

SolutionSizeK (push one by one, pop when len > k):
Push  Pop?        heap after
3     no          [3]
2     no          [2, 3]
1     yes → 1     [2, 3]
5     yes → 2     [3, 5]
6     yes → 3     [5, 6]
4     yes → 4     [5, 6]
return heap[0] = 5
"""


# ---------------------------------------------------------------------------------------------------------------
# Complexity (every step written out)
"""
n = len(nums), k = which largest (1 ≤ k ≤ n).

Solution:
  copy O(n) + heapify O(n) + (n - k) pops × O(log n)
= O(2n + (n - k) log n)
= O(n + (n - k) log n)              ← drop the constant 2
worst case: k = 1 (the most pops)
= O(n + (n - 1) log n)
= O(n + n log n - log n)            ← expand
= O(n log n)                        ← keep the fastest-growing term
(Best case k = n: 0 pops → O(n). The "- k log n" part only makes it smaller, so O(n log n) is a safe upper bound.)
Space: the heap starts with all n values → O(n).

SolutionSizeK:
  n rounds × (1 push + at most 1 pop) × O(log k)
= O(n log k)
Space: the heap holds at most k + 1 values → O(k).

n = 1,000,000 (log2 n ≈ 20), k = 1:
  Solution:      1,000,000 (heapify) + 999,999 pops × ~20 ≈ 21 million steps
  SolutionSizeK: 1,000,000 rounds × ~1 (log2 1 = 0, but each push/pop is at least 1 step) ≈ 1-2 million steps
"""


if __name__ == "__main__":
    tests = [
        ([3, 2, 1, 5, 6, 4], 2, 5),               # LeetCode example 1
        ([3, 2, 3, 1, 2, 4, 5, 5, 6], 4, 4),      # LeetCode example 2: duplicates count separately
        ([3, 2, 1, 5, 6, 4], 1, 6),               # k = 1 → the maximum
        ([3, 2, 1, 5, 6, 4], 6, 1),               # k = len(nums) → the minimum (no pops)
        ([7], 1, 7),                              # one value
        ([-1, -5, -3], 2, -3),                    # negative numbers
    ]
    for cls in (Solution, SolutionSizeK):
        print(cls.__name__)
        for nums, k, expected in tests:
            got = cls().findKthLargest(nums, k)
            print(" ", nums, "k =", k, "→", got, "| expected", expected, "✅" if got == expected else "❌")

    start = [3, 2, 1, 5, 6, 4]
    Solution().findKthLargest(start, 2)
    print("caller's list untouched:", start, "✅" if start == [3, 2, 1, 5, 6, 4] else "❌")


# What I learned:
# - 215 = 703 without the stream: keep only the k largest in a min-heap; heap[0] is the k-th largest.
# - list(nums) before heapify: heapify changes the list in place, so copy first to keep the caller's list.
# - Big-O simplification, step by step: add the parts → drop constants (2n → n) → plug in the worst-case
#   value (k = 1) → expand → keep the fastest-growing term. I first wrote O(n) by dropping the log n part,
#   but (n - k) log n is the biggest part when k is small.
# - Write O((n - k) log n) with parentheses: O(n-k log n) reads as n - (k log n).
# - Trade-off: heapify all = O(n log n) time, O(n) space; a heap capped at k = O(n log k) time, O(k) space.