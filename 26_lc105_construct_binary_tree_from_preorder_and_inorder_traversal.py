# 105. Construct Binary Tree from Preorder and Inorder Traversal
# https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/
# Time complexity:  O(n²) worst case (straight line), O(n log n) balanced  [SolutionFirst]
#                   - every call does .index() (walks its inorder piece) + 4 slices (copy its pieces)
#                   (straight line, n = 3,000: pieces of size 3,000 + 2,999 + ... + 1 = 4,501,500 values handled in a real run;
#                    balanced, n = 4,095: 45,057, about n × 12 levels)
# Space complexity: O(n²) worst case, O(n) balanced  [SolutionFirst]
#                   - the call stack is O(h), but every WAITING call still holds its sliced pieces
#                   (straight line, n = 3,000: about 4.5 million values held at once at the deepest call = 73 MB peak in a real run)
# LeetCode runtime: 141 ms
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
# Improved attempt: TODO (next session)
# - a dict {value: index in inorder}, built ONCE (like Two Sum's seen[num] = i) → O(1) instead of .index()
# - pass start/end POSITIONS in the full lists instead of slicing (the dict only works together with positions:
#   with slices, each piece starts again at index 0, but the dict stores positions in the FULL inorder)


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
    print(f"{'preorder':<30}{'built tree (LeetCode format)':<42}{'First'}")
    for preorder, inorder in tests:
        root = SolutionFirst().buildTree(preorder, inorder)
        ok = preorder_of(root) == preorder and inorder_of(root) == inorder
        print(f"{str(preorder):<30}{str(level_order_of(root)):<42}{'✅' if ok else '❌'}")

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