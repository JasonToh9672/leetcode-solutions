# 105. Construct Binary Tree from Preorder and Inorder Traversal
# https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/
# Time complexity:  O(n)   [Solution]  - n real calls + (n + 1) empty calls, each O(1): one dict lookup and a few additions
#                                        (n = 3,000 straight line: 6,001 calls, 1.2 ms in a real run)
#                   O(n²)  [SolutionFirst, worst case] - every call does .index() + slices on its piece
#                                        (n = 3,000 straight line: 4,501,500 values handled, 101.5 ms → ~85× slower)
# Space complexity: O(n)   [Solution]  - the dict (n entries) + the call stack O(h) (straight line: h = n = 3,000)
#                                        (0.69 MB peak in a real run)
#                   O(n²)  [SolutionFirst, worst case] - every WAITING call still holds its sliced pieces (73 MB peak)
# LeetCode runtime: 2 ms
from collections import deque      # only used by the test helpers below


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ------------------------------------------------------------------------------------------------
# First attempt (my code): preorder[0] = the root; its index in inorder = the size of the left side;
# slice BOTH lists into a left pair and a right pair, and let a new call build each side
class SolutionFirst:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        if not preorder or not inorder:                               # empty piece = no node here
            return None
        root = TreeNode(preorder[0])                                  # preorder: WHO is the root (me first)
        root_position_inorder = inorder.index(preorder[0])            # inorder: where it splits left | right
                                                                      # (= how many values are on the left)
        left_inorder = inorder[0:root_position_inorder]               # before the root
        right_inorder = inorder[root_position_inorder+1 :]            # after the root (skip the root itself)
        left_preorder = preorder[1: root_position_inorder + 1]        # skip the root at index 0, take the left size
        right_preorder = preorder[root_position_inorder + 1 :]        # the rest
        root.left = self.buildTree(left_preorder, left_inorder)       # each side = the same problem, smaller
        root.right = self.buildTree(right_preorder, right_inorder)    # the returned node is attached here
        return root


# ------------------------------------------------------------------------------------------------
# Improved attempt (my code): the SAME steps as SolutionFirst, but
#   - a dict finds the root's place in inorder in O(1)   (instead of .index(), which walks the list: O(n))
#   - every call gets 3 NUMBERS (positions in the full lists) instead of new sliced lists (no copying)
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        self.dict1 = {}                                  # {value: its index in the FULL inorder}
        for i, value in enumerate(inorder):              # built ONCE here, not in build() (543 pattern: like self.best)
            self.dict1[value] = i                        # e.g. inorder [4, 2, 5, 1, 3, 6] → {4: 0, 2: 1, 5: 2, 1: 3, 3: 4, 6: 5}
        self.preorder = preorder                         # saved on self, so build() can read it without passing it around
        self.inorder = inorder                           # (not used by build(): the dict already has what we need; could be removed)
        return self.build(0, 0, len(inorder))            # the first call owns EVERYTHING:
                                                         #   its root is preorder[0], its inorder range is 0 .. len (end NOT included)

    def build(self, preorder_start, inorder_start, inorder_end):
        # preorder_start = WHERE MY ROOT IS in the full preorder            (SolutionFirst: "preorder[0] of my piece")
        # inorder_start, inorder_end = MY RANGE in the full inorder         (SolutionFirst: "my inorder piece")
        #                              = inorder[inorder_start:inorder_end], end NOT included, like a slice
        if inorder_start == inorder_end:                 # empty range = no values = no node here   (SolutionFirst: "if not preorder")
            return None
        root = TreeNode(self.preorder[preorder_start])   # step 1: preorder tells WHO my root is → make the node
        mid = self.dict1[root.val]                       # step 2: where my root sits in the FULL inorder (O(1) lookup)
        left_size = mid - inorder_start                  # step 3: how many of MY values are before my root
                                                         #         (where the root is − where my range starts; see Part C below)
        root.left = self.build(preorder_start + 1,               # left child's root: right after mine in preorder
                               inorder_start, mid)               # left child's range: from my start up to my root
        root.right = self.build(preorder_start + 1 + left_size,  # right child's root: after mine AND my whole left side
                                mid + 1, inorder_end)            # right child's range: after my root up to my end
        return root                                      # the node travels UP to the caller, who attaches it


