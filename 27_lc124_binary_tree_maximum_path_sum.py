# 124. Binary Tree Maximum Path Sum
# https://leetcode.com/problems/binary-tree-maximum-path-sum/
# Pattern: DFS, return a value UP + track the overall best in self.best (same as 543 Diameter)
# Time complexity: O(n)
# Space complexity: O(h)
# LeetCode runtime: 14 ms

from collections import deque


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ---------------------------------------------------------------------------------------------------------------
# My attempts on the way (they ran, but gave wrong answers)
"""
Attempt 1:
    self.best = max(self.best, left + right)        # BUG 1: forgot node.val
    return node.val + left + right                   # BUG 2: returned BOTH sides to the parent

    Results: [1,2,3] → 5 (expected 6), [-10,9,20,null,null,15,7] → 51 (expected 42), [-3] → 0 (expected -3)
    - Bug 1: in 543 I counted EDGES, and a node isn't an edge. Here I add VALUES, and the top node is part of
      the path, so its value must be counted.
    - Bug 2: 51 is bigger than any real path. Node 20 returned 20 + 15 + 7 = 42, so the root's "path" used
      15 AND 7 AND went up to -10. That would pass through 20 twice. A path can't visit a node twice, so what
      a node RETURNS to its parent can only take ONE side.

Attempt 2:
    self.best = max(node.val, self.best, left + right)   # BUG: node.val as a separate choice, not ADDED
    return node.val + max(left, right)                    # fixed ✅

    Results: [1,2,3] → 5, [-3] → 0
    - Commas = separate choices: "me alone" OR "old best" OR "left + right WITHOUT me".
      The real path 2 → 1 → 3 = 6 was never on the list.
    - For a leaf, left + right = 0 + 0 = 0 became its own choice, and 0 beat -3.
      But 0 isn't a real path (a path with no nodes).
    - "Me alone" doesn't need its own choice: node.val + left + right already IS node.val when both sides are 0.
"""


# ---------------------------------------------------------------------------------------------------------------
# Solution (mine)
class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        self.best = float('-inf')       # -inf, not 0: the answer can be negative (all-negative tree → -1)
        self.best_down(root)            # its RETURN value is only the best path going down from the root;
                                        # the real answer may have its top somewhere else → we read self.best
        return self.best

    def best_down(self, node: TreeNode | None) -> int:
        # returns: the best sum of a path that STARTS at this node and goes DOWN one side (or stops here)
        # (I first called this method "sum"; renamed so it doesn't look like Python's built-in sum())
        if node is None:
            return 0                                    # a missing branch adds nothing (None would crash: 5 + None)
        left = max(0, self.best_down(node.left))        # a negative branch becomes 0 = "don't take that side"
        right = max(0, self.best_down(node.right))
        self.best = max(self.best, node.val + left + right)    # best path with its TOP here: BOTH sides allowed
        return node.val + max(left, right)                     # what the parent can EXTEND: ONE side only


"""
How it fits together (my words):
- Every path has one TOP node (the node nearest the root), not the node with the largest value.
- Every node gets a turn as the top. At each one there are 4 shapes: me alone, me + left, me + right,
  me + left + right. node.val + max(0, left) + max(0, right) picks the best of the 4 automatically.
- self.best remembers the best over all tops.
- The return value is different: going UP to a parent, the path can only continue down ONE side.

Two lines, two jobs:
Line                                                   Question it answers                       Sides
self.best = max(self.best, node.val + left + right)    best path with its top HERE (stops here)  both
return node.val + max(left, right)                     best path the PARENT can extend            one

Compared with 543:
                                543 Diameter                 124 Max Path Sum
Measure                         edges                        node values
Does the top node count?        no (a node isn't an edge)    yes (its value is in the sum)
Best path with its top here     left + right                 node.val + left + right
Return to the parent            1 + max(left, right)         node.val + max(left, right)
Negative branches               impossible                   max(0, ...) drops them
self.best starts at             0                            float('-inf')
"""


# ---------------------------------------------------------------------------------------------------------------
# Trace table (real run)
"""
Input: [-10, 9, 20, null, null, 15, 7]     Expected: 42

     -10
     /  \
    9    20
        /  \
      15    7

Order of the calls finishing (postorder: children first, then me):

node   left  right  through me (node.val + left + right)   self.best   returns (node.val + max(left, right))
9       0     0      9                                      9            9
15      0     0      15                                     15           15
7       0     0      7                                      15           7
20      15    7      42                                     42           35
-10     9     35     34                                     42           25

→ The best path, 15 → 20 → 7 = 42, has its top at 20, not at the root.
  The root's own best (9 → -10 → 20 → 15 = 34) is smaller, so self.best keeps 42.
  The root returns 25, but nobody uses it: maxPathSum returns self.best.

# Skip negative branches everywhere. Never skip the node itself.
"""


# ---------------------------------------------------------------------------------------------------------------
# Complexity
"""
Time: O(n)
- Every node is visited once, and each visit does a fixed amount of work (2 max, 1 add, 1 compare).
- Calls are also made on the None children: n nodes → n + 1 None calls → about 2n + 1 calls.
  1,000,000 nodes → about 2,000,001 calls. Constants are dropped → O(n).

Space: O(h), the call stack holds only the CURRENT path from the root down (finished calls leave).
- Balanced tree, 1,000,000 nodes → h ≈ 20 waiting calls.
- Straight line (LeetCode's max, 30,000 nodes) → 30,000 waiting calls.
  (On my own computer, Python's default recursion limit of about 1,000 would raise RecursionError
  for a line that long.)
- self.best is one number → O(1) extra.
"""


def build_tree(values):                       # [1, 2, 3] → a tree, returns the root
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        node = queue.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1                                  # always move to the next slot, even if values[i] was None
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root


if __name__ == "__main__":
    tests = [
        ([1, 2, 3], 6),                                                  # 2 → 1 → 3 (LeetCode example 1)
        ([-10, 9, 20, None, None, 15, 7], 42),                           # top at 20, not the root (example 2)
        ([1, -2, 3], 4),                                                 # the -2 branch is dropped
        ([2, -1], 2),                                                    # just the root alone
        ([-3], -3),                                                      # one node: a path needs at least 1 node
        ([-1, -2, -3], -1),                                              # all negative: still a real node
        ([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1], 48),     # bigger tree: 7 → 11 → 4 → 5 → 8 → 4 → 1
    ]
    for values, expected in tests:
        got = Solution().maxPathSum(build_tree(values))
        print(values, "→", got, "| expected", expected, "✅" if got == expected else "❌")


# What I learned:
# - 124 is 543 with VALUES instead of edges: same self.best, same "best here uses both sides, return uses one side".
# - The "top" of a path means the node nearest the root, not the largest value. Every node gets a turn as the top.
# - max(0, child) drops a branch that would make the sum worse: 0 means "don't take that side".
# - The top node's value must be ADDED (node.val + left + right). Writing it as a separate choice in max(...)
#   was a bug: commas are separate choices, + is one path.
# - A node returns ONE side to its parent, because going through both sides and then up would visit it twice.
# - None must return 0, not "nothing": a function with no return value gives None, and 5 + None crashes.
# - self.best starts at float('-inf'), because the answer can be negative (0 would beat every real path).