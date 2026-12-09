# 230. Kth Smallest Element in a BST
# https://leetcode.com/problems/kth-smallest-element-in-a-bst/
# Time complexity:  O(h + k), worst case O(n) when k = n or the tree is a straight line going left
#                   - walk down to the smallest node (up to h calls), then ~k visits; every later call stops at its first line
#                   (balanced 1,000,000 nodes, k = 3: 41 calls in a real run, instead of ~2,000,000)
# Space complexity: O(h)     - the call stack holds one call per level of the CURRENT path (balanced: ~20; straight line: 1,000,000)
# LeetCode runtime: 0 ms
from collections import deque      # only used by build_tree() in the tests below


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ------------------------------------------------------------------------------------------------
# First attempt (my code): collect the WHOLE inorder list (= sorted, because it's a BST), then pick from it
# Time O(n): visits every node even when k = 1 (1,000,000 nodes → 1,000,000 visits + ~1,000,000 None calls)
# Space O(n): the list holds all n values (1,000,000), plus the call stack O(h)
class SolutionFirst:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        result = []
        self.inorder(root, result)              # ONE shared list: every call appends to the same object
        return result[k-1]                      # k counts from 1, the list indexes from 0

    def inorder(self, node, result):
        if node is None:
            return                              # bare return is fine: nobody uses this return value
        self.inorder(node.left, result)         # 1. the whole left subtree (all smaller)
        result.append(node.val)                 # 2. me (VISIT)
        self.inorder(node.right, result)        # 3. the whole right subtree (all bigger)


# ------------------------------------------------------------------------------------------------
# Steps on the way to the improved version (didn't work, kept as lessons)
"""
# Step A: ran the whole walk k times → right answer by luck, but O(k · n) (k = 3: 39 calls instead of 13)
        for _ in range(k):
            self.inorder(root, result)

# Step B: counted at the ENTER moment (before going left) = preorder → k=1 gave 5, not 1;
#         also forgot to pass k (TypeError) and threw away the returned answer (nothing caught it → None)
        self.count += 1
        if self.count == k:
            return node.val
        self.inorder(node.left)
        self.inorder(node.right)

# Step C: count at VISIT ✅ but the CHECK at ENTER ❌ → k=3 gave 4, k=1 gave 0 (the start value)
        if self.count == k:
            self.answer = node.val
        self.inorder(node.left, k)
        self.count += 1
        self.inorder(node.right, k)

# Step D: count AND check together at VISIT → correct for every k ✅, but always walks all 13 calls
"""


# ------------------------------------------------------------------------------------------------
# Improved (my code): count instead of storing, and stop early once the answer is found
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        self.count = 0                          # how many nodes I've VISITED so far (shared by all calls, like self.best in 543)
        self.answer = None                      # None = "not found yet" (0 could be a real answer!)
        self.inorder(root, k)
        return self.answer

    def inorder(self, node, k):
        if node is None or self.answer is not None:     # no node, or already found → do nothing
            return                                      # (break can't stop recursion: each call must check for itself)
        self.inorder(node.left, k)                      # 1. smaller values first
        self.count += 1                                 # 2. VISIT me: I'm number "count" in sorted order
        if self.count == k:
            self.answer = node.val                      #    number k → save it where every call can see it
        self.inorder(node.right, k)                     # 3. bigger values (returns at once if already found)


# ------------------------------------------------------------------------------------------------
# Trace table (real run): Solution on [5,3,6,2,4,null,null,1], k = 3 → 9 calls instead of 13
r"""
            5
           / \
          3   6
         / \
        2   4
       /
      1

call  node (indent = depth)  moment               answer  what happens
1     5                      enter                -       go left
2       3                    enter                -       go left
3         2                  enter                -       go left
4           1                enter                -       go left
5             None           -                    -       None → return
          1                  VISIT count 0 → 1    -       go right
6             None           -                    -       None → return
          2                  VISIT count 1 → 2    -       go right
7           None             -                    -       None → return
        3                    VISIT count 2 → 3    3       count == k → answer = 3
8           4                -                    3       answer found → return at once
      5                      VISIT count 3 → 4    3       (5 was WAITING: it still finishes its own lines) go right
9       6                    -                    3       answer found → return at once

Calls counted: Solution 9 vs SolutionFirst 13. Balanced trees, k = 3: 1,000 nodes → 23 vs 2,001; 1,000,000 nodes → 41 vs ~2,000,000.
"""
# Why None and not 0 as the start? Values can be 0 (tree [1,0,2], k = 1 → answer 0). With 0 as "not found",
# "found 0" and "not found yet" look the same. A "not found" marker must be a value that can never be a real result.
# Why "is not None" and not "if self.answer:"? bool(0) is False, so a found 0 would look "not found".


# ------------------------------------------------------------------------------------------------
def build_tree(values):
    """LeetCode list → tree (None = no node), filled level by level."""
    if not values:
        return None
    it = iter(values)
    root = TreeNode(next(it))
    queue = deque([root])
    while queue:
        node = queue.popleft()
        left = next(it, None)
        if left is not None:
            node.left = TreeNode(left)
            queue.append(node.left)
        right = next(it, None)
        if right is not None:
            node.right = TreeNode(right)
            queue.append(node.right)
    return root


if __name__ == "__main__":
    tests = [
        ([3, 1, 4, None, 2], 1, 1),                       # LeetCode example 1
        ([5, 3, 6, 2, 4, None, None, 1], 3, 3),           # LeetCode example 2
        ([5, 3, 6, 2, 4, None, None, 1], 1, 1),           # smallest = the leftmost node
        ([5, 3, 6, 2, 4, None, None, 1], 6, 6),           # biggest: must visit everything
        ([1, 0, 2], 1, 0),                                # the answer is 0 (why None, not 0)
        ([1], 1, 1),                                      # one node
        ([1, None, 2, None, 3, None, 4], 2, 2),           # straight line to the right
    ]
    print(f"{'tree':<34}{'k':<4}{'expected':<10}{'First':<7}{'Improved':<9}")
    for values, k, expected in tests:
        first = SolutionFirst().kthSmallest(build_tree(values), k)
        improved = Solution().kthSmallest(build_tree(values), k)
        mark = "✅" if first == improved == expected else "❌"
        print(f"{str(values):<34}{k:<4}{expected:<10}{first:<7}{improved:<9}{mark}")


# What I learned:
# - Inorder = left subtree, me, right subtree. On a BST it comes out SORTED (smaller left, bigger right, at every node)
# - Pre/in/postorder are the same recursion; only the position of the "visit me" line moves
# - One list passed to every call is ONE shared object: append changes it for everyone, so no return is needed
# - k counts from 1, lists from 0 → result[k-1]
# - Count at the VISIT moment, and check right after the count, at the SAME moment (Step C checked too early)
# - A returned value disappears unless the caller uses it → save the answer in self.answer instead
# - break only exits loops. To stop recursion early, each call checks at its first line: already found → return
# - "Not found yet" = None (0 can be a real answer); check with "is not None" (bool(0) is False)
# - Running the whole walk k times (Step A) gives the right answer but O(k · n): a right answer is not enough, count the work