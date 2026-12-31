# DSA Practice

My solutions to LeetCode problems while preparing for software engineering interviews.
Each file includes my first attempt, the improved solution, its time and space complexity, and what I learned.

## Solved problems

| # | Problem | Difficulty | Key idea | Time | Space |
|---|---|---|---|---|---|
| 217 | [Contains Duplicate](01_lc217_contains_duplicate.py) | Easy | Set for instant lookup | O(n) | O(n) |
| 242 | [Valid Anagram](02_lc242_valid_anagram.py) | Easy | Count letters with a dict | O(n) | O(n) |
| 1 | [Two Sum](03_lc1_two_sum.py) | Easy | Dict of seen numbers → positions | O(n) | O(n) |
| 125 | [Valid Palindrome](04_lc125_valid_palindrome.py) | Easy | Two pointers moving inward from both ends | O(n) | O(1) |
| 121 | [Best Time to Buy and Sell Stock](05_lc121_best_time_to_buy_and_sell_stock.py) | Easy | Track the lowest price so far (running minimum) | O(n) | O(1) |
| 20 | [Valid Parentheses](06_lc20_valid_parentheses.py) | Easy | Stack: push openings, pop and match on closings | O(n) | O(n) |
| 704 | [Binary Search](07_lc704_binary_search.py) | Easy | Check the middle, throw away the half that can't contain the target | O(log n) | O(1) |
| 268 | [Missing Number](08_lc268_missing_number.py) | Easy | Sum of 0..n minus the sum of the list = the missing number | O(n) | O(1) |
| 206 | [Reverse Linked List](09_lc206_reverse_linked_list.py) | Easy | Walk once with previous/current/next_node; bookmark the next node, then turn each arrow around | O(n) | O(1) |
| 21 | [Merge Two Sorted Lists](10_lc21_merge_two_sorted_lists.py) | Easy | Dummy node + tail: compare the two fronts, attach the smaller, then attach the leftover | O(n + m) | O(1) |
| 141 | [Linked List Cycle](11_lc141_linked_list_cycle.py) | Easy | Fast and slow pointers: if there's a cycle, the fast one catches the slow one | O(n) | O(1) |
| 136 | [Single Number](12_lc136_single_number.py) | Easy | XOR every number: pairs cancel out (x ^ x = 0), leaving the single one | O(n) | O(1) |
| 202 | [Happy Number](13_lc202_happy_number.py) | Easy | Keep replacing n with the sum of its squared digits; a set spots a loop (same idea as 141) | O(log n) | O(log n) |
| 104 | [Maximum Depth of Binary Tree](14_lc104_maximum_depth_of_binary_tree.py) | Easy | Recursion: 1 + the depth of the DEEPER child (max), empty = 0 | O(n) | O(h) |
| 226 | [Invert Binary Tree](15_lc226_invert_binary_tree.py) | Easy | Recursion: swap my two children, then invert each child's subtree; return the root | O(n) | O(h) |
| 100 | [Same Tree](16_lc100_same_tree.py) | Easy | Recursion on a pair: both None → True, one None or different values → False, else both child pairs | O(n) | O(h) |
| 572 | [Subtree of Another Tree](17_lc572_subtree_of_another_tree.py) | Easy | At each node: same tree here (isSameTree), or search left, or search right | O(n · m) | O(h) |
| 110 | [Balanced Binary Tree](18_lc110_balanced_binary_tree.py) | Easy | At every node: abs(left depth - right depth) <= 1, and both children balanced | O(n²) | O(h) |
| 543 | [Diameter of Binary Tree](19_lc543_diameter_of_binary_tree.py) | Easy | One walk: return each node's height, and track the best left + right bend in self.best | O(n) | O(h) |
| 235 | [Lowest Common Ancestor of a BST](20_lc235_lowest_common_ancestor_of_a_bst.py) | Medium | Walk down from the root: both smaller → left, both bigger → right, else this node is where p and q split | O(h) | O(1) |
| 102 | [Binary Tree Level Order Traversal](21_lc102_binary_tree_level_order_traversal.py) | Medium | BFS with a deque: at the start of each level measure len(queue), pop exactly that many, append their children | O(n) | O(n) |
| 199 | [Binary Tree Right Side View](22_lc199_binary_tree_right_side_view.py) | Medium | BFS level by level; after each level's for loop, node is the last one popped = the rightmost | O(n) | O(n) |
| 1448 | [Count Good Nodes in Binary Tree](23_lc1448_count_good_nodes_in_binary_tree.py) | Medium | DFS: pass the biggest value above down, return good (0/1) + left count + right count | O(n) | O(h) |
| 98 | [Validate Binary Search Tree](24_lc98_validate_binary_search_tree.py) | Medium | Recursion passing an allowed range (low, high) down: left child gets high = my value, right child gets low = my value; start with -inf/inf | O(n) | O(h) |
| 230 | [Kth Smallest Element in a BST](25_lc230_kth_smallest_element_in_a_bst.py) | Medium | Inorder on a BST = sorted order: count at each visit, save the k-th in self.answer, stop early once found (None = not found yet) | O(h + k), worst O(n) | O(h) |
| 105 | [Construct Binary Tree from Preorder and Inorder Traversal](26_lc105_construct_binary_tree_from_preorder_and_inorder_traversal.py) | Medium | preorder[pre_start] = the root; a dict {value: inorder index} finds it in O(1); left size = mid - in_start; recurse with positions (no slices): left (pre_start+1, in_start, mid), right (pre_start+1+left size, mid+1, in_end) | O(n) | O(n) |
| 124 | [Binary Tree Maximum Path Sum](27_lc124_binary_tree_maximum_path_sum.py) | Hard | Like 543 with values: left/right = max(0, child) (skip negative branches, never the node itself); best path with its top here = node.val + left + right into self.best (start -inf); return node.val + max(left, right) (the parent extends one side) | O(n) | O(h) |
| 703 | [Kth Largest Element in a Stream](28_lc703_kth_largest_element_in_a_stream.py) | Easy | Min-heap of size k: in __init__ heapify, then pop while len > k; in add push, pop once if len > k, return heap[0] (the smallest of the k largest = the k-th largest) | __init__ O(n + (n − k) log n), add O(log k) | O(k) |
| 1046 | [Last Stone Weight](29_lc1046_last_stone_weight.py) | Easy | Max-heap with the negatives trick: push -stone; each turn pop the two heaviest (flip back), push -(y - x) if they differ; at the end return -heap[0] if the heap isn't empty, else 0 | O(n log n) | O(n) |
| 973 | [K Closest Points to Origin](30_lc973_k_closest_points_to_origin.py) | Medium | Min-heap of [x² + y², x, y] (compared element by element → by distance); pop k times and keep [x, y]; never slice a heap list | O(n log n) | O(n) |
| 215 | [Kth Largest Element in an Array](31_lc215_kth_largest_element_in_an_array.py) | Medium | 703 without the stream: copy + heapify, pop while len > k, return heap[0] (option: cap the heap at k → O(n log k), O(k)) | O(n + (n − k) log n) → O(n log n) | O(n) |
| 621 | [Task Scheduler](32_lc621_task_scheduler.py) | Medium | Count tasks; greedy time simulation: max-heap of counts (ready) + deque of (count, ready_time) (cooling); each unit run the biggest count or idle, move the queue's front back when ready_time == time | O(t × n) | O(1) (≤ 26 letters) |
| 355 | [Design Twitter](33_lc355_design_twitter.py) | Medium | Design: dict userId → [(time, tweetId)], dict userId → set of followees, self.time += 1 per post; feed = push (-time, tweetId) of the user + followees into a local heap, pop up to 10 | post/follow/unfollow O(1), feed O(N log N) | O(P + F) |
| 78 | [Subsets](34_lc78_subsets.py) | Medium | Backtracking: for each number, take it (append, recurse, pop) or skip it (recurse); when every number is decided, save a copy of path | O(n × 2^n) | O(n) |
| 39 | [Combination Sum](35_lc39_combination_sum.py) | Medium | Backtracking, take or skip: after take stay on the same number (reuse), after skip move on; stop when total == target (save a copy), total > target, or no numbers left | O(k × 2^(n + k)), k = target / smallest | O(n + k) |
| 3 | [Longest Substring Without Repeating Characters](36_lc3_longest_substring_without_repeating_characters.py) | Medium | Sliding window with a set: while s[right] is already in the window, remove s[left] and move left; then add s[right] and record right - left + 1 | O(n) | O(min(n, m)), m = different characters |
| 49 | [Group Anagrams](37_lc49_group_anagrams.py) | Medium | Group with a dict: the key is the word's letters in sorted order, so all anagrams get the same key; append each word to its key's list | O(n × k log k), k = longest word | O(n × k) |
| 200 | [Number of Islands](38_lc200_number_of_islands.py) | Medium | DFS on a grid: loop over every cell; at land that isn't in seen, count one island and walk up/down/left/right to put the whole island in seen | O(m × n) | O(m × n) |