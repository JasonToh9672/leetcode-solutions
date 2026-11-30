# 543. Diameter of Binary Tree
# https://leetcode.com/problems/diameter-of-binary-tree/
# Time complexity: O(n) because each node is visited once
# Space complexity: O(h) because of the waiting recursive calls (h = height; O(n) for a "line" tree)
# LeetCode runtime: 4 ms

from collections import deque


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# First attempt
# Time complexity: O(n²) because maxDepth walks a whole subtree, and it's called at every node
# Space complexity: O(h)
"""
class Solution:
    def diameterOfBinaryTree(self, root: TreeNode | None) -> int:
        if root is None:                                          # an empty tree has no path
            return 0
        return max(
            self.maxDepth(root.left) + self.maxDepth(root.right),   # the bend at THIS node (ADD both sides)
            self.diameterOfBinaryTree(root.left),                    # the best bend anywhere in the left tree
            self.diameterOfBinaryTree(root.right),                   # the best bend anywhere in the right tree
        )

    def maxDepth(self, root: TreeNode | None) -> int:
        if root is None:                    # an empty spot is 0 levels deep
            return 0
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))   # me + my DEEPER child (PICKS one side)
"""

# -------------------------------------------------------------------------------------------------
# Second attempt
# Time complexity: O(n)
# Space complexity: O(h)

class Solution:
    def diameterOfBinaryTree(self, root: TreeNode | None) -> int:
        self.best = 0               # created HERE (no __init__ needed); reset once per tree, before the walk
        self.height(root)           # one walk over the tree; its return value isn't needed here
        return self.best            # the answer was written down during the walk

    def height(self, node: TreeNode | None) -> int:
        if node is None:                            # an empty spot is 0 levels deep
            return 0
        left = self.height(node.left)               # ask the left child for its height
        right = self.height(node.right)             # ask the right child for its height
        self.best = max(self.best, left + right)    # job 2: is the bend at ME the best so far? (ADD both sides)
        return 1 + max(left, right)                 # job 1: my height, passed UP to my parent (PICK one side)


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
    sol = Solution()
    print(sol.diameterOfBinaryTree(build_tree([1, 2, 3, 4, 5])))                      # 3  (LeetCode example 1)
    print(sol.diameterOfBinaryTree(build_tree([1, 2])))                               # 1  (LeetCode example 2)
    print(sol.diameterOfBinaryTree(build_tree([1])))                                  # 0  (one node, no edge)
    print(sol.diameterOfBinaryTree(build_tree([])))                                   # 0  (empty tree)
    print(sol.diameterOfBinaryTree(build_tree([1, 2, None, 3, 4, 5, None, None, 6])))  # 4  (the longest path doesn't go through the root)


# Trace for [1, 2, None, 3, 4, 5, None, None, 6] (second attempt; fill in the blanks)
#
#             1
#            /
#           2
#          / \
#         3   4
#        /     \
#       5       6
#
#   order | node | left | right | bend (left + right) | self.best after   | returns (1 + max)
#   ------+------+------+-------+---------------------+-------------------+------------------
#     1   |  5   |  0   |   0   |         0           | max(0, 0) = 0     |       1
#     2   |  3   |  1   |   0   |         1           | max(0, 1) = 1     |       2
#     3   |  6   |  0   |   0   |         0           | max(1, 0) = 1     |       1
#     4   |  4   |  0   |   1   |         1           | max(1, 1) = 1     |       2
#     5   |  2   |  2   |   2   |         4           | max(1, 4) = 4     |       3
#     6   |  1   |  3   |   0   |         3           | max(4, 3) = 4     |       4
#
#   answer = self.best = 4   (the bend at node 2, not at the root)


# What I learned:
# - The diameter counts edges (not nodes), between ANY two nodes, so it doesn't have to go through the root.
# - Every path has one highest node where it bends; the longest path bending at a node = left height + right height.
# - maxDepth picks one side (1 + max(left, right)) → a straight line down.
#   The diameter adds both sides (left + right) → a bent path.
#   A bend lower down is only found if THAT node does the adding, so every node must check its own bend.
# - First attempt bug: I compared the bend with the children's maxdepth instead of their diameter,
#   so a bend below the root was never checked. "Run" passed (the 2 examples bend at the root),
#   "Submit" failed on a hidden test.
# - First attempt is O(n²) because maxDepth is called at every node (same as 110).
# - Second attempt: ONE walk, TWO jobs: return the depth(height) up to the parent, and write the best path in self.best.
#   self.best = 0 goes at the start of diameterOfBinaryTree (once per call), not in height (that would reset it at every node).