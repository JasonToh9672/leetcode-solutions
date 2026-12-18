# 355. Design Twitter
# https://leetcode.com/problems/design-twitter/
# Pattern: design problem (state on self: dict of tweet lists + dict of follow sets + a time counter);
#          feed = collect the tweets of the user + followees into a max-heap by time (negatives), pop up to 10
# Time complexity: postTweet / follow / unfollow O(1); getNewsFeed O(f + N log N) → O(N log N) when every person has a tweet
#                  (f = people followed, N = tweets of the user + followees)
# Space complexity: O(P + F) stored (P = all posts, F = all follow pairs); getNewsFeed uses O(N) for its heap
# LeetCode runtime: 30 ms

import heapq


# ---------------------------------------------------------------------------------------------------------------
# The problem in my words
"""
One Twitter object, many method calls (a design problem like 703).
- postTweet(userId, tweetId): the user posts a tweet (tweet IDs are unique, but NOT in time order).
- getNewsFeed(userId): up to 10 tweet IDs from the user AND everyone they follow, newest first.
- follow / unfollow(followerId, followeeId). A user cannot follow themselves.

LeetCode's example: post 5 → feed [5]; follow 2, 2 posts 6 → feed [6, 5]; unfollow 2 → feed [5].

State:
- self.tweets    = {userId: [(time, tweetId), ...]}   (append → oldest → newest)
- self.following = {userId: {followeeId, ...}}         (a set: no duplicates, "in" is O(1))
- self.time      = my own clock, +1 on every post      (tweet IDs can't be used for "newest")

First attempt: none separate (no sort version). I went straight to the heap.
"""


# ---------------------------------------------------------------------------------------------------------------
# Solution (mine)
class Twitter:

    def __init__(self):
        self.tweets = {}        # userId → list of (time, tweetId)
        self.time = 0           # +1 on every post, so a bigger time = newer
        self.following = {}     # followerId → set of followeeIds (NOT self.follow: that name is the method)

    def postTweet(self, userId: int, tweetId: int) -> None:
        if userId not in self.tweets:                       # step 1: create the list the first time
            self.tweets[userId] = []
        self.time += 1                                      # move the clock first, then use it
        self.tweets[userId].append((self.time, tweetId))    # step 2: change it in place (no "=" in front)

    def getNewsFeed(self, userId: int) -> list[int]:
        heap = []                                           # LOCAL: a new heap for every feed call
        followees = self.following.get(userId, set())       # read: someone who follows nobody → empty set
        for followee in followees:
            for time, tweetId in self.tweets.get(followee, []):     # read: no tweets → []
                heapq.heappush(heap, (-time, tweetId))              # -time → max-heap by time (newest on top)
        for time, tweetId in self.tweets.get(userId, []):           # the user's OWN tweets belong in the feed too
            heapq.heappush(heap, (-time, tweetId))

        result_feed = []
        while heap and len(result_feed) < 10:               # stop at 10, or when there are fewer tweets
            _, result_tweet_id = heapq.heappop(heap)        # the newest tweet left (the time isn't needed)
            result_feed.append(result_tweet_id)
        return result_feed                                  # storage (self.tweets) was only READ, never changed

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.following:                # step 1: create the set the first time
            self.following[followerId] = set()
        self.following[followerId].add(followeeId)          # step 2: change it in place

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.following:                    # the FOLLOWER must have a set to remove from
            self.following[followerId].discard(followeeId)  # discard: no error if they weren't following


# Bugs on the way (fixed one at a time from failing tests):
# - x = d.get(k, []).append(...) / .add(...): append/add/discard/heappush change the object and return None,
#   so None was stored. Adding needs 2 steps: create the key if missing, then change it in place.
#   d.get(k, []) is only for READING: for a missing key it gives a NEW empty list that is never stored.
# - self.follow = {} replaced the follow METHOD on the object → TypeError: 'dict' object is not callable.
# - self.time + 1 only calculated a number: the clock stayed 0, so every tweet had time 1.
# - getNewsFeed popped from the STORED list → the user's tweets were deleted after one feed call.
# - The feed only had the followees (not the user's own tweets), and only each one's newest ([-1]).
# - self.users[followee] → KeyError for a followee with no tweets → .get(followee, []).
# - unfollow checked "followeeId in self.following" instead of the follower.
# - The heap was self.feed (on the object), so leftovers would come back in the next feed call → local heap.


