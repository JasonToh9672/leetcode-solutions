# 3. Longest Substring Without Repeating Characters
# https://leetcode.com/problems/longest-substring-without-repeating-characters/
# Pattern: sliding window + set (grow on the right, shrink from the left)
# Time complexity: O(n), n = len(s)
# Space complexity: O(min(n, m)), m = how many different characters are possible (here at most 95 → O(1))
# LeetCode runtime: 208 ms


# ---------------------------------------------------------------------------------------------------------------
# The problem in my words
"""
Return the LENGTH of the longest substring with no repeated character.
Substring = characters in a row, without gaps.

"pwwkew" → 3, because of "wke". "pwke" has a gap, so it doesn't count.
"""


# ---------------------------------------------------------------------------------------------------------------
# Solution (mine, first attempt, from a blank file)
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        best = 0
        seen = set()                                # the characters inside the window now
        for right in range(len(s)):
            while s[right] in seen:                 # shrink until s[right] is no longer in the window
                seen.remove(s[left])                # first take the left character out
                left += 1                           # then move left past it
            seen.add(s[right])                      # grow: now it's safe to add
            best = max(best, right - left + 1)      # window size: + 1 because both ends are included
        return best


# ---------------------------------------------------------------------------------------------------------------
# Trace: s = "pwwkew"
"""
index   0  1  2  3  4  5
s       p  w  w  k  e  w

right  s[right]  already in the window?  take out     left  window     size  best
0      p         no                      nothing      0     {p}        1     1
1      w         no                      nothing      0     {p, w}     2     2
2      w         yes                     p, then w    2     {w}        1     2
3      k         no                      nothing      2     {w, k}     2     2
4      e         no                      nothing      2     {w, k, e}  3     3
5      w         yes                     w            3     {k, e, w}  3     3

Row 2, step by step: the window is {p, w} and the new character is w.
  remove p → {w}, but w is still in it
  remove w → empty, so the while stops
  add w    → {w}
"""


# ---------------------------------------------------------------------------------------------------------------
# Complexity
"""
n = len(s).
m = how many different characters are possible.

TIME:
  for:   right moves n times                             = O(n)
  while: left moves at most n times in the WHOLE run,
         because it only goes forward                    = O(n)
  in, add, remove on a set                               = O(1) each
  total = O(n) + O(n)
        = O(2n)
        = O(n)          ← drop the constant

SPACE (the most the set holds at one moment):
  it can't hold more than the string has                 → at most n
  it never holds the same character twice                → at most m
  the smaller limit wins                                 = O(min(n, m))
  s has only English letters, digits, symbols and spaces → m is at most 95, a constant
  so here                                                = O(1)
"""

# ---------------------------------------------------------------------------------------------------------------
# The three "why" questions
"""
1) Why is the space O(min(n, m)), and not just O(n)?

The space is the most the set holds at one moment.
Two things limit it, and the SMALLER one wins:
- n: the set can't hold more characters than the string has.
- m: the set never holds the same character twice,
     so it can't hold more than the number of different characters that exist (at most 95 here).

s                   n        m    the set holds at most   which limit wins
"abc"               3        95   3                       n: the string is short
47,500 characters   47,500   95   95                      m: there are no more different characters

O(n) isn't wrong, but for the long string it suggests up to 47,500 values, when the real maximum is 95.


2) Why is it O(n) with a while inside a for?

Because left never goes back. Count the moves for "pwwkew" (n = 6):

right                    0  1  2  3  4  5   total
moves of right (for)     1  1  1  1  1  1   6
moves of left (while)    0  0  2  0  0  1   3

One round can have 2 moves, but the TOTAL can never pass 6,
because each character is taken out at most once.
So the whole run is at most n + n = 2n moves = O(n).
It would be O(n²) if the while started again from the beginning in every round.


3) Why check before adding?

The question is "was this character ALREADY in the window?"
I can only ask that before I add it.
After adding, the answer is always yes, because I just put it there.

"pwwkew"                    check first (my code)       add first
right = 2, w (a repeat)     w in seen? yes, correct     yes
right = 3, k (no repeat)    k in seen? no, correct      yes, WRONG: it finds the k I just added

Adding first returns 0 for "pwwkew":
every character looks like a repeat, so the while empties the window every time.
With total (the orders example), adding first was fine, because total still shows the problem afterwards (8 > 7).
"""


if __name__ == "__main__":
    tests = [
        ("abcabcbb", 3),        # LeetCode example 1: abc
        ("bbbbb", 1),           # LeetCode example 2: b
        ("pwwkew", 3),          # LeetCode example 3: the trace above
        ("pwwk", 2),            # gives 3 if the while is an if
        ("", 0),                # empty string: the for never runs
        (" ", 1),               # a space is a character too
    ]
    solution = Solution()
    for text, expected in tests:
        got = solution.lengthOfLongestSubstring(text)
        print(repr(text), "→", got, "✅" if got == expected else "❌")      # repr shows the quotes


# What I learned:
# - Sliding window: right grows the window, and left shrinks it while the window breaks the rule.
# - Here the rule is "no repeated character", so I remember the window's characters in a set.
# - I check BEFORE adding, because a set ignores a value it already has,
#   so after adding I couldn't see that it was a repeat.
# - It must be while, not if, because taking out one character may not be enough ("pww": p, then w).
# - Window size = right - left + 1, because both ends are included.
# - A while inside a for can still be O(n) when it continues from where it stopped:
#   left moves at most n times in the whole run, not in each round.
# - It's only safe if adding more on the right can never repair a broken window.
#   A repeat stays a repeat, so it's safe here. A total with negative numbers isn't.