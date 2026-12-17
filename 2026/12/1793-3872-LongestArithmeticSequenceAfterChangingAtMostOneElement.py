"""
Leetcode
2026-12-17
3872. Longest Arithmetic Sequence After Changing At Most One Element
Medium

You are given an integer array nums.

A subarray is arithmetic if the difference between consecutive elements in the subarray is constant.

You can replace at most one element in nums with any integer. Then, you select an arithmetic subarray from nums.

Return an integer denoting the maximum length of the arithmetic subarray you can select.

 

Example 1:

Input: nums = [9,7,5,10,1]

Output: 5

Explanation:

    Replace nums[3] = 10 with 3. The array becomes [9, 7, 5, 3, 1].
    Select the subarray [9, 7, 5, 3, 1], which is arithmetic because consecutive elements have a common difference of -2.

Example 2:

Input: nums = [1,2,6,7]

Output: 3

Explanation:

    Replace nums[0] = 1 with -2. The array becomes [-2, 2, 6, 7].
    Select the subarray [-2, 2, 6, 7], which is arithmetic because consecutive elements have a common difference of 4.

 

Constraints:

    4 <= nums.length <= 10^5
    1 <= nums[i] <= 10^5


Hint 1
Precompute L[i] = length of longest arithmetic subarray ending at i using fixed differences.
Hint 2
Precompute R[i] = length of longest arithmetic subarray starting at i.
Hint 3
For each index i as the replaced element, check if neighbors allow a common difference d = (nums[i+1] - nums[i-1]) / 2 and combine L[i-1] and R[i+1].
Hint 4
Also consider extending only left or only right, and take the maximum over all positions.
"""


class Solution1:
    """
    leetcode solution: Prefix and Suffix Decomposition
    Runtime 1200ms Beats 12.86%
    Memory 54.07MB Beats 5.26%
    """

    def longestArithmetic(self, nums: list[int]) -> int:
        n = len(nums)

        # pre[i]: the longest arithmetic subarray ending at nums[i]
        # Store the length and common difference, respectively
        pre = [[1, 0] for _ in range(n)]

        ans = 1

        for i in range(1, n):
            d = nums[i] - nums[i - 1]

            if pre[i - 1][1] == d:
                pre[i] = [pre[i - 1][0] + 1, d]
            else:
                pre[i] = [2, d]

            ans = max(ans, pre[i][0])

        # The entire array is already an arithmetic subarray
        if ans == n:
            return n

        # Modify an element adjacent to the longest arithmetic subarray;
        # this always increases its length by 1
        ans += 1

        # suf[i]: the longest arithmetic subarray starting at nums[i]
        suf = [[1, 0] for _ in range(n)]

        for i in range(n - 2, -1, -1):
            d = nums[i + 1] - nums[i]

            if suf[i + 1][1] == d:
                suf[i] = [suf[i + 1][0] + 1, d]
            else:
                suf[i] = [2, d]

        # Enumerate the element to modify
        for i in range(1, n - 1):
            d = nums[i + 1] - nums[i - 1]

            # The modified element must be an integer
            if d % 2 != 0:
                continue

            diff = d // 2

            # Case 1: Append two elements to the left arithmetic subarray
            if pre[i - 1][1] == diff:
                ans = max(ans, pre[i - 1][0] + 2)

            # Case 2: Prepend two elements to the right arithmetic subarray
            if suf[i + 1][1] == diff:
                ans = max(ans, suf[i + 1][0] + 2)

            # Case 3: Connect the arithmetic subarrays on both sides
            if pre[i - 1][1] == diff and suf[i + 1][1] == diff:
                ans = max(ans, pre[i - 1][0] + suf[i + 1][0] + 1)

        return ans
