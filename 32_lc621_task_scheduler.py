# 621. Task Scheduler
# https://leetcode.com/problems/task-scheduler/
# Pattern: greedy + time simulation: max-heap of counts (ready, negatives trick) + deque of (count, ready_time) (cooling)
# Time complexity: O(t × n), t = len(tasks), n = cooling time (O(t) when n = 0)
# Space complexity: O(1): at most 26 different tasks (A–Z) in the dict, heap and queue
# LeetCode runtime: 181 ms

import heapq
from collections import deque


# ---------------------------------------------------------------------------------------------------------------
# The problem in my words
"""
tasks = letters A–Z (constraint: tasks[i] is an uppercase English letter), n = cooling time.
Each time unit the CPU runs ONE task or is idle. The same letter needs at least n units between two runs.
Return the smallest number of time units.

["A","A","A","B","B","B"], n = 2 → A B idle A B idle A B → 8

- Only the COUNTS matter (A×3, B×3 behaves like X×3, Y×3) → count with a dict first.
- Greedy: each unit, run the ready task with the MOST copies left (the bottleneck), e.g.
  ["A","A","A","B"], n = 1: A B A idle A = 5, but B first: B A idle A idle A = 6.
- Two holders: max-heap = ready tasks (counts); queue = cooling tasks (count, ready_time).
  A task that runs at time t may go back at the END of time t + n (and run again at t + n + 1).
  Ready times only go up, so the task that entered the queue first is ready first → FIFO deque.
"""


# ---------------------------------------------------------------------------------------------------------------
# First attempt (mine, after fixing the hang / and→or / time): runs, but wrong when there are idle units
class SolutionFirst:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        counts = {}
        for task in tasks:
            counts[task] = counts.get(task, 0) + 1
        heap = []
        for count in counts.values():
            heapq.heappush(heap, -count)
        queue = deque()
        time = 0
        while heap or queue:
            time += 1
            if heap:
                count = -heapq.heappop(heap)
                count -= 1
            if count != 0:                   # BUG: outside "if heap:". In an idle unit nothing was popped,
                cooling = time + n           # but count still holds the value from the LAST unit, so that task
                queue.append((count, cooling))   # is queued AGAIN (a copy that never ran) → answers too big
            if queue and queue[0][1] == time:
                value = queue.popleft()
                heapq.heappush(heap, -value[0])
        return time
# Earlier bugs on the way (fixed one at a time from failing tests):
# - -counts.values() → TypeError: unary minus works on ONE number, so negate each count in a loop
# - inner "while queue: if ...": the condition never changed → infinite loop (needs an if, checked once per unit)
# - queue[0] only LOOKS at the front: moving back needs popleft() + heappush(heap, ...) (heappush needs the heap)
# - time never increased; then "while heap and queue" never ran (the queue is empty at the start → needs or)
# - with or: heappop on an empty heap / queue[0] on an empty deque → IndexError → check "if heap" / "if queue and ..."


# ---------------------------------------------------------------------------------------------------------------
# Solution (mine)
class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        counts = {}
        for task in tasks:                                  # t rounds
            counts[task] = counts.get(task, 0) + 1          # O(1) each; the dict ends with u ≤ 26 entries
        heap = []
        for count in counts.values():                       # u ≤ 26 rounds
            heapq.heappush(heap, -count)                    # negative → max-heap; O(log u) = O(1)
        queue = deque()                                     # cooling tasks: (count left, ready_time)
        time = 0
        while heap or queue:                                # until nothing is ready AND nothing is cooling
            time += 1                                       # the unit we're in now
            if heap:                                        # a task is ready → run it (else: idle unit)
                ready_count = -heapq.heappop(heap)          # the most copies left (flip back)
                ready_count -= 1                            # one copy runs
                if ready_count != 0:                        # only a task that RAN this unit goes to cooling
                    ready_time = time + n
                    queue.append((ready_count, ready_time))
            if queue and queue[0][1] == time:               # check "not empty" first, then the front
                ready_count, ready_time = queue.popleft()   # take it OUT of the queue
                heapq.heappush(heap, -ready_count)          # and back into the ready heap
        return time


# ---------------------------------------------------------------------------------------------------------------
# Trace table (real run): ["A","A","A","B","B","B"], n = 2 → counts {A: 3, B: 3} → heap of counts [3, 3]
"""
time  Run?                    queue after the run (count, ready)   Back to heap?        heap after (real counts)
1     run a 3 → 2 left        [(2, 3)]                             no (ready at 3)      [3]
2     run a 3 → 2 left        [(2, 3), (2, 4)]                     no                   []
3     heap empty → IDLE       [(2, 3), (2, 4)]                     yes: (2, 3)          [2]
4     run a 2 → 1 left        [(2, 4), (1, 6)]                     yes: (2, 4)          [2]
5     run a 2 → 1 left        [(1, 6), (1, 7)]                     no                   []
6     IDLE                    [(1, 6), (1, 7)]                     yes: (1, 6)          [1]
7     run a 1 → 0: not queued [(1, 7)]                             yes: (1, 7)          [1]
8     run a 1 → 0             []                                   no                   []
heap and queue empty → return 8   (with letters: A B idle A B idle A B)

SolutionFirst at time 3: nothing was popped, but count was still 2 (from time 2) → it appended (2, 5),
a third task with 2 copies that never existed → 9 instead of 8.
"""