# ================================================================================================
# EXPLANATION (read this when it feels confusing again)
# ================================================================================================
#
# Part A: The idea in one sentence (my own words)
#   "Use preorder[0] to know the root, take the root to inorder to see its left and right, count the left size,
#    then use the left size to go back to preorder: the right side starts after the root(root + 1) + the left size."
#   Both solutions do EXACTLY this. The only difference is HOW a call is told which part is "mine".
#
#
# Part B: Slices → positions, line by line
#
#   SolutionFirst (slices)                         Solution (positions)
#   ---------------------------------------------  -------------------------------------------------------------
#   a call gets: a preorder PIECE + an inorder     a call gets: 3 NUMBERS that point into the same full lists
#   PIECE (new, copied lists)
#   if not preorder → None                         if inorder_start == inorder_end → None
#   preorder[0]                                    self.preorder[preorder_start]
#   inorder.index(root)       O(n), walks          self.dict1[root]         O(1), one lookup
#   mid = the left size (slices start at 0)        left_size = mid - inorder_start (a range can start in the middle)
#   left:  preorder[1:mid+1], inorder[0:mid]       left:  build(preorder_start + 1,             inorder_start, mid)
#   right: preorder[mid+1:],  inorder[mid+1:]      right: build(preorder_start + 1 + left_size, mid + 1,       inorder_end)
#
#   The inorder numbers are the SAME numbers that were inside the slice brackets:
#     inorder[0:mid]   → (inorder_start, mid)       (the slice started at 0 because every piece started at 0)
#     inorder[mid+1:]  → (mid + 1, inorder_end)     (an empty slice end meant "to my end")
#
#
# Part C: Why preorder needs ONE number but inorder needs TWO
#   - preorder: a call only ever READS ITS FIRST ITEM (its root). The rest was only carried along for the children.
#     So it only needs to know WHERE ITS ROOT IS → preorder_start.
#   - inorder: a call SPLITS its range into left | right, so it must know where the range STARTS and ENDS
#     (to count the left size, to give each child its range, and to see when the range is empty).
#   - The preorder piece's end is never needed: it always has the same size as the inorder range (same values).
#
#
# Part D: Why left_size = mid - inorder_start  (NOT just mid)
#   mid is the root's index in the FULL inorder. My range may start in the middle of the list.
#   Cinema seats: my group sits in seats 4 and 5, I'm in seat 4 → people of MY group before me = 4 - 4 = 0
#   (seats 0-3 belong to other groups).
#
#   index:     0  1  2  3  4  5
#   inorder = [4, 2, 5, 1, 3, 6]
#                          └──┘   ← a call with range 4..6 (= [3, 6]), root 3 at index 4
#                          ↑        left_size = 4 - 4 = 0   (using just mid would say 4: WRONG)
#
#   index:     0  1  2  3  4  5
#   inorder = [4, 2, 5, 1, 3, 6]
#              └─────┘            ← a call with range 0..3 (= [4, 2, 5]), root 2 at index 1
#                 ↑                 left_size = 1 - 0 = 1   ([4] is the only value before it)
#
#   In SolutionFirst every slice started again at 0, so mid WAS the left size. With positions it isn't.
#
#
# Part E: The two rules every call uses for its children
#
#   child   preorder_start (where its root is)      inorder range
#   left    preorder_start + 1                      (inorder_start, mid)
#   right   preorder_start + 1 + left_size          (mid + 1, inorder_end)
#
#   preorder is "me, then my WHOLE left side, then my right side":
#
#   index:      0  1  2  3  4  5
#   preorder = [1, 2, 4, 5, 3, 6]
#               ↑  └─────┘  └──┘
#              me  left     right
#                  (3 = left_size)
#               left child's root  = 0 + 1     = index 1 → 2
#               right child's root = 0 + 1 + 3 = index 4 → 3
#
#   Nobody counts by hand: each call calculates its children's numbers from ITS OWN numbers + mid.
#
#
# Part F: Full trace (lesson example), inputs repeated here:
#
#         1
#        / \
#       2   3
#      / \   \
#     4   5   6
#
#   index:      0  1  2  3  4  5
#   preorder = [1, 2, 4, 5, 3, 6]
#   inorder  = [4, 2, 5, 1, 3, 6]
#   dict1    = {4: 0, 2: 1, 5: 2, 1: 3, 3: 4, 6: 5}
#
#   call  gets (pre_start, in_start, in_end)  root = preorder[pre_start]  my range          mid  left_size  left call     right call
#   A     (0, 0, 6)                           preorder[0] = 1             [4, 2, 5, 1, 3, 6]  3    3 - 0 = 3  (1, 0, 3) → B  (4, 4, 6) → E
#   B     (1, 0, 3)                           preorder[1] = 2             [4, 2, 5]           1    1 - 0 = 1  (2, 0, 1) → C  (3, 2, 3) → D
#   C     (2, 0, 1)                           preorder[2] = 4             [4]                 0    0 - 0 = 0  (3, 0, 0) → None  (3, 1, 1) → None
#   D     (3, 2, 3)                           preorder[3] = 5             [5]                 2    2 - 2 = 0  (4, 2, 2) → None  (4, 3, 3) → None
#   E     (4, 4, 6)                           preorder[4] = 3             [3, 6]              4    4 - 4 = 0  (5, 4, 4) → None  (5, 5, 6) → F
#   F     (5, 5, 6)                           preorder[5] = 6             [6]                 5    5 - 5 = 0  (6, 5, 5) → None  (6, 6, 6) → None
#
#   Then the returns go UP: C and D return nodes 4 and 5 → B attaches them and returns node 2 → A's root.left;
#   F returns node 6 → E attaches it and returns node 3 → A's root.right; A returns node 1 = the whole tree.
#
#
# Part G: Mistakes I made on the way (and what they taught me)
#   - self.dict1[value] = 1          → every value mapped to 1. Store i (the index from enumerate), not 1.
#   - root = self.preorder[...]      → a NUMBER has no .left → make a node: TreeNode(self.preorder[...])
#   - self.build(0, 0, 6)            → only works for 6 values → use len(inorder)
#   - self.build(0, 0, len + 1)      → IndexError: the end is NOT included, like a slice; the whole list is 0 .. len
#   - The dict alone with slices (no positions) gives a WRONG tree (real run: inorder came out [4, 2, 5, 1, 6, 3]),
#     because the dict stores positions in the FULL list, but each slice starts again at 0.
#     → the dict and the positions must go TOGETHER.


