# 39. Combination Sum
# https://leetcode.com/problems/combination-sum/
# Pattern: backtracking, take or skip (78), but after TAKE stay on the same number
# Time complexity: O(k × 2^(n + k)) upper bound, n = len(candidates), k = target / smallest candidate
# Space complexity: O(n + k) for path and the call stack, not counting the result
# LeetCode runtime: 11 ms


# ---------------------------------------------------------------------------------------------------------------
# The problem in my words
r"""
candidates = different numbers. Return every group that adds up to target.
The same number may be used many times. [2, 2, 3] and [3, 2, 2] are the same group.

My tree for [2, 3], target = 5 (each box = path, then its total):

                                       [] 0
                        /                                \
                    take 2                              skip 2
                    [2] 2                                [] 0
              /               \                       /        \
          take 2             skip 2               take 3      skip 3
         [2,2] 4             [2] 2                [3] 3      none left
        /       \           /      \             /      \
    take 2     skip 2    take 3   skip 3     take 3    skip 3
   [2,2,2] 6  [2,2] 4   [2,3] 5  none left  [3,3] 6   none left
   too big    /     \     SAVE              too big
          take 3   skip 3
        [2,2,3] 7  none left
         too big

From paper to code:
- the number beside each box   → total, passed into each call
- SAVE / too big / none left   → three checks at the top of build
- the two lines under a box    → two build calls at the bottom
"""


# ---------------------------------------------------------------------------------------------------------------
# First attempt (mine, from a skeleton): finds the right answers, but saves them wrongly
class SolutionFirst:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        self.nums = candidates
        self.target = target
        self.path = []
        self.result = []
        self.build(0, 0)
        return self.result

    def build(self, step, total):
        if total == self.target:
            self.result.append(self.path)       # BUG: saves the ONE shared list, not a copy.
            return                              # Every pop changes it, so at the end it is [].
        if total > self.target:
            return
        if step == len(self.nums):
            return
        self.path.append(self.nums[step])
        self.build(step, total + self.nums[step])
        self.path.pop()
        self.build(step + 1, total)


# ---------------------------------------------------------------------------------------------------------------
# Solution (mine, from a skeleton)
class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        self.nums = candidates
        self.target = target
        self.path = []                                  # ONE shared list: the numbers taken so far
        self.result = []
        self.build(0, 0)                                # step 0, total 0 → the top box: [] 0
        return self.result

    def build(self, step, total):
        # Am I finished?
        if total == self.target:                        # found one → save a COPY
            self.result.append(list(self.path))
            return
        if total > self.target:                         # too big: adding more can't fix it
            return
        if step == len(self.nums):                      # no numbers left
            return

        # LEFT: take this number, and STAY on it (it may be taken again)
        self.path.append(self.nums[step])
        self.build(step, total + self.nums[step])
        self.path.pop()                                 # undo path; total needs no undo (each call has its own)

        # RIGHT: skip this number for good, and move to the next one
        self.build(step + 1, total)


# ---------------------------------------------------------------------------------------------------------------
# Trace: candidates = [2, 3], target = 4
"""
#   Looking at   path      total   What happens
1   2            []        0       split: take 2 or skip 2
2   2 (again)    [2]       2       split: take 2 or skip 2
3   2 (again)    [2, 2]    4       SAVE
4   3            [2]       2       split: take 3 or skip 3
5   3 (again)    [2, 3]    5       too big, stop
6   none left    [2]       2       stop
7   3            []        0       split: take 3 or skip 3
8   3 (again)    [3]       3       split: take 3 or skip 3
9   3 (again)    [3, 3]    6       too big, stop
10  none left    [3]       3       stop
11  none left    []        0       stop
→ [[2, 2]]
"""


# ---------------------------------------------------------------------------------------------------------------
# Complexity
"""
n = len(candidates).
k = target / smallest candidate = the most numbers a path can hold.
    e.g. target 40, smallest 2 → k = 20 (2 + 2 + ... twenty times).

SPACE:
  path:        at most about k numbers                      = O(k)
  call stack:  one way down has at most about k takes
               and n skips                                  = O(n + k)
  total = O(k) + O(n + k)
        = O(n + k)

TIME:
  One way down is at most about n + k steps.
  Each box splits into at most 2 → at most about 2^(n + k) boxes.
  Saving an answer copies up to k numbers.
  total = O(k × 2^(n + k))

This is an UPPER BOUND: the real number is much smaller, because "too big" stops most branches early.
Real runs: [2, 3], target 5 → 15 boxes. [2, 3, 6, 7], target 7 → 55 boxes.
In an interview: "exponential, about 2 to the depth of the tree, and the depth is at most n + target / smallest".
"""


if __name__ == "__main__":
    tests = [
        ([2, 3, 6, 7], 7, [[2, 2, 3], [7]]),                    # LeetCode example 1
        ([2, 3, 5], 8, [[2, 2, 2, 2], [2, 3, 3], [3, 5]]),      # LeetCode example 2
        ([2], 1, []),                                           # LeetCode example 3: no answer
        ([2, 3], 5, [[2, 3]]),                                  # my tree
        ([2, 3], 4, [[2, 2]]),                                  # the trace
        ([2], 2, [[2]]),                                        # the first take is already the answer
    ]
    for cls in (SolutionFirst, Solution):
        print(cls.__name__)
        for candidates, target, expected in tests:
            got = cls().combinationSum(candidates, target)
            same = sorted(got) == sorted(expected)              # any order is allowed
            print(" ", candidates, target, "→", got, "✅" if same else "❌")


# What I learned:
# - 39 = 78's take or skip with one change: after taking, stay on the same step, so it can be taken again.
# - Skip moves to step + 1 and never goes back, so [3, 2, 2] can't appear after [2, 2, 3].
# - Three endings at the top: total == target (save), total > target (stop), no numbers left (stop).
# - "Too big" also stops the recursion: without it, taking 2 again would never end.
# - total is a parameter, so each call has its own and it needs no undo. path is shared, so it needs one.
# - Save list(self.path), not self.path: right number of answers but all empty = I forgot the copy.
# - From tree to code: one box = one call. First "am I finished?", then the two branches.