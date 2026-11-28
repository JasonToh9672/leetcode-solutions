# 104. Maximum Depth of Binary Tree
# https://leetcode.com/problems/maximum-depth-of-binary-tree/
# Time complexity: O(n) because every node is visited once
# Space complexity: O(h), h = the height of the tree (worst case O(n) for a "line", O(log n) if balanced)
# LeetCode runtime: 6 ms

from collections import deque


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# First attempt (wrong: counts NODES, not levels)
"""
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if root is None:
            return 0
        return 1 + self.maxDepth(root.left) + self.maxDepth(root.right)
"""
# For [1, 2, 3] it gives 3, but the depth is 2: adding BOTH sides counts every node.

# -------------------------------------------------------------------------------------------------
# Second attempt
# Time complexity: O(n)
# Space complexity: O(h)
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if root is None:                    # an empty spot is 0 levels deep
            return 0
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))   # me + my DEEPER child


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
    print(sol.maxDepth(build_tree([3, 9, 20, None, None, 15, 7])))       # 3  (LeetCode example 1)
    print(sol.maxDepth(build_tree([1, None, 2])))                        # 2  (LeetCode example 2)
    print(sol.maxDepth(build_tree([1, 2, 3])))                           # 2  (the case that broke the first attempt)
    print(sol.maxDepth(build_tree([1, 2, 5, 3, None, None, None, 4])))   # 4  (lopsided: the deeper side wins)
    print(sol.maxDepth(build_tree([1])))                                 # 1  (one node)
    print(sol.maxDepth(build_tree([])))                                  # 0  (empty tree)


# What I learned:
# - Recursion on a tree: pretend I'm ONE node. I ask my left and right child the same question,
#   then work out MY answer from theirs and pass it up. An empty spot (None) answers 0 without asking anyone.
# - First attempt bug: 1 + left + right adds the nodes. Depth is the number of levels on the longest path down.
#   The two sides hang side by side, they don't stack, so only the deeper side counts → max(left, right).
#
#     tree [1, 2, 3]       node | left says | right says | 1 + max(left, right)
#          1                2   |    0      |     0      |   __1__
#         / \               3   |    0      |     0      |   __1__
#        2   3              1   |    1      |     1      |   __2__   ← depth of the whole tree
#
# - count_nodes vs maxDepth: the same shape, only the combine step changes: 1 + left + right vs 1 + max(left, right)
# - Space is O(h), not O(log n): only O(log n) if the tree is balanced. A "line" tree has h = n, and Big-O uses the worst case.
#
# Help I had: the tutor gave a failing test ([1, 2, 3]), a lopsided tree, the "pretend you're one node" explanation, and pointed to max().