# ------------------------------------------------------------------------------------------------
# Trace (lesson example): preorder = [1, 2, 4, 5, 3, 6], inorder = [4, 2, 5, 1, 3, 6]
#
#         1
#        / \
#       2   3
#      / \   \
#     4   5   6
#
# call  preorder it gets     inorder it gets      node  mid  left pair (pre / in)       right pair (pre / in)
# A     [1, 2, 4, 5, 3, 6]   [4, 2, 5, 1, 3, 6]   1     3    [2, 4, 5] / [4, 2, 5] → B   [3, 6] / [3, 6] → E
# B     [2, 4, 5]            [4, 2, 5]            2     1    [4] / [4] → C               [5] / [5] → D
# C     [4]                  [4]                  4     0    [] / [] → None              [] / [] → None
# D     [5]                  [5]                  5     0    [] / [] → None              [] / [] → None
# E     [3, 6]               [3, 6]               3     0    [] / [] → None              [6] / [6] → F
# F     [6]                  [6]                  6     0    [] / [] → None              [] / [] → None
#
# Each call: preorder answers WHO is the root, inorder answers WHICH values go left/right.
# A child needs BOTH pieces, because its subtree is the same problem again (it must find ITS root and split ITS sides).


# ------------------------------------------------------------------------------------------------
# Test helpers: turn the built tree back into lists. If both match the input, the tree is right
def preorder_of(node):
    if node is None:
        return []
    return [node.val] + preorder_of(node.left) + preorder_of(node.right)


