# 226. Invert Binary Tree
# https://leetcode.com/problems/invert-binary-tree/
# Time complexity: O(n) because every node is visited once
# Space complexity: O(h), h = the height of the tree (worst case O(n) for a "line", O(log n) if balanced)
# LeetCode runtime: 0 ms

from collections import deque


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# First attempt (wrong: no return at the end)
"""
class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        if root is None:
            return root
        root.left, root.right = root.right, root.left
        self.invertTree(root.left)
        self.invertTree(root.right)
"""
# The tree WAS inverted, but the function returned None: a function with no return at the end returns None,
# so LeetCode received None (an empty tree) instead of the root.

# -------------------------------------------------------------------------------------------------
# Second attempt
# Time complexity: O(n)
# Space complexity: O(h)
class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        if root is None:                                   # an empty spot: nothing to swap
            return root
        root.left, root.right = root.right, root.left      # my job: swap MY two children (each moves with its whole subtree)
        self.invertTree(root.left)                         # ask each child to mirror its own tree (changes happen in place)
        self.invertTree(root.right)
        return root                                        # give back this node: for the first call, that's the answer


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


def tree_to_list(root):                     # a tree → [4, 2, 7, 1, 3, 6, 9] (LeetCode's format)
    values = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        if node is None:
            values.append(None)
        else:
            values.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
    while values and values[-1] is None:
        values.pop()
    return values


if __name__ == "__main__":
    sol = Solution()
    print(tree_to_list(sol.invertTree(build_tree([4, 2, 7, 1, 3, 6, 9]))))   # [4, 7, 2, 9, 6, 3, 1]  (LeetCode example 1)
    print(tree_to_list(sol.invertTree(build_tree([2, 1, 3]))))               # [2, 3, 1]              (LeetCode example 2)
    print(tree_to_list(sol.invertTree(build_tree([1, 2]))))                  # [1, None, 2]           (the only child moves from left to right)
    print(tree_to_list(sol.invertTree(build_tree([1]))))                     # [1]                    (one node: nothing to swap)
    print(tree_to_list(sol.invertTree(build_tree([]))))                      # []                     (empty tree)


# What I learned:
# - Invert = a mirror image: left and right swap at every level, not just the top.
# - Each node's job: swap only own two children, then ask each child to do the same inside its own tree.
#   Swapping a child moves it together with its whole subtree (its arrows stay attached).
#
#     order | node | swaps children | then asks
#       1   |  4   |  2 <-> 7       | 7, then 2
#       2   |  7   |  6 <-> 9       | 9, then 6 (leaves: nothing to do)
#       3   |  2   |  1 <-> 3       | 3, then 1 (leaves: nothing to do)
#
# - One-line swap: root.left, root.right = root.right, root.left works because Python builds the right side first
#   (a saved copy of the old values). Two separate lines would lose the left child.
#   Same rule as linked lists: save before you change an arrow.
# - Each return goes back only ONE step, to the function that called it.
#   The base case's "return root" (None) goes back to the leaf's call, not to LeetCode.
#   LeetCode receives what the FIRST call returns, so "return root" at the end is needed.
# - 104 vs 226: 104 collects depths(numbers) from the children and combines them; 226 changes the tree in place,
#   so the children's return values can be ignored.
#
# Help I had: the tutor showed that my first attempt returned None (the tree itself was inverted),
# explained the one-line swap, gave a step-by-step trace with pictures, and explained why each return goes back only one step.