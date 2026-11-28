# 572. Subtree of Another Tree
# https://leetcode.com/problems/subtree-of-another-tree/
# Time complexity: O(n · m) because at each of the n nodes in root, isSameTree may compare up to m nodes (the size of subRoot)
# Space complexity: O(h) because of the waiting recursive calls (h = the height of root; O(n) in the worst case, a "line")
# LeetCode runtime: 71 ms

from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# First attempt (2 tries, both wrong)
"""
Try 1: forgot "return", and checked root.val first
    def isSubtree(self, root, subRoot):
        if root.val == subRoot.val:
            self.isSameTree(root, subRoot)       # the answer comes back and is THROWN AWAY → the function gives None
                                                 # also: root.val crashes when root is None; and it never searches the children

Try 2: called isSubtree on the SAME root
    def isSubtree(self, root, subRoot):
        if root is None:
            return False
        return self.isSubtree(root, subRoot) or self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
        #      ↑ the same problem again, never smaller → RecursionError (like the countdown without n - 1)
"""

# -----------------------------------------------------------------------------------------------------------
# Second attempt
# Time complexity: O(n · m)
# Space complexity: O(h)
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:    # COMPARES two trees (from 100)
        if p is None and q is None:          # two empty spots are the same
            return True
        if p is None or q is None:           # only ONE is empty (both-empty was already handled above)
            return False
        if p.val != q.val:                   # both are real nodes here, so .val is safe
            return False
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)   # both pairs must match

    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:  # SEARCHES for subRoot
        if root is None:                     # an empty tree can't contain subRoot (it has at least 1 node)
            return False
        return (self.isSameTree(root, subRoot)              # here: is the tree starting at THIS node the same?
                or self.isSubtree(root.left, subRoot)       # or somewhere in my left tree?
                or self.isSubtree(root.right, subRoot))     # or somewhere in my right tree?


def build_tree(values):                       # [3, 4, 5, 1, 2] → a tree, returns the root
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
    print(sol.isSubtree(build_tree([3, 4, 5, 1, 2]), build_tree([4, 1, 2])))                            # True   (LeetCode example 1)
    print(sol.isSubtree(build_tree([3, 4, 5, 1, 2, None, None, None, None, 0]), build_tree([4, 1, 2])))  # False  (example 2: extra 0)
    print(sol.isSubtree(build_tree([1]), build_tree([1])))                                              # True   (the whole tree matches)
    print(sol.isSubtree(build_tree([1, 1]), build_tree([1])))                                           # True   (match is the left LEAF, not the root)
    print(sol.isSubtree(build_tree([2, 3]), build_tree([1])))                                           # False  (not anywhere)


# What I learned:
# - Two jobs, two functions: isSameTree compares the tree starting here with subRoot (no searching),
#   isSubtree searches for it: here, OR in my left tree, OR in my right tree (like contains).
# - Each child searches ITS OWN tree (root.left / root.right), but for the same subRoot (it never changes).
# - Mistake 1: called isSameTree without return, so the answer was thrown away and the function gave None.
# - Mistake 2: called self.isSubtree(root, subRoot) on the SAME root → never gets smaller, so it never reaches the base case" → RecursionError
#   (like the countdown without n - 1).
# - root is None must come first, because root.val would crash on None.
# - Big-O: at each of the n nodes, isSameTree may compare up to m nodes → O(n . m) time; O(h) space.