def inorder_of(node):
    if node is None:
        return []
    return inorder_of(node.left) + [node.val] + inorder_of(node.right)


def level_order_of(root):
    """Tree → LeetCode list (for printing only), trailing None removed."""
    result, queue = [], deque([root])
    while queue:
        node = queue.popleft()
        if node is None:
            result.append(None)
            continue
        result.append(node.val)
        queue.append(node.left)
        queue.append(node.right)
    while result and result[-1] is None:
        result.pop()
    return result


if __name__ == "__main__":
    tests = [
        ([3, 9, 20, 15, 7], [9, 3, 15, 20, 7]),           # LeetCode example 1
        ([-1], [-1]),                                     # LeetCode example 2: one node
        ([1, 2, 4, 5, 3, 6], [4, 2, 5, 1, 3, 6]),         # the lesson example
        ([1, 2, 3], [3, 2, 1]),                           # straight line going left
        ([1, 2, 3], [1, 2, 3]),                           # straight line going right
        ([6, 2, 0, 4, 3, 5, 8, 7, 9], [0, 2, 3, 4, 5, 6, 7, 8, 9]),   # the BST from 235
    ]
    print(f"{'preorder':<30}{'built tree (LeetCode format)':<42}{'First':<7}{'Improved'}")
    for preorder, inorder in tests:
        first = SolutionFirst().buildTree(preorder, inorder)
        improved = Solution().buildTree(preorder, inorder)
        ok_first = preorder_of(first) == preorder and inorder_of(first) == inorder
        ok_improved = preorder_of(improved) == preorder and inorder_of(improved) == inorder
        print(f"{str(preorder):<30}{str(level_order_of(improved)):<42}{'✅' if ok_first else '❌':<7}{'✅' if ok_improved else '❌'}")

    # Note: a 3,000-node straight line (LeetCode's maximum) crashes HERE with
    # RecursionError: maximum recursion depth exceeded (Python's default limit is about 1,000 nested calls).
    # LeetCode raises that limit, so it passes there. That's space O(h) with h = n.


# What I learned:
# - preorder[0] = the root of the current (sub)tree; inorder splits the other values into left | right of it
# - The root's index in inorder = how many values are before it = the size of the left side (mid)
# - Cut preorder by that COUNT: preorder[1:mid+1] = left, preorder[mid+1:] = right
# - Slices: the end is NOT included (to include index k, end at k+1); an empty end = to the very end ([-1] loses the last item)
# - Each recursive call needs BOTH pieces (its own preorder AND inorder), because a smaller tree still needs both questions answered
# - "Each call resets" is the point: every call solves only its own small tree; the results connect through RETURN (root.left = ...)
# - The function can RETURN A NODE: the thing that travels up is the subtree's root
# - list.index(x) = the position of the first x, O(n) (a list method I hadn't used before)
# - preorder(0) with round brackets = "call it like a function" → TypeError; items use square brackets
# - Improved: the same steps, but a call gets POSITIONS (numbers) instead of copied slices: a bookmark instead of a photocopy
# - preorder needs 1 number (where my root is); inorder needs 2 (my range), because only inorder gets SPLIT
# - left_size = mid - inorder_start: mid is an index in the FULL list, my range can start in the middle
# - The dict only works together with positions (both count in the FULL lists)
# - Build the dict ONCE in buildTree and recurse in a helper (the 543 self.best pattern), or it would be rebuilt every call
# - O(n²) → O(n): 101.5 ms → 1.2 ms, and 73 MB → 0.69 MB on a 3,000-node straight line