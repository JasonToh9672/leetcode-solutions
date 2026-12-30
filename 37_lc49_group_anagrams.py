# 49. Group Anagrams
# https://leetcode.com/problems/group-anagrams/
# Pattern: group with a dict (key → list)
# Time complexity: O(n × k log k), n = number of words, k = length of the longest word
# Space complexity: O(n × k) for the keys
# LeetCode runtime: 16 ms


# ---------------------------------------------------------------------------------------------------------------
# The problem in my words
"""
Put the words that are anagrams of each other in the same group.
Anagrams = the same letters, each the same number of times, in another order.
Any order of the groups is fine.

["eat", "tea", "tan", "ate", "nat", "bat"] → [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]

The only real question: what is the key?
It must be equal for "eat", "tea" and "ate", but different for "tan".
- len(word) doesn't work: "eat" and "tan" are both 3.
- Only the ORDER of the letters is different in anagrams, so I put the letters in one fixed order:
  "eat" → "aet", "tea" → "aet", "ate" → "aet", but "tan" → "ant".
"""


# ---------------------------------------------------------------------------------------------------------------
# Solution (mine; one hint: compare the letters and their order)
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = {}                                 # sorted letters → list of words
        for word in strs:
            key = "".join(sorted(word))             # A  "tea" → ["a", "e", "t"] → "aet" (a list can't be a key)
            groups[key] = groups.get(key, [])       # B  new key → store an empty list, old key → keep its list
            groups[key].append(word)                # C  add the ORIGINAL word, not the key
        return list(groups.values())                # only the groups, without the keys


# ---------------------------------------------------------------------------------------------------------------
# Trace: strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
"""
word    A: key   B: new key?   groups after C
"eat"   "aet"    yes           {"aet": ["eat"]}
"tea"   "aet"    no            {"aet": ["eat", "tea"]}
"tan"   "ant"    yes           {"aet": ["eat", "tea"], "ant": ["tan"]}
"ate"   "aet"    no            {"aet": ["eat", "tea", "ate"], "ant": ["tan"]}
"nat"   "ant"    no            {"aet": ["eat", "tea", "ate"], "ant": ["tan", "nat"]}
"bat"   "abt"    yes           {"aet": ["eat", "tea", "ate"], "ant": ["tan", "nat"], "abt": ["bat"]}
"""


# ---------------------------------------------------------------------------------------------------------------
# Complexity
"""
n = number of words.
k = length of the longest word.

TIME = rounds × cost of one round
  for word in strs:                 n rounds
    sorted(word)                    O(k log k)      ← k, because it sorts the letters of ONE word
    "".join(...)                    O(k)
    groups.get, append              O(k) at most    ← the dict has to read the key's letters once
  one round = O(k log k) + O(k) + O(k)
            = O(k log k)            ← keep the biggest
  total     = O(n × k log k)

SPACE = number of entries × size of one entry
  keys: up to n keys, each with up to k letters        = O(n × k)       # because worst case maybe each key one word
  lists: n words in total, but only references to
         the words in strs, not copies                 = O(n)           # the str is there, not we created new, so just 1 arrow point O(1) -> O(n) x O(1) =O(n)
  sorted(word): one list at a time, then it's gone     = O(k)           # the sorted for each word
  total = O(n × k) + O(n) + O(k)
        = O(n × k)                  ← keep the biggest
        
# How I count space (from my questions on 49):
# - Ask for each line: does it make something NEW, or only point to something that exists?
#   "".join(sorted(word))    → new text: costs its letters (k)
#   groups[key].append(word) → only an arrow to a word in strs: costs 1
# - Then add everything up, for the worst case:
#   keys:   at most n keys × at most k letters = n × k
#   values: n words × 1 arrow                  = n
#   total = O(n × k)
        
Worst case for the keys: no two words are anagrams.
["eat", "tan", "bat"] → "aet", "ant", "abt" = 3 keys × 3 letters = 9 letters

Compare with 1 (Two Sum): {number: index}. One entry has a fixed size, O(1), so n entries = O(n).
"""


if __name__ == "__main__":
    tests = [
        (["eat", "tea", "tan", "ate", "nat", "bat"], [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]),
        ([""], [[""]]),                                 # one empty word
        (["a"], [["a"]]),
        (["", ""], [["", ""]]),                         # two empty words are anagrams
        (["aab", "abb"], [["aab"], ["abb"]]),           # the same different letters, but other counts
    ]

    def tidy(groups):                                   # any order is fine → sort before comparing
        return sorted(sorted(group) for group in groups)

    for strs, expected in tests:
        got = Solution().groupAnagrams(strs)
        print("✅" if tidy(got) == tidy(expected) else "❌", strs, "→", got)


# What I learned:
# - Grouping with a dict: two things belong together exactly when their keys are equal.
#   So the real work is to find a good key.
# - For anagrams, the key is the letters in sorted order. Only the order was different, so sorting removes it.
# - A key must not be able to change: strings, numbers and tuples work.
#   A list gives TypeError: unhashable type: 'list'.
# - sorted() returns a list, and "".join(list) makes it a string again, so it can be a key.
# - groups[key] = groups.get(key, []) stores the new list. .get(key, []) alone doesn't store it (355).
# - Big-O of sorting: ask WHAT is being sorted. Here it's one word (k letters), not the n words.
# - Space: new text costs its letters, an arrow to something that exists costs 1. Then add everything up.
# - Never use str as a variable name: it hides Python's own str().