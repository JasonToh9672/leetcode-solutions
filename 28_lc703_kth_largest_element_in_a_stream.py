# 703. Kth Largest Element in a Stream
# https://leetcode.com/problems/kth-largest-element-in-a-stream/
# Pattern: min-heap of size k (keep only the k largest; the smallest of them, heap[0], is the k-th largest)
# Time complexity: __init__ O(n + (n - k) log n), each add O(log k)
# Space complexity: O(k) after __init__ (O(n) for a moment while copying nums)
# LeetCode runtime: 37 ms

import heapq


# ---------------------------------------------------------------------------------------------------------------
# How to read the problem (a DESIGN problem: the class itself is the answer)
"""
- k     = WHICH rank I want: the k-th largest. It's given once and never changes. (Not a starting value.)
- nums  = the values I already have at the start.
- add() = a new value arrives: keep it, then return the k-th largest of everything so far.
- "k-th largest" = count k places from the BIGGEST (descending order). Duplicates count separately:
  8, 5, 5, 4, 3, 2 → the 3rd largest is 5. (Check with k = 1: "1st largest" can only mean the maximum.)

LeetCode's input = two lists that pair up by index (method names, then their arguments):
    ["KthLargest", "add", "add", "add", "add", "add"]
    [[3, [4, 5, 8, 2]], [3], [5], [10], [9], [4]]
means:
    obj = KthLargest(3, [4, 5, 8, 2])    → returns nothing (null)
    obj.add(3), obj.add(5), obj.add(10), obj.add(9), obj.add(4)   → [null, 4, 5, 5, 8, 8]

Before, class Solution was only a wrapper: LeetCode called ONE method ONCE. Here LeetCode creates ONE object
and calls add() MANY times, so the object must REMEMBER things between calls (on self: self.k, self.heap).
"""


# ---------------------------------------------------------------------------------------------------------------
# First solution (mine): a normal list + sort on every add
class KthLargestFirst:

    def __init__(self, k: int, nums: list[int]):
        self.k = k
        self.nums = list(nums)  # a COPY of nums, so append() in add() doesn't change the caller's list
                                # list() loops through the iterable and copies its elements into a new list

    def add(self, val: int) -> int:
        self.nums.append(val)
        sort_list = sorted(self.nums, reverse=True)   # sort in DESCENDING order
        return sort_list[self.k - 1]                  # k counts from 1, the index from 0 → k - 1


# ---------------------------------------------------------------------------------------------------------------
# My attempts on the way to the heap version
"""
Attempt 1 (crashed):
    self.heap = heapq.heapify(nums)              # BUG 1: heapify changes the list IN PLACE and returns None
    if self.k > len(self.heap): heappop(...)     # BUG 2: the wrong way round (pop when the heap has TOO MANY)
    return self.heap[self.k - 1]                 # BUG 3: a heap list isn't sorted, so heap[k - 1] means nothing
    → TypeError: heappush() argument 1 must be list, not None
    - heapify works like list.sort(): it changes the list and returns nothing (x = my_list.sort() is None too).
    - The only reliable value in a heap is heap[0], the smallest.

Attempt 2 (ran, test 1 wrong: [3, 4, 5, 5, 5] instead of [4, 5, 5, 8, 8]):
    self.heap = list(nums); heapq.heapify(self.heap)     # no trimming in __init__
    - The heap started with 4 values for k = 3 ([2, 4, 8, 5]). heapify only rearranges, it throws nothing away.
    - add() pops only once per push, so the heap never got back down to k, and heap[0] was the 4th largest.
    - Tests 2 and 3 passed only because their nums had FEWER than k values.

Attempt 3 (correct): pop (len - k) times with for i in range(difference) in __init__.
    Improved to a while loop: "while the heap holds more than k, pop" reads exactly like the rule.
"""