# ---------------------------------------------------------------------------------------------------------------
# Complexity (every step written out)
"""
t = len(tasks), u = number of DIFFERENT tasks, n = cooling time (n already has this meaning in the problem).
u ≤ 26 because of the constraint "tasks[i] is an uppercase English letter" (A–Z).
→ the dict, the heap and the queue hold at most 26 values → each heap push/pop O(log u) = O(log 26) = O(1).
  (Without that constraint, u could be up to t, and each push/pop would cost O(log t).)

TIME (rounds × cost of one round):
  counting loop:  t rounds × O(1)                                  = O(t)
  building heap:  u rounds × O(log u), u ≤ 26                      = O(1)
  while loop:     one round per TIME UNIT, and a unit is either a RUN or an IDLE:
                    runs  = t                  (each task runs exactly once, 1 unit)
                    idles ≤ n after each run   (after n units, the task that just ran is ready again)
                  worst case (one letter only, nothing fills the gaps):
                    exact: t + (t - 1) × n     (no idles needed after the LAST task)
                    bound: t + t × n = t × (n + 1)   (the 1 = the run, the n = its gap)
                  e.g. AAAA, n = 3: exact 4 + 3 × 3 = 13 (real answer), bound 4 × 4 = 16
                  (Check formulas with n ≠ 1: with n = 1, t × n = t and mistakes hide.)
                  each round: at most 1 pop + 1 push + deque O(1)  = O(1)
                                                                   = O(t × (n + 1))
  total = O(t + 1 + t × (n + 1))
        = O(t × (n + 1))              ← keep the biggest part
        = O(t × n)                    ← for n ≥ 1, drop the + 1; with n = 0 it's O(t)

  Real runs: AAAA, n = 3 → 13 rounds (t × (n + 1) = 16); 10 × A, n = 5 → 55 (60);
             ABCDEFGHIJ, n = 5 → 10 (no idle needed).

SPACE: dict ≤ 26 + heap ≤ 26 + queue ≤ 26 → O(u) = O(1).

Optional for the revision: a maths formula, max(t, (maxCount - 1) × (n + 1) + number of tasks with maxCount),
gives the answer in O(t) without simulating idle units.
"""


if __name__ == "__main__":
    tests = [
        (["A", "A", "A", "B", "B", "B"], 2, 8),     # LeetCode example: 2 idle units
        (["A", "C", "A", "B", "D", "B"], 1, 6),     # no idle needed
        (["A", "A", "A", "B", "B", "B"], 3, 10),    # 4 idle units
        (["A", "A", "A", "B", "B", "B"], 0, 6),     # n = 0: no cooling
        (["A"], 5, 1),                              # one task: no idle after the last run
        (["A", "A", "A", "B"], 1, 5),               # greedy: A first (B first would give 6)
        (["A", "A", "A", "A"], 3, 13),              # one letter: n idle units after every run but the last
    ]
    for cls in (SolutionFirst, Solution):
        print(cls.__name__)
        for tasks, n, expected in tests:
            got = cls().leastInterval(tasks, n)
            print(" ", "".join(tasks), "n =", n, "→", got, "| expected", expected, "✅" if got == expected else "❌")


# What I learned:
# - Only counts matter (dict counting); greedy = run the ready task with the most copies left (max-heap, negatives).
# - Time simulation with two holders: a max-heap (ready) and a FIFO deque of (count, ready_time) (cooling).
#   Ready times only go up, so only the queue's FRONT needs checking, once per time unit (if, not while).
# - Loop "while heap or queue": the heap can be empty while tasks are still cooling → idle units.
# - Guard before reading: "if heap" before heappop, "if queue and queue[0]..." before looking at the front.
# - An if outside the block it belongs to runs every round, with OLD variable values (the idle-unit copy bug).
# - unary minus works on one number: -counts.values() is a TypeError; negate each count in a loop.
# - Complexity: don't reuse n (it's the cooling time here); name t, u, n. A constraint (A–Z → u ≤ 26)
#   can make a heap O(1) per operation. The while loop runs once per TIME UNIT, so it's O(t × n), not O(t).
# - Big-O keeps the inputs that can grow (t = len(tasks), n = cooling time), even though LeetCode limits them for its tests.
#   A number fixed by WHAT the data is (letters A–Z → at most 26 different tasks) is a constant → O(26) = O(1).
#   Test: "could a bigger input make it bigger without changing the problem?"
#   In an interview, name the assumption: "O(1) space because at most 26 letters; O(u) if tasks could be anything."