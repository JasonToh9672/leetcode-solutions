# 1448. Count Good Nodes in Binary Tree
# https://leetcode.com/problems/count-good-nodes-in-binary-tree/
# Time complexity:  O(n)
# Space complexity: O(h)  (h = height: about log n if balanced, n if a straight line)
# LeetCode runtime: 138 ms

from collections import deque


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# What "good" means: a node X is good if NO node on the path from the root down to X is GREATER than X.
# So a node only needs ONE number from the path above it: the BIGGEST value above it (max_above).
#   good  ⇔  node.val >= max_above      (EQUAL is still good: >=, not >)
#
# Two directions in one function:
#   DOWN: each node passes max(max_above, node.val) to BOTH children (each child gets its own copy)
#   UP:   each call returns how many good nodes are in its subtree: good + left count + right count


# ---------------------------------------------------------------------------------------------
# Attempt 0 (doesn't run, kept to remember why):
"""
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if root is None:
            return 0
        node = root
        good = 1
        max_node = node.val
        while node:
            if node.left.val > max_node:
                max_node = node.left.val
                good += 1
            if node.right.val > max_node:
                max_node = node.right.val
"""
# Why it can't work:
# 1. One pointer + while can only walk ONE path down (like 235), but 1448 must visit EVERY node, left AND right.
# 2. Siblings share max_node: in [3, 5, 4], the left child 5 sets max_node = 5,
#    then the right child 4 is compared with 5 and not counted. But 5 is BESIDE 4, not above it → 4 is good.
# 3. node.left.val crashes (AttributeError) when node.left is None; node never moves (infinite loop);
#    and > should be >= (equal is good).


# ---------------------------------------------------------------------------------------------
# First attempt (runs): recursion with an if / else, one return in each branch.
# My first tries: the else returned nothing (None → TypeError), then returned 0 without visiting the
# children (lost the good 3 under the bad 1 in example 1 → 3 instead of 4).
# Lesson: a node that is NOT good can still have good nodes below it → always visit both children.
class SolutionFirst:
    def goodNodes(self, root: TreeNode) -> int:
        return self.count_good(root, root.val)      # LeetCode: at least 1 node, so root.val is safe

    def count_good(self, node, max_above):
        if node is None:
            return 0
        if node.val >= max_above:
            max_above = node.val                    # I'm good → I'm the new biggest value on the path
            return 1 + self.count_good(node.left, max_above) + self.count_good(node.right, max_above)
        else:
            return 0 + self.count_good(node.left, max_above) + self.count_good(node.right, max_above)


# ---------------------------------------------------------------------------------------------
# Solution: the two returns differed in only 2 places (1/0, and the max passed down) → 2 variables, 1 return.
# Time:  O(n)  count_good runs once on every real node, doing a constant amount of work (1 comparison, 1 max)
#              plus once on every None child (a tree of n nodes has n + 1 None children)
#              1,000,000 nodes → about 2,000,000 calls
# Space: O(h)  the call stack holds one waiting call per level on the current path
#              balanced, 1,000,000 nodes → h ≈ 20 → about 20 calls waiting
#              straight line, 1,000,000 nodes → h = 1,000,000 → 1,000,000 calls waiting
#              (Python's default limit is about 1,000 levels → RecursionError on my machine;
#               LeetCode raises the limit, which is why it passes there)
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        return self.count_good(root, root.val)      # the root compares with itself → always good

    def count_good(self, node, max_above):
        if node is None:                            # no node → adds 0 to the count
            return 0
        good = 1 if node.val >= max_above else 0    # 1 if nothing above me is bigger
        new_max = max(max_above, node.val)          # the biggest value on the path, including me
        return good + self.count_good(node.left, new_max) + self.count_good(node.right, new_max)


# Trace on [3, 1, 4, 3, null, 1, 5]  → 4
#
#         3
#        / \
#       1   4
#      /   / \
#     3   1   5
#
# Call on node      max_above   good?        passes down   returns (good + left + right)
# 3 (root)          3           ✅ 1         3             1 + 1 + 2 = 4
# 1                 3           ❌ 0         3             0 + 1 + 0 = 1
# 3 (bottom left)   3           ✅ 1         3             1 + 0 + 0 = 1
# 4                 3           ✅ 1         4             1 + 0 + 1 = 2
# 1 (under 4)       4           ❌ 0         4             0 + 0 + 0 = 0
# 5                 4           ✅ 1         5             1 + 0 + 0 = 1
# None (any)        -           -            -             0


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
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root


if __name__ == "__main__":
    tests = [
        ([3, 1, 4, 3, None, 1, 5], 4),     # LeetCode example 1: the bad 1 still has a good child (3)
        ([3, 3, None, 4, 2], 3),           # LeetCode example 2: 3 under 3 is good (equal counts)
        ([1], 1),                          # LeetCode example 3: the root alone is always good
        ([-5, -6, -4], 2),                 # negative root: a starting value of 0 would wrongly say -5 isn't good
        ([3, 5, 4], 3),                    # siblings: 5 is beside 4, not above it → 4 is good
    ]
    for values, expected in tests:
        first = SolutionFirst().goodNodes(build_tree(values))
        final = Solution().goodNodes(build_tree(values))
        print(values, "→ first:", first, " final:", final, " expected:", expected,
              "✅" if first == final == expected else "❌")


# What I learned:
# - Recursion can pass information DOWN (an extra argument: max_above) and return information UP (the count)
#   in the same function
# - Each call gets its own copy of max_above, so siblings don't affect each other, and nothing needs undoing
#   when the recursion comes back up
# - One pointer with a while loop only walks ONE path (fine for 235), but here every node must be visited
# - A node that isn't good can still have good nodes below it → always visit both children
# - The root's starting value matters: root.val (or float('-inf')) works; 0 breaks with negative values
# - The return value was free, so I returned the count up instead of using self.count (543 needed self.best
#   because its return value was already used for the height)
# - Two returns that differ in only a few places → put the differences in variables, keep one return
# - x if condition else y = a one-line if/else that CHOOSES A VALUE (Java: condition ? x : y)