# ---------------------------------------------------------------------------------------------------------------
# Trace (real run)
"""
Posts: user 1 → 101 (time 1), user 2 → 201 (time 2), user 1 → 102 (time 3), user 2 → 202 (time 4),
       user 3 → 301 (time 5). User 1 follows only 2.

self.tweets = {1: [(1, 101), (3, 102)], 2: [(2, 201), (4, 202)], 3: [(5, 301)]}
getNewsFeed(1): feed users = user 1 + followees {2} → pushes (-2, 201), (-4, 202), (-1, 101), (-3, 102)

Pop (smallest stored first)   result_feed after
(-4, 202)                     [202]
(-3, 102)                     [202, 102]
(-2, 201)                     [202, 102, 201]
(-1, 101)                     [202, 102, 201, 101]   → heap empty → stop (fewer than 10)
Tweet 301 is left out: user 1 doesn't follow user 3.
"""


# ---------------------------------------------------------------------------------------------------------------
# Complexity (every step written out)
"""
N = the tweets of the user + their followees (what getNewsFeed collects).
f = how many people the user follows.

postTweet:  1 key check + 1 append            = O(1)
follow:     1 key check + 1 set add           = O(1)
unfollow:   1 key check + 1 set discard       = O(1)

getNewsFeed:
  outer loop:  f + 1 rounds (one per person: the followees + the user)    = O(f)
  inner loops: each person's OWN tweets → the inner count is the TOTAL over all people,
               not per round, so ADD the parts: 5 + 10 + 0 = N pushes (each tweet once)
               × O(log N) per push                                        = O(N log N)
  pops:        at most 10 × O(log N)                                      = O(log N)
  total = O(f) + O(N log N) + O(log N)      ← one after another: add, keep the biggest
        = O(f + N log N)                    ← different letters: keep both
        = O(N log N) only if every person has at least one tweet (then f ≤ N)
  (Not f × N log N: that would push every tweet once per person. See Time_And_Space_Complexity.py.)

Space:
  stored:  every post once (P) + every follow pair once (F)  = O(P + F)
  in getNewsFeed:  the local heap holds up to N tuples       = O(N), freed when the call ends

Optional, for the revision: keep only ONE note per feed user in the heap (their newest tweet),
and after each pop push that user's next older tweet → the heap holds only f + 1 notes
(see the lesson's Part 4).
"""


if __name__ == "__main__":
    def check(label, got, expected):
        print(" ", label, "→", got, "| expected", expected, "✅" if got == expected else "❌")

    t = Twitter()                       # LeetCode example
    t.postTweet(1, 5)
    check("post 5, feed(1)", t.getNewsFeed(1), [5])
    t.follow(1, 2)
    t.postTweet(2, 6)
    check("follow 2, 2 posts 6, feed(1)", t.getNewsFeed(1), [6, 5])
    t.unfollow(1, 2)
    check("unfollow 2, feed(1)", t.getNewsFeed(1), [5])

    t = Twitter()                       # a followee who never posted
    t.follow(1, 2)
    check("follow a user with no tweets", t.getNewsFeed(1), [])

    t = Twitter()                       # ALL of a followee's tweets, not only the newest
    t.postTweet(2, 201)
    t.postTweet(2, 202)
    t.follow(1, 2)
    check("followee with 2 tweets", t.getNewsFeed(1), [202, 201])

    t = Twitter()                       # unfollow someone never followed: no crash
    t.unfollow(1, 2)
    check("unfollow never-followed", t.getNewsFeed(1), [])

    t = Twitter()                       # more than 10 tweets: exactly 10, newest first, storage untouched
    for i in range(15):
        t.postTweet(1, 100 + i)
    expected = [114, 113, 112, 111, 110, 109, 108, 107, 106, 105]
    check("15 tweets, 1st feed", t.getNewsFeed(1), expected)
    check("15 tweets, 2nd feed (same)", t.getNewsFeed(1), expected)

    t = Twitter()                       # the trace above: user 3 not followed
    t.postTweet(1, 101)
    t.postTweet(2, 201)
    t.postTweet(1, 102)
    t.postTweet(2, 202)
    t.postTweet(3, 301)
    t.follow(1, 2)
    check("trace (user 3 not followed)", t.getNewsFeed(1), [202, 102, 201, 101])


# What I learned:
# - A design problem keeps several pieces of state on self: a dict of lists, a dict of sets, a time counter.
#   Tweet IDs aren't in time order, so "newest" needs my own clock (self.time += 1 on every post).
# - Two kinds of operations: some make a NEW value (get(k, 0) + 1, sorted, upper) → store it with =.
#   Others change the object in place (append, add, discard, heappush) → they return None, so no = in front.
# - Adding to a dict of lists/sets: 2 steps. Create the key if it's missing, then change dict[key] in place.
#   d.get(k, []) is only for READING: a missing key gives a new empty list that is never stored.
# - Don't name an attribute like a method: self.follow = {} hides the follow() method.
# - getNewsFeed only READS storage: build a LOCAL heap from copies, pop from the heap, never from self.tweets.
# - Feed users = the user + their followees. Check "follower has a set" before discard.
# - Collect everything + heap + pop 10 is O(N log N); keeping one note per user would be faster (revision).