"""
Leetcode
2026-12-12
3732. Maximum Product of Three Elements After One Replacement
Medium

You are given an integer array nums.

You must replace exactly one element in the array with any integer value in the range [-10^5, 10^5] (inclusive).

After performing this single replacement, determine the maximum possible product of any three elements at distinct indices from the modified array.

Return an integer denoting the maximum product achievable.

 

Example 1:
Input: nums = [-5,7,0]
Output: 3500000
Explanation:
Replacing 0 with -105 gives the array [-5, 7, -105], which has a product (-5) * 7 * (-105) = 3500000. The maximum product is 3500000.

Example 2:
Input: nums = [-4,-2,-1,-3]
Output: 1200000
Explanation:
Two ways to achieve the maximum product include:
    [-4, -2, -3] → replace -2 with 105 → product = (-4) * 105 * (-3) = 1200000.
    [-4, -1, -3] → replace -1 with 105 → product = (-4) * 105 * (-3) = 1200000.
The maximum product is 1200000.

Example 3:
Input: nums = [0,10,0]
Output: 0
Explanation:
There is no way to replace an element with another integer and not have a 0 in the array. Hence, the product of all three elements will always be 0, and the maximum product is 0.

 

Constraints:

    3 <= nums.length <= 10^5
    -10^5 <= nums[i] <= 10^5


"""


class Solution:
    """
    Runtime 126ms Beats 35.43%
    Memory 31.72MB Beats 77.95%
    """

    def maxProduct(self, nums: list[int]) -> int:
        vals = sorted(map(abs, nums), reverse=True)
        return vals[0] * vals[1] * 10**5


class Solution1:
    """
    leetcode solution 1: Greedy
    Runtime 37ms Beats 80.31%
    Memory 32.00MB Beats 37.80%
    """

    def maxProduct(self, nums: list[int]) -> int:
        mx = 0
        mx2 = 0
        for x in nums:
            x = abs(x)
            if x > mx:
                mx2 = mx
                mx = x
            elif x > mx2:
                mx2 = x
        return mx * mx2 * 100000
