# 235. Lowest Common Ancestor of a Binary Search Tree
# https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/
# Time complexity:  O(h)  (improved version; h = height of the tree)
# Space complexity: O(1)  (improved version)
# LeetCode runtime: 62 ms

from collections import deque


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None


# ---------------------------------------------------------------------------------------------
# First attempt: find the path (all ancestors) to p and to q, then take the deepest common node
# Time:  O(h²)  path_to walks one node per level → O(h) each; then for each node in p_list (up to h),
#               "in q_list" scans up to h nodes → h × h
#               balanced, 1,000,000 nodes (h ≈ 20): about 20 × 20 = 400 checks
#               skewed, 100,000 nodes (h = 100,000): up to 100,000 × 100,000 = 10,000,000,000 checks
# Space: O(h)   p_list, q_list and match_list each hold up to h nodes
class SolutionFirst:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        node = root
        p_list = self.path_to(node, p.val)          # all ancestors of p, top → down
        q_list = self.path_to(node, q.val)          # all ancestors of q, top → down
        match_list = []
        for p_number in p_list:
            if p_number in q_list:                  # same node object in both paths
                match_list.append(p_number)
        return match_list[-1]                       # top → down order, so the LAST common one is the deepest

    def path_to(self, root, target):
        path = []
        node = root
        while node is not None:
            path.append(node)                       # add current node first: every node passed is an ancestor
            if node.val == target:                  # == for values (is only for None)
                return path
            elif target < node.val:
                node = node.left
            else:
                node = node.right
        return path


# ---------------------------------------------------------------------------------------------
# Improved attempt: one pointer, no lists. Walk down while p and q would go the SAME way;
# the first node where they split (or where one of them IS the node) is the answer.
# Time:  O(h)  one node per level, at most h nodes visited
#              balanced, 1,000,000 nodes (h ≈ 20): at most 20 nodes
#              skewed, 100,000 nodes (h = 100,000): at most 100,000 nodes
# Space: O(1)  only one variable (node), no lists, no recursion
class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        node = root
        while node is not None:
            if p.val < node.val and q.val < node.val:       # both in the left subtree
                node = node.left
            elif p.val > node.val and q.val > node.val:     # both in the right subtree
                node = node.right
            else:                                           # they split here, or one of them is this node
                return node


# Trace for p=3, q=5 on the example tree:
#
#             6
#           /   \
#          2     8
#         / \   / \
#        0   4 7   9
#           / \
#          3   5
#
# Turn  node   p=3 vs node     q=5 vs node     Same direction?   Action
# 1     6      3 < 6 → left    5 < 6 → left    ✅ both left       node = node.left
# 2     2      3 > 2 → right   5 > 2 → right   ✅ both right      node = node.right
# 3     4      3 < 4 → left    5 > 4 → right   ❌ they split      return node → 4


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
    s = Solution()                                                 # the improved version (the last class defined)
    root = build_tree([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5])     # the example tree
    # Testing with TreeNode(value) works because the code only uses p.val and q.val
    print(s.lowestCommonAncestor(root, TreeNode(2), TreeNode(8)).val)    # 6  (LeetCode example 1: split at the root)
    print(s.lowestCommonAncestor(root, TreeNode(2), TreeNode(4)).val)    # 2  (LeetCode example 2: p is its own ancestor)
    print(s.lowestCommonAncestor(root, TreeNode(7), TreeNode(9)).val)    # 8  (both on the right)
    print(s.lowestCommonAncestor(root, TreeNode(0), TreeNode(4)).val)    # 2  (the case max() got wrong)
    print(s.lowestCommonAncestor(root, TreeNode(3), TreeNode(5)).val)    # 4  (the trace above)
    print(s.lowestCommonAncestor(root, TreeNode(4), TreeNode(2)).val)    # 2  (p and q swapped)
    print(s.lowestCommonAncestor(build_tree([2, 1]), TreeNode(2), TreeNode(1)).val)   # 2  (LeetCode example 3)


# What I learned:
# - BST rule: at EVERY node, the whole left subtree is smaller and the whole right subtree is bigger,
#   so one comparison tells me which side a value is on (search is O(h), not O(n))
# - The ancestors of a node = every node I pass while searching for it (a node counts as its own ancestor)
# - The LCA is where the paths to p and q SPLIT: the deepest common node, not the smallest or biggest value
# - Walking down one path needs no recursion and no list: a while loop with one pointer → O(1) space
# - p and q are nodes, not numbers: compare p.val; use == for values and "is" only for None
# - A while loop where no branch moves the pointer runs forever: every case must either move or return