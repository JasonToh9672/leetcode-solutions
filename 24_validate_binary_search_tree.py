# 98. Validate Binary Search Tree
# https://leetcode.com/problems/validate-binary-search-tree/
# Time complexity:  O(n)  - every node is checked once (1,000,000 nodes → 1,000,000 checks, plus ~1,000,000 quick None calls)
# Space complexity: O(h)  - the call stack holds one call per level of the CURRENT path (balanced: ~20 for 1,000,000 nodes; straight line: 1,000,000)
# LeetCode runtime: 1 ms
from collections import deque      # only used by build_tree() in the tests below


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ------------------------------------------------------------------------------------------------
# Attempt 0 (didn't run): mixed two methods, a BFS loop from 102 AND recursion
"""
    def check_binary(self, root):
        if root is None:
            return False                    # wrong: an empty subtree breaks no rule → True
        level = 1
        queue = deque(root)                 # TypeError: needs deque([root])
        while root:                         # root never changes → infinite loop
            node = queue.popleft()
            for _ in range(level):
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            level += 1
        return node < float('-inf') and self.check_binary(node.left) and self.check_binary(node.right)
        # node is the TreeNode, not its value; nothing is < -inf; only ONE limit; children get no limits
"""
# Lesson: 98 needs ONE method, the recursion from 1448, passing TWO limits down instead of one.


# ------------------------------------------------------------------------------------------------
# First attempt that runs (my code): the check, then the two children with their new limits
class SolutionFirst:
    def isValidBST(self, root: TreeNode | None) -> bool:
        return self.check_binary(root, float('-inf'), float('inf'))     # the root has no limits

    def check_binary(self, node, low, high):
        if node is None:
            return True                                                  # empty: breaks no rule
        if low < node.val and node.val < high:                           # STRICTLY between (so [1,1] is False)
            return True and self.check_binary(node.left, low, node.val) and self.check_binary(node.right, node.val, high)
        else:
            return False


# ------------------------------------------------------------------------------------------------
# Improved (tutor-written from my SolutionFirst; same idea as my 1448 tidy-up): one return,
# "True and" removed (True and X is always X), and Python's chained comparison low < node.val < high
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        return self.check_binary(root, float('-inf'), float('inf'))

    def check_binary(self, node, low, high):
        if node is None:
            return True
        return (low < node.val < high                                    # me: strictly inside my limits
                and self.check_binary(node.left, low, node.val)          # left child:  keep my low,  my value becomes ITS high
                and self.check_binary(node.right, node.val, high))       # right child: my value becomes ITS low, keep my high
        # "and" stops at the first False, so after one bad node nothing else is checked


# ------------------------------------------------------------------------------------------------
# Trace table: names belong to each CALL. The parent puts numbers into the child's low/high slots.
"""
Tree [5,4,6,null,null,3,7]:
        5
       / \
      4   6
         / \
        3   7

Call                 | low here | high here | left child gets       | right child gets
check(5, -inf, inf)  | -inf     | inf       | (4, low=-inf, high=5) | (6, low=5, high=inf)
check(4, -inf, 5)    | -inf     | 5         | None → True           | None → True          → 4 OK
check(6, 5, inf)     | 5        | inf       | (3, low=5, high=6)    | (7, low=6, high=inf)
check(3, 5, 6)       | 5        | 6         | 5 < 3? NO → False (stop: 7 is never checked)

Follow the number 6: in check(6, ...) it is node.val ("my value");
it is passed into the left child's HIGH slot, so inside check(3, ...) the same 6 is called "high".
Nothing is ever overwritten: each call only READS its own low/high and WRITES new numbers into its children's slots.
(Same as 1448: the parent's new_max arrived in the child as max_above.)

Pattern:
- going LEFT:  the child's high = my value, the child's low = my low (copied)
- going RIGHT: the child's low = my value,  the child's high = my high (copied)
"""

# Why not root.val as the starting limits (like 1448)? 98 is STRICT: the root would need 5 < 5 → False,
# so every tree would be invalid. float('-inf') / float('inf') mean "no limit" (smaller/bigger than any number).
# Why not 0 or 99999? Negative values and 2147483647 break them (see the last 2 tests).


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
        ([2, 1, 3], True),                                # LeetCode example 1
        ([5, 1, 4, None, None, 3, 6], False),             # LeetCode example 2: a child breaks the rule
        ([5, 3, 8, None, 6], False),                      # trap: 6 is in 5's LEFT subtree
        ([5, 4, 6, None, None, 3, 7], False),             # trap: 3 is in 5's RIGHT subtree
        ([1, 1], False),                                  # equal values: STRICTLY
        ([2147483647], True),                             # huge value: why we need inf, not 99999
        ([-2147483648, None, 2147483647], True),          # huge negative + huge positive
        ([], True),                                       # empty tree breaks no rule
    ]
    print(f"{'tree':<32}{'expected':<10}{'First':<8}{'Improved':<8}")
    for values, expected in tests:
        first = SolutionFirst().isValidBST(build_tree(values))
        improved = Solution().isValidBST(build_tree(values))
        mark = "✅" if first == improved == expected else "❌"
        print(f"{str(values):<32}{str(expected):<10}{str(first):<8}{str(improved):<8}{mark}")


# What I learned:
# - A BST rule is about the WHOLE subtree, so comparing a node only with its parent is not enough (the trap trees)
# - Each node has an allowed range (low, high), passed DOWN: going left, my value becomes the child's high;
#   going right, my value becomes the child's low; the other limit is copied
# - low / high are names that belong to EACH call: the same number is node.val in the parent and high/low in the child
# - Starting values: float('-inf') and float('inf') = "no limit". root.val fails because the check is strict (5 < 5 is False)
# - An empty subtree returns True (it breaks no rule); returning False made every tree invalid
# - Don't mix BFS and recursion in one solution: pick the method that matches the idea (here: DFS passing limits down)
# - "and" short-circuits: after the first False, the rest is not checked