# ---------------------------------------------------------------------------------------------------------------
# Solution (mine): a min-heap holding only the k largest
class KthLargest:

    def __init__(self, k: int, nums: list[int]):
        self.k = k
        self.heap = list(nums)        # a COPY, so heapify/heappop don't change the caller's list
        heapq.heapify(self.heap)      # O(n): rearranges the list into a heap (in place, returns None)
        while len(self.heap) > self.k:
            heapq.heappop(self.heap)  # throw away the smallest until only the k largest are left

    def add(self, val: int) -> int:
        heapq.heappush(self.heap, val)
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)  # remove the smallest, so the heap holds only the k largest
        return self.heap[0]           # the smallest of the k largest = the k-th largest


"""
Concept: keep throwing away the smallest (heappop) until only k values are left.
Then the smallest of those k (heap[0]) is the k-th largest.
e.g. 2nd largest of [4, 5, 8, 2]: pop 2, pop 4 → [5, 8] → heap[0] = 5

Why the heap doesn't need to be sorted:
- It only ever needs ONE thing: "who is the smallest?" (to throw it away, or to return it).
- A value smaller than the k-th largest can never become the answer later (new values only add to the top),
  so it's safe to throw it away for good.

add() step by step:
- While the heap holds FEWER than k values (at the start, if nums was short): push only, no pop → it grows to k.
- Once it holds k: one in, one out → the size stays k.
- A too-small new value is pushed and popped straight away (it could never be the answer).
"""


# ---------------------------------------------------------------------------------------------------------------
# Trace tables (real runs)
"""
Test 1: KthLargest(3, [4, 5, 8, 2]), k = 3
__init__: heapify → [2, 4, 8, 5] (4 values) → pop 2 → [4, 5, 8] (3 = k)

Call      After push (size)     Pop?               Heap now      Returns
add(3)    [3, 4, 8, 5] (4)      yes → removes 3    [4, 5, 8]     4
add(5)    [4, 5, 8, 5] (4)      yes → removes 4    [5, 5, 8]     5
add(10)   [5, 5, 8, 10] (4)     yes → removes 5    [5, 10, 8]    5
add(9)    [5, 9, 8, 10] (4)     yes → removes 5    [8, 9, 10]    8
add(4)    [4, 8, 10, 9] (4)     yes → removes 4    [8, 9, 10]    8
→ The heap starts FULL (k values), so every add is one in, one out.

Test 2: KthLargest(1, []), k = 1
__init__: the heap is empty ([]). Nothing to trim.

Call      After push (size)     Pop?                    Heap now   Returns
add(-3)   [-3] (1)              no (1 isn't > k = 1)    [-3]       -3
add(-2)   [-3, -2] (2)          yes → removes -3        [-2]       -2
add(-4)   [-4, -2] (2)          yes → removes -4        [-2]       -2
add(0)    [-2, 0] (2)           yes → removes -2        [0]        0
add(4)    [0, 4] (2)            yes → removes 0         [4]        4
→ The first add only GROWS the heap (0 → 1 = k). add(-4): pushed and popped straight away.

Test 3: KthLargest(2, [0]), k = 2
__init__: heapify → [0] (1 value, fewer than k). Nothing to trim.

Call      After push (size)     Pop?                    Heap now   Returns
add(-1)   [-1, 0] (2)           no (2 isn't > k = 2)    [-1, 0]    -1
add(1)    [-1, 0, 1] (3)        yes → removes -1        [0, 1]     0
add(-2)   [-2, 1, 0] (3)        yes → removes -2        [0, 1]     0
add(-4)   [-4, 1, 0] (3)        yes → removes -4        [0, 1]     0
add(3)    [0, 1, 3] (3)         yes → removes 0         [1, 3]     1
"""


