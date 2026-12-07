# 199. Binary Tree Right Side View
# https://leetcode.com/problems/binary-tree-right-side-view/
# Time complexity:  O(n)
# Space complexity: O(n)
# LeetCode runtime: 0 ms

from collections import deque


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# What "seen from the right" means: the LAST (rightmost) node of EACH LEVEL.
# It is NOT "follow the right children down":
#
#         1          level 1: [1]     → see 1
#        / \
#       2   3        level 2: [2, 3]  → see 3
#      /
#     4              level 3: [4]     → see 4, although 4 is a LEFT child:
#                                        nothing else is on its level to block it
#
# [1, 2, 3, 4] → [1, 3, 4]


# ---------------------------------------------------------------------------------------------
# First attempt (runs): the 102 solution, then keep only the last value of each level.
# Time:  O(n)  every node goes into the queue once and out once
# Space: O(n)  the queue holds at most the widest level (about n/2 in a full tree),
#              plus level_order, which holds one whole level too
class SolutionFirst:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        if root is None:
            return []
        queue = deque([root])
        order = []
        while queue:
            size = len(queue)
            level_order = []                    # every value of this level...
            for _ in range(size):
                node = queue.popleft()
                level_order.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            order.append(level_order[-1])       # ...but only the last one is used
        return order


# ---------------------------------------------------------------------------------------------
# Solution: same BFS, without level_order.
# After the for loop ends, the variable node still holds the LAST node popped = the rightmost node of the level.
# Safe: "while queue" only runs when the queue isn't empty → size >= 1 → the for runs at least once → node exists.
# Time:  O(n)  every node goes into the queue once and out once
#              1,000,000 nodes → about 2,000,000 queue steps
# Space: O(n)  the queue holds at most the widest level: in a full tree the last level has about n/2 nodes
#              1,000,000 nodes → about 500,000 nodes in the queue at once
#              Dropping level_order saves up to another ~500,000 values, but that only changes the constant,
#              not the Big-O: the queue alone is still O(n)
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        if root is None:                        # empty tree → nothing to see
            return []
        queue = deque([root])
        order = []
        while queue:                            # one round = one level
            size = len(queue)                   # measured ONCE: the queue = exactly this level
            for _ in range(size):
                node = queue.popleft()          # take from the FRONT
                if node.left:                   # children go to the BACK, for the next round
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            order.append(node.val)              # node = the last node of the loop = the rightmost of this level
        return order


# Trace on [1, 2, 3, 4]:
#
# Round  size  Pop exactly size times  Children appended  Queue after  node after the for → seen
# 1      1     1                       2, 3               [2, 3]       1 → 1
# 2      2     2, 3                    4                  [4]          3 → 3
# 3      1     4                       none               []           4 → 4
# → [1, 3, 4]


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
        ([1, 2, 3, None, 5, None, 4], [1, 3, 4]),     # LeetCode example 1
        ([1, 2, 3, 4], [1, 3, 4]),                    # 4 is a LEFT child, but still seen
        ([1, None, 3], [1, 3]),                       # LeetCode example 3
        ([], []),                                     # empty tree
        ([1, 2, None, 3, None, 4], [1, 2, 3, 4]),     # only goes left: every node is seen
    ]
    for values, expected in tests:
        first = SolutionFirst().rightSideView(build_tree(values))
        final = Solution().rightSideView(build_tree(values))
        print(values, "→ first:", first, " final:", final, " expected:", expected,
              "✅" if first == final == expected else "❌")


# What I learned:
# - "Seen from the right" = the LAST node of each LEVEL, not "follow the right children":
#   in [1, 2, 3, 4], the 4 is a left child but still seen, because nothing else is on its level
# - 199 is 102 (BFS, one while round = one level) with one change: keep only the last node of each level
# - I don't need a list per level: after the for loop, the loop variable node still holds the last node popped
# - That's safe here because the while only runs when the queue isn't empty, so the for runs at least once
# - Python only: a loop variable still exists after the loop. In Java, a variable declared inside the loop
#   disappears when the loop ends, so I'd declare node before the loop
# - Removing level_order makes the space smaller, but it's still O(n): the queue alone can hold about n/2 nodes