# 102. Binary Tree Level Order Traversal
# https://leetcode.com/problems/binary-tree-level-order-traversal/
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


# ---------------------------------------------------------------------------------------------
# First attempt (did NOT run, kept for the lesson):
"""
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if root is None:
            return []
        queue = deque(root)                 # ❌ TypeError: 'TreeNode' object is not iterable → needs deque([root])
        order = {}
        level = 0
        while queue:
            node = queue.popleft()
            order[level] = node.val         # ❌ replaces the value each time instead of adding to a list
            if len(queue) == 1:             # ❌ "1 node left" says nothing about levels: the queue mixes
                level += 1                  #    the rest of this level with children of the next level
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
                                            # ❌ no return
# With the first 2 bugs fixed, the 102 tree gave {0: [3, 9], 1: [20, 15], 2: [7]}
# instead of [[3], [9, 20], [15, 7]]
"""


# ---------------------------------------------------------------------------------------------
# Solution: BFS with a queue, one round of the while loop = one level.
# At the START of a level, the queue holds exactly that whole level, so measure len(queue) once,
# then pop exactly that many nodes. Their children are appended at the back and wait for the next round.
# Time:  O(n)  every node goes into the queue once and out once
#              1,000,000 nodes → about 2,000,000 queue steps
# Space: O(n)  the queue holds at most the widest level: in a full tree the last level has about n/2 nodes
#              1,000,000 nodes → about 500,000 nodes in the queue at once
#              (the answer list also holds all n values)
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if root is None:                            # empty tree → no levels
            return []
        queue = deque([root])                       # deque takes a LIST of things to put in
        order = []
        while queue:                                # one round = one level
            size = len(queue)                       # measured ONCE: the queue = exactly this level
            level_order = []                        # a new list per LEVEL (not per node)
            for _ in range(size):                   # range(size) is fixed when the loop starts
                node = queue.popleft()              # take from the FRONT
                level_order.append(node.val)
                if node.left:                       # inside the for: EVERY popped node adds its own children
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            order.append(level_order)               # the finished level goes into the answer
        return order


# Trace on the 235 tree [6, 2, 8, 0, 4, 7, 9, None, None, 3, 5]:
#
#             6
#           /   \
#          2     8
#         / \   / \
#        0   4 7   9
#           / \
#          3   5
#
# Round  size  Pop exactly size times  Children appended (wait at the back)  Queue after   level_order
# 1      1     6                       2, 8                                  [2, 8]        [6]
# 2      2     2, 8                    0, 4, 7, 9                            [0, 4, 7, 9]  [2, 8]
# 3      4     0, 4, 7, 9              3, 5                                  [3, 5]        [0, 4, 7, 9]
# 4      2     3, 5                    none                                  []            [3, 5]
# → [[6], [2, 8], [0, 4, 7, 9], [3, 5]]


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
    s = Solution()
    print(s.levelOrder(build_tree([3, 9, 20, None, None, 15, 7])))           # [[3], [9, 20], [15, 7]]  (LeetCode example 1)
    print(s.levelOrder(build_tree([1])))                                     # [[1]]                    (LeetCode example 2)
    print(s.levelOrder(build_tree([])))                                      # []                       (LeetCode example 3: empty tree)
    print(s.levelOrder(build_tree([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5]))) # [[6], [2, 8], [0, 4, 7, 9], [3, 5]]  (the trace above)
    print(s.levelOrder(build_tree([1, 2, None, 3, None, 4])))                # [[1], [2], [3], [4]]     (a straight-line tree)


# What I learned:
# - BFS = visit level by level with a QUEUE (FIFO: popleft from the front, append at the back);
#   DFS (my recursion) goes deep first because of the call stack (LIFO)
# - deque([root]), not deque(root): deque takes a list of things to put in the queue
# - At the start of each level, the queue holds exactly that level → measure len(queue) ONCE, then pop that many
# - range(size) is fixed when the loop starts, so the children I append during the loop wait for the next round
# - Every popped node must append its own children INSIDE the for loop (outside, only the last node's children were added)
# - Create the level list once per level (before the for), fill it inside, add it to the answer after the for
# - "len(queue) == 1" can't find level boundaries: the queue mixes the rest of this level with the next level