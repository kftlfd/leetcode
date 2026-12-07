"""
Leetcode
2026-12-07
2086. Minimum Number of Food Buckets to Feed the Hamsters
Medium

You are given a 0-indexed string hamsters where hamsters[i] is either:

    'H' indicating that there is a hamster at index i, or
    '.' indicating that index i is empty.

You will add some number of food buckets at the empty indices in order to feed the hamsters. A hamster can be fed if there is at least one food bucket to its left or to its right. More formally, a hamster at index i can be fed if you place a food bucket at index i - 1 and/or at index i + 1.

Return the minimum number of food buckets you should place at empty indices to feed all the hamsters or -1 if it is impossible to feed all of them.



Example 1:
Input: hamsters = "H..H"
Output: 2
Explanation: We place two food buckets at indices 1 and 2.
It can be shown that if we place only one food bucket, one of the hamsters will not be fed.

Example 2:
Input: hamsters = ".H.H."
Output: 1
Explanation: We place one food bucket at index 2.

Example 3:
Input: hamsters = ".HHH."
Output: -1
Explanation: If we place a food bucket at every empty index as shown, the hamster at index 2 will not be able to eat.

 

Constraints:

    1 <= hamsters.length <= 10^5
    hamsters[i] is either'H' or '.'.


Hint 1
When is it impossible to feed all the hamsters?
Hint 2
When one or more hamsters do not have an empty space adjacent to it.
Hint 3
Assuming all previous hamsters are fed. If there is a hamster at index i and you are able to place a bucket at index i - 1 or i + 1, where should you put it?
Hint 4
It is always better to place a bucket at index i + 1 because it can feed the next hamster as well.
"""


class Solution:
    """
    Runtime 36ms Beats 44.30%
    Memory 20.37MB Beats 49.12%
    """

    def minimumBuckets(self, hamsters: str) -> int:
        arr = list(hamsters)
        n = len(arr)
        ans = 0

        for i in range(n):
            c = arr[i]
            if c != "H":
                continue
            if i > 0 and arr[i-1] == "B":
                continue
            if i < n-1 and arr[i+1] == ".":
                arr[i+1] = "B"
                ans += 1
                continue
            if i > 0 and arr[i-1] == ".":
                arr[i-1] = "B"
                ans += 1
                continue
            return -1

        return ans


class Solution1:
    """
    leetcode solution: Greedy
    Runtime 22ms Beats 82.89%
    Memory 19.79MB Beats 85.96%
    """

    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        i = ans = 0
        while i < n:
            if hamsters[i] == "H":
                if i + 1 < n and hamsters[i + 1] == ".":
                    ans += 1
                    # Skip the next two positions.
                    i += 2
                elif i - 1 >= 0 and hamsters[i - 1] == ".":
                    ans += 1
                else:
                    return -1
            i += 1
        return ans


class Solution2:
    """
    https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters/editorial/comments/3615596/
    Runtime 1ms Beats 96.49%
    Memory 19.71MB Beats 85.96%
    """

    def minimumBuckets(self, hamsters: str) -> int:
        if "HHH" in "H" + hamsters + "H":
            return -1
        return hamsters.count("H") - hamsters.count("H.H")