# ---------------------------------------------------------------------------------------------------------------
# Complexity (LeetCode's limits: up to 10,000 starting values and 10,000 add calls; k up to 10,000)
"""
First solution (list + sort):
- __init__: copies nums → O(n).
- each add: sorts ALL values so far. O(n log n) on paper; Python's sort is faster on an almost-sorted list,
  but it still looks at every value → at least O(n), with n growing up to ~20,000.
  10,000 add calls × up to ~20,000 values → roughly 200 million steps.
- Space: keeps every value → O(n).

Heap solution:

- __init__: heapify O(n) + up to (n - k) pops × O(log n).
  10,000 values, k = 3 → about 10,000 + 9,997 × 14 ≈ 150,000 steps, ONCE.
- each add: one push + at most one pop on a heap of size k → O(log k).
  k = 3 → ~2 swaps. k = 10,000 → ~14 swaps. 10,000 add calls → at most ~140,000 steps in total.
- Space: the heap holds only k values → O(k) after __init__.
  (list(nums) copies all n values for a moment, before the trimming.)

How these are counted: total time = how many operations × the cost of each one.

Part                How many                  Cost of each                           Total
heapify             once                      O(n)                                   O(n)
pops in __init__    n - k                     O(log n): one sink down ~n values       O((n - k) · log n)
each add            1 push + at most 1 pop    O(log k): the heap holds only ~k values O(log k)

- The pops in __init__ are NOT O(n - k): that would mean each pop costs 1 step, but a pop sinks down
  ~log2(n) levels. e.g. n = 10,000, k = 3: 9,997 pops × ~14 levels ≈ 140,000 steps.
- For interviews: "each add is O(log k), because the heap only ever holds k values"
  (and __init__ is O(n log n) at worst, once).



O(log k) here is guaranteed (not O(h) that could be O(n)), because a heap is always filled level by level
with no gaps, so its height is always about log2(size).
"""


if __name__ == "__main__":
    tests = [
        (3, [4, 5, 8, 2], [3, 5, 10, 9, 4], [4, 5, 5, 8, 8]),       # LeetCode example: nums has MORE than k
        (1, [], [-3, -2, -4, 0, 4], [-3, -2, -2, 0, 4]),            # empty nums: the heap grows on the first add
        (2, [0], [-1, 1, -2, -4, 3], [-1, 0, 0, 0, 1]),             # FEWER than k at the start
        (3, [10, 1, 9, 2, 8, 3, 7], [5, 11], [8, 9]),               # 7 values, k = 3: __init__ pops 4 times
    ]
    for cls in (KthLargestFirst, KthLargest):
        print(cls.__name__)
        for k, nums, adds, expected in tests:
            obj = cls(k, nums)
            got = [obj.add(val) for val in adds]
            print(" ", k, nums, adds, "→", got, "| expected", expected, "✅" if got == expected else "❌")

    start = [4, 5, 8, 2]
    KthLargest(3, start)
    print("caller's list untouched:", start, "✅" if start == [4, 5, 8, 2] else "❌")


# What I learned:
# - A min-heap (heapq) gives the SMALLEST value instantly (heap[0]); push and pop are O(log n).
#   Its list is NOT sorted (level order), so heap[0] is the only index that means anything.
# - k-th largest = keep only the k largest in a min-heap; the smallest of them (heap[0]) is the answer.
#   Smaller values can be thrown away for good: they can never become the answer later.
# - "k-th largest" counts from the biggest, and duplicates count separately (8, 5, 5 → the 3rd largest is 5).
# - A design problem: LeetCode creates ONE object and calls add() many times, so the state lives on self.
#   LeetCode's input is two lists that pair up by index (method names + their arguments).
# - heapq.heapify (like list.sort) changes the list IN PLACE and returns None: self.heap = heapify(...) is a bug.
# - = makes a name refer to something (never affects other names); heapify/append/heappush change the object
#   itself, so every name for that same list sees it. list(nums) makes a separate copy.
# - __init__ needs a while loop (any number of extra values); add() needs one if (one push = at most one extra).
# - Total time = how many operations × the cost of each (n - k pops × O(log n) each, not O(n - k)).