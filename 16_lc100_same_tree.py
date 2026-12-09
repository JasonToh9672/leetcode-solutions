# 100. Same Tree
# https://leetcode.com/problems/same-tree/
# Time complexity: O(n) because each pair of nodes is checked at most once (n = nodes in the smaller tree)
# Space complexity: O(h), h = the height of the tree (worst case O(n) for a "line", O(log n) if balanced)
# LeetCode runtime: 0 ms

from collections import deque


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# First attempt (wrong order: "either is None" checked first)
"""
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        if p is None or q is None:
            return False
        ...
"""
# This also returns False when BOTH are None. Every tree has empty spots at the bottom,
# so even two identical trees came out "not the same" ([1] vs [1] → False).

# Second attempt (crashes in one order)
"""
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        if p is None and q is None:
            return True
        if p is None and q is not None:
            return False
        if p.val != q.val:
            return False
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
"""
# Only catches "p is None, q is a node". When p is a node and q is None ([1] vs []),
# it reaches q.val → AttributeError: 'NoneType' object has no attribute 'val'.

# -------------------------------------------------------------------------------------------------
# Third attempt
# Time complexity: O(n)
# Space complexity: O(h)
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        if p is None and q is None:          # two empty spots are the same
            return True
        if p is None or q is None:           # only ONE is empty (both-empty was already handled above)
            return False
        if p.val != q.val:                   # both are real nodes here, so .val is safe
            return False
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)   # both pairs must match


def build_tree(values):                     # [4, 2, 7, 1, 3, 6, 9] → a tree, returns the root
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
    sol = Solution()
    print(sol.isSameTree(build_tree([1, 2, 3]), build_tree([1, 2, 3])))         # True   (LeetCode example 1)
    print(sol.isSameTree(build_tree([1, 2]), build_tree([1, None, 2])))         # False  (LeetCode example 2: 2 is on different sides)
    print(sol.isSameTree(build_tree([1, 2, 1]), build_tree([1, 1, 2])))         # False  (LeetCode example 3: same values, different places)
    print(sol.isSameTree(build_tree([1, None, 2]), build_tree([1, 2])))         # False  (the other order)
    print(sol.isSameTree(build_tree([]), build_tree([])))                       # True   (two empty trees)
    print(sol.isSameTree(build_tree([1]), build_tree([])))                      # False  (crashed in the second attempt)
    print(sol.isSameTree(build_tree([]), build_tree([1])))                      # False  (the other order)


# What I learned:
# - Recursion on TWO trees at once: I'm a PAIR of nodes (p, q). I check my own pair,
#   then ask the left pair and the right pair "are you the same?".
#
#     case                          | same?
#     both None                     | True
#     only one is None              | False
#     both nodes, different values  | False
#     both nodes, same value        | ask the children: left pair and right pair
#
# - The ORDER of the ifs matters: each if removes some cases.
#   After "both None" is handled, "p is None or q is None" can only mean exactly one is None.
#   By the 3rd if, neither is None, so .val can't crash.
# - Checking only p.left.val == q.left.val looks one level down only, and crashes on an empty child (None).
#   Asking the children with recursion checks ALL levels.
# - Short-circuit: "and" skips the right side if the left side is already False;
#   "or" skips the right side if the left side is already True. Python does it automatically.
#   Put the safety check on the left (like "authorization is None or ..." in Session 20).
#
# Help I had: the tutor explained "a pair of nodes" with helpers, gave the cases table (I filled it in),
# showed failing traces ([1] vs [1] for the first attempt, [1] vs [] for the second),
# and hinted that my original "p is None or q is None" line was right, just in the wrong place.