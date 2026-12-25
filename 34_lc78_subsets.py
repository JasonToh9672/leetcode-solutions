# 78. Subsets
# https://leetcode.com/problems/subsets/
# Pattern: backtracking, take or skip each number (choose → explore → undo)
# Time complexity: O(n × 2^n), n = len(nums)
# Space complexity: O(n) for path and the call stack (the result itself holds O(n × 2^n) values)
# LeetCode runtime: 0 ms


# ---------------------------------------------------------------------------------------------------------------
# The problem in my words
r"""
nums = different numbers. Return EVERY subset, including the empty one, in any order.
[1, 2] → [1, 2], [1], [2], []

For each number there are only two choices: take it, or skip it.
The number itself isn't a choice. What I DO with it is.

                             []
                 /                      \
step 0        take 1                  skip 1
               [1]                      []
             /     \                  /     \
step 1   take 2   skip 2          take 2   skip 2
         [1, 2]    [1]              [2]      []

One box = one call of build(step). The bottom row = the answer.
"""


# ---------------------------------------------------------------------------------------------------------------
# Attempt 0 (crashed): I copied the for loop from the outfits lesson
"""
for choice in self.nums[step]:      → TypeError: 'int' object is not iterable
nums[step] is ONE number, so there is nothing to loop over.
(I also forgot to call self.build(0), so at first it only printed [].)
"""


# ---------------------------------------------------------------------------------------------------------------
# First attempt (mine): runs, but only goes LEFT
class SolutionFirst:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        self.nums = nums
        self.path = []
        self.result = []
        self.build(0)
        return self.result

    def build(self, step):
        if step == len(self.nums):
            self.result.append(list(self.path))
            return
        self.path.append(self.nums[step])
        self.build(step + 1)
        self.path.pop()
        # BUG: the skip branch is missing, so [1, 2, 3] gives only [[1, 2, 3]]


# ---------------------------------------------------------------------------------------------------------------
# Solution (take branch mine, skip line from the tutor)
class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        self.nums = nums
        self.path = []                          # ONE shared list: the numbers taken so far
        self.result = []                        # every finished subset
        self.build(0)
        return self.result

    def build(self, step):
        if step == len(self.nums):              # every number is decided → path is a finished subset
            self.result.append(list(self.path)) # save a COPY, because path keeps changing
            return
        # LEFT: take this number
        self.path.append(self.nums[step])       # A  take
        self.build(step + 1)                    # B  everything under "take"
        self.path.pop()                         # C  undo, so path is back to how it was
        # RIGHT: skip this number
        self.build(step + 1)                    # D  everything under "skip"


# ---------------------------------------------------------------------------------------------------------------
# Trace: nums = [1, 2]
"""
#   Inside               Line                        path after   result after
1   build(0)             A: take 1                   [1]          []
2   build(0)             B: call build(1)            [1]          []
3   build(1), 1st time   A: take 2                   [1, 2]       []
4   build(1), 1st time   B: call build(2) → save     [1, 2]       [[1,2]]
5   build(1), 1st time   C: undo 2                   [1]          [[1,2]]
6   build(1), 1st time   D: call build(2) → save     [1]          [[1,2],[1]]
7   build(0)             C: undo 1                   []           [[1,2],[1]]
8   build(0)             D: call build(1) again      []           [[1,2],[1]]
9   build(1), 2nd time   A: take 2                   [2]          [[1,2],[1]]
10  build(1), 2nd time   B: call build(2) → save     [2]          [[1,2],[1],[2]]
11  build(1), 2nd time   C: undo 2                   []           [[1,2],[1],[2]]
12  build(1), 2nd time   D: call build(2) → save     []           [[1,2],[1],[2],[]]

Between rows 6 and 7, build(1) is finished, so Python goes back to build(0).
build(0) had stopped at B, so it continues with C.
"""


# ---------------------------------------------------------------------------------------------------------------
# Complexity
"""
n = len(nums).

How many subsets? Every number doubles them (take or skip):
n = 1 → 2, n = 2 → 4, n = 3 → 8, n = 10 → 1,024. So 2 × 2 × ... (n times) = 2^n.

TIME:
  saving:  2^n subsets × O(n) to copy one path          = O(n × 2^n)
  calls:   1 + 2 + 4 + ... + 2^n = 2^(n+1) - 1 boxes,
           each does O(1) work besides the copy         = O(2^n)
  total = O(n × 2^n) + O(2^n)
        = O(n × 2^n)          ← keep the biggest

SPACE (the most held at the same moment):
  path:        at most n numbers                        = O(n)
  call stack:  at most n + 1 open calls                 = O(n)
  total = O(n), not counting the result
  The result holds 2^n subsets of up to n numbers       = O(n × 2^n)

2^n grows very fast, but the problem only allows n ≤ 10.
No solution can be much faster, because it must build all 2^n subsets.
"""


if __name__ == "__main__":
    tests = [
        ([1, 2, 3], [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]),   # LeetCode example 1
        ([0], [[], [0]]),                                                      # LeetCode example 2
        ([1, 2], [[1, 2], [1], [2], []]),                                      # the tree above
        ([-1, 5], [[-1, 5], [-1], [5], []]),                                   # a negative number
    ]
    for cls in (SolutionFirst, Solution):
        print(cls.__name__)
        for nums, expected in tests:
            got = cls().subsets(nums)
            same = sorted(got) == sorted(expected)      # any order is allowed → sort both before comparing
            print(" ", nums, "→", got, "✅" if same else "❌")


# What I learned:
# - Backtracking = choose → explore → undo: append, recursive call, pop.
# - For subsets, the choices are take or skip, so there are two recursive calls and no for loop.
# - How skip works: both calls are in the same step.
#   Before the second call, pop has removed this step's number,
#   so everything after it is built WITHOUT that number.
#   The next number is appended by the next call, build(step + 1), not by this step.
# - The two calls look the same. Only path is different when each one runs.
# - Recursion does the repeating: each call makes two more calls, like left and right in maxDepth (104).
# - When a call finishes, Python goes back to the caller and continues with its next line.
# - step belongs to each call, but path is shared by all of them, so only path needs an undo.
# - Save list(path), not path: otherwise every saved subset is the same list, and it ends up empty.
# - n numbers with 2 choices each → 2^n subsets. Copying one costs O(n) → O(n × 2^n).