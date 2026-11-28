# 110. Balanced Binary Tree
# https://leetcode.com/problems/balanced-binary-tree/
# Time complexity: O(n²) in the worst case, because maxDepth walks a whole subtree, and it's called at EVERY node
# Space complexity: O(h) because of the waiting recursive calls (h = the height; O(n) in the worst case, a "line")
# LeetCode runtime: 7 ms

from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# First attempt (wrong)
"""
    def isBalanced(self, root):
        if root is None:
            return False                                      # ❌ empty must be True: a leaf's empty children would make EVERY tree False
        if self.maxDepth(root) == self.maxDepth(root.left) or self.maxDepth(root) == self.maxDepth(root.right):
            return True                                       # ❌ compared MY depth with ONE child's depth (the wrong question)
                                                              # ❌ only checked the root, not every node
                                                              # ❌ no return when the if is false → the function gives None
"""

# -----------------------------------------------------------------------------------------------------------
# Second attempt (works, but slow: O(n²))
# Time complexity: O(n²) worst case
# Space complexity: O(h)
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:                         # from 104
        if root is None:                    # an empty spot is 0 levels deep
            return 0
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))   # me + my DEEPER child

    def isBalanced(self, root: TreeNode | None) -> bool:
        if root is None:                    # an empty tree has no node that can break the rule → balanced
            return True
        return (abs(self.maxDepth(root.left) - self.maxDepth(root.right)) <= 1   # here: my two sides differ by at most 1
                and self.isBalanced(root.left)                                   # and my left tree is balanced
                and self.isBalanced(root.right))                                 # and my right tree is balanced


def build_tree(values):                       # [3, 9, 20, None, None, 15, 7] → a tree, returns the root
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
    print(sol.isBalanced(build_tree([])))                                             # True   (empty: nothing breaks the rule)
    print(sol.isBalanced(build_tree([1, 2])))                                         # True   (difference 1 is OK)
    print(sol.isBalanced(build_tree([1, 2, None, 3])))                                # False  (difference 2 at the root)
    print(sol.isBalanced(build_tree([3, 9, 20, None, None, 15, 7])))                  # True   (LeetCode example 1)
    print(sol.isBalanced(build_tree([1, 2, 2, 3, None, None, 3, 4, None, None, 4])))  # False  (root looks fine, a child isn't)


# What "balanced" means:
#   At EVERY node, the LEFT depth and the RIGHT depth differ by at most 1.
#
#   [1, 2]                    [1, 2, None, 3]
#       1                         1
#      /                         /
#     2                         2
#                              /
#                             3
#   at 1: depths 1 vs 0       at 1: depths 2 vs 0
#   → difference 1 ✅          → difference 2 ❌
#
# Why "at EVERY node" (the tricky test):
#
#             1                 at 1:  left depth 3, right depth 3 → abs(0) = 0 ✅ (looks fine...)
#           /   \
#         2a     2b             at 2a: left depth 2, right depth 0 → abs(2) = 2 ❌
#         /       \
#        3a        3b           → node 1: ✅ and ❌ → False
#       /           \
#      4a            4b
#
# abs(x) = the distance from 0 (removes a minus sign): abs(3 - 5) = 2, abs(5 - 3) = 2.
#
# Why O(n²) worst case:
#   maxDepth walks the WHOLE subtree under a node, and isBalanced calls it at EVERY node,
#   so the same nodes are walked again and again (once for every node above them).
#   A "line" tree: about n + (n-1) + (n-2) + ... + 1 ≈ n²/2 steps (the 268 sum formula!) → O(n²).
#   (A balanced tree is about O(n log n). Big-O uses the worst case → O(n²).)


# What I learned:
# - Balanced = at every node, the left and right depths differ by at most 1.
# - An empty tree returns True, because it has no node that breaks the rule.
#   If it returned False, every leaf (two empty children) would be unbalanced → every tree would be False.
# - Checking only the root is not enough: the root can look fine (3 vs 3) while a subtree is unbalanced.
# - The recipe again: check difference (abs(left depth - right depth) <= 1), ask my left child, ask my right child,
#   and combine with "and" (all three must be true), like isSameTree.
# - abs() gives the distance between two numbers, so the order of subtracting doesn't matter.
# - Short-circuit: if the check at a node is already False, "and" stops asking its children.
# - Big-O: maxDepth is called at every node and walks the whole subtree each time → O(n²) worst case.