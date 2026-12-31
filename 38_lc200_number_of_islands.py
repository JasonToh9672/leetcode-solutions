# 200. Number of Islands
# https://leetcode.com/problems/number-of-islands/
# Pattern: DFS on a grid (flood fill) + one shared seen set
# Time complexity: O(m × n), m = rows, n = columns
# Space complexity: O(m × n)
# LeetCode runtime: 274 ms


# ---------------------------------------------------------------------------------------------------------------
# The problem in my words
"""
"1" = land, "0" = water. An island = land connected up, down, left or right (not diagonal).
Return how many islands there are.

           c=0   c=1   c=2   c=3   c=4
     r=0   "1"   "1"   "0"   "0"   "0"
     r=1   "1"   "1"   "0"   "0"   "0"
     r=2   "0"   "0"   "1"   "0"   "0"
     r=3   "0"   "0"   "0"   "1"   "1"        → 3

There are two jobs:
- the LOOP (numIslands): comes to every cell once, finds new islands, and counts.
- the WALK (walk): starts on one cell and puts the whole island in seen. It doesn't count.
"""


# ---------------------------------------------------------------------------------------------------------------
# Attempt 0 (wrong): both jobs in one method
"""
def walk(self):
    for row in range(self.rows):
        for col in range(self.cols):
            if self.grid[row][col] == "0":
                return                      # ❌ ends the WHOLE method at the first water cell
            ...
            self.island += 1                # ❌ nobody asks the neighbours, so every land cell is counted

walk needs r and c: it moves down, right or back up, so each call must be told which cell it stands on.
"""


# ---------------------------------------------------------------------------------------------------------------
# First attempt (mine): runs, but counts CELLS, not islands
class SolutionFirst:
    def numIslands(self, grid: list[list[str]]) -> int:
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0])
        self.seen = set()
        self.island = 0
        for row in range(self.rows):
            for col in range(self.cols):
                self.walk(row, col)
        return self.island

    def walk(self, r, c):
        if r < 0 or r >= self.rows or c < 0 or c >= self.cols:
            return
        if self.grid[r][c] == "0":
            return
        if (r, c) in self.seen:
            return
        self.island += 1                    # BUG: runs for EVERY land cell → example 2 gives 7, not 3
        self.seen.add((r, c))
        self.walk(r - 1, c)
        self.walk(r + 1, c)
        self.walk(r, c - 1)
        self.walk(r, c + 1)


# ---------------------------------------------------------------------------------------------------------------
# Solution (mine, with hints: two methods, and count in the loop)
class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0])
        self.seen = set()                                               # ONE set for the whole grid
        self.island = 0
        for row in range(self.rows):
            for col in range(self.cols):
                if grid[row][col] == "1" and (row, col) not in self.seen:   # a new island starts here
                    self.island += 1                                    # one +1 per island
                    self.walk(row, col)                                 # put the whole island in seen
        return self.island                                              # after BOTH loops

    def walk(self, r, c):                                               # I stand on (r, c)
        if r < 0 or r >= self.rows or c < 0 or c >= self.cols:          # A  outside the grid (check this first)
            return
        if self.grid[r][c] == "0":                                      # B  water
            return
        if (r, c) in self.seen:                                         # C  already visited
            return
        self.seen.add((r, c))                                           # D  mark it BEFORE going on
        self.walk(r - 1, c)                                             # E  up
        self.walk(r + 1, c)                                             #    down
        self.walk(r, c - 1)                                             #    left
        self.walk(r, c + 1)                                             #    right


# ---------------------------------------------------------------------------------------------------------------
# Trace of the loop, on the grid above
"""
Loop is at   Land?   In seen?   New island?    seen afterwards
(0,0)        yes     no         yes → 1, walk  (0,0) (0,1) (1,0) (1,1)
(0,1)        yes     yes        no             the same
(0,2)        no      no         no             the same
(1,0)        yes     yes        no             the same
(2,2)        yes     no         yes → 2, walk  + (2,2)
(3,3)        yes     no         yes → 3, walk  + (3,3) (3,4)
(3,4)        yes     yes        no             the same
All the other cells are like (0,2) or (1,0): water, or already in seen.

Why not count inside walk? (island "11" = cells A and B)
- The walk asks "is B in seen?" just BEFORE it adds B → never yes → every cell is counted → 2.
- The loop asks "is B in seen?" AFTER the whole walk from A → yes → not counted → 1.
"""


# ---------------------------------------------------------------------------------------------------------------
# Complexity
"""
m = number of rows, n = number of columns → m × n cells.

TIME = how many steps
  the two loops: every cell is checked once                 = m × n

  the walks: recursion is a hidden loop, so
             total = number of calls × work of one call
    work of one call:  3 checks + 1 add                     = O(1)
    number of calls:   each land cell is marked once (seen),
                       and then calls its 4 neighbours      = at most about 4 × m × n
    all walks together = 4 × m × n × O(1)                   = O(m × n)

  total = O(m × n) + O(m × n)
        = O(m × n)                  ← drop the constant

  Why not loops × walk = (m × n) × (m × n)?
  Because the walk isn't the same in every round. 10 × 10 grid, all land:
    at (0,0) the walk marks 100 cells, at the other 99 cells there is no walk.
  Different work in each round → ADD the rounds: 100 + 0 + 0 + ... = 100 = m × n

SPACE = what new things are kept, in the worst case (the whole grid is land)
  seen:        one new (r, c) per land cell, always 2 numbers   = at most m × n
  call stack:  waiting walk calls, one long path through
               all the land                                     = at most m × n
  self.grid:   only an arrow to the grid I was given            = 1
  total = m × n + m × n + 1
        = O(m × n)
"""


if __name__ == "__main__":
    def make(rows):                                 # ["110", "001"] → [["1","1","0"], ["0","0","1"]]
        return [list(row) for row in rows]

    tests = [
        (["11110", "11010", "11000", "00000"], 1),  # LeetCode example 1
        (["11000", "11000", "00100", "00011"], 3),  # LeetCode example 2
        (["1"], 1),
        (["0"], 0),
        (["10", "01"], 2),                          # diagonal = NOT connected
        (["111", "101", "111"], 1),                 # a ring: you can walk in a circle
        (["101", "101", "111"], 1),                 # looks like 2 at the top, joined at the bottom
    ]

    for rows, expected in tests:
        got = Solution().numIslands(make(rows))
        print("✅" if got == expected else "❌", rows, "→", got, "| expected", expected)


# What I learned:
# - A grid is a graph: each cell is a node, and its neighbours are up, down, left and right.
# - grid[r][c] = first the row, then the column.
# - Check "outside the grid" BEFORE reading the cell: grid[-1] gives the last row, without an error.
# - A grid has circles, so I need a seen set. The cells go in as tuples (r, c), because a list can't be in a set.
# - Two jobs, two methods: the loop finds and counts new islands, the walk only marks one whole island.
# - walk(r, c) needs to be told where it stands, like count_nodes(node) in a tree.
# - WHEN I ask matters: inside the walk, a cell is never in seen yet. In the loop, the walk is already finished.
# - return inside a loop ends the whole method. The final return comes after both loops.
# - The cells are strings: "0" is true in an if, so compare with "1" or "0".