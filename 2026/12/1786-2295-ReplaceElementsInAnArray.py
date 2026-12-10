"""
Leetcode
2026-12-10
2295. Replace Elements in an Array
Medium

You are given a 0-indexed array nums that consists of n distinct positive integers. Apply m operations to this array, where in the ith operation you replace the number operations[i][0] with operations[i][1].

It is guaranteed that in the ith operation:

    operations[i][0] exists in nums.
    operations[i][1] does not exist in nums.

Return the array obtained after applying all the operations.

 

Example 1:
Input: nums = [1,2,4,6], operations = [[1,3],[4,7],[6,1]]
Output: [3,2,7,1]
Explanation: We perform the following operations on nums:
- Replace the number 1 with 3. nums becomes [3,2,4,6].
- Replace the number 4 with 7. nums becomes [3,2,7,6].
- Replace the number 6 with 1. nums becomes [3,2,7,1].
We return the final array [3,2,7,1].

Example 2:
Input: nums = [1,2], operations = [[1,3],[2,1],[3,2]]
Output: [2,1]
Explanation: We perform the following operations to nums:
- Replace the number 1 with 3. nums becomes [3,2].
- Replace the number 2 with 1. nums becomes [3,1].
- Replace the number 3 with 2. nums becomes [2,1].
We return the array [2,1].

 

Constraints:

    n == nums.length
    m == operations.length
    1 <= n, m <= 10^5
    All the values of nums are distinct.
    operations[i].length == 2
    1 <= nums[i], operations[i][0], operations[i][1] <= 10^6
    operations[i][0] will exist in nums when applying the ith operation.
    operations[i][1] will not exist in nums when applying the ith operation.


Hint 1
Can you think of a data structure that will allow you to store the position of each number?
Hint 2
Use that data structure to instantly replace a number with its new value.
"""


class Solution1:
    """
    leetcode solution 1: Hash Table + Forward Traversal
    Runtime 68ms Beats 60.00%
    Memory 67.70MB Beats 41.57%
    """

    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos = {x: i for i, x in enumerate(nums)}

        for x, y in operations:
            index = pos[x]
            nums[index] = y
            pos.pop(x)
            pos[y] = index

        return nums


class Solution2:
    """
    leetcode solution 2: Hash Table + Reverse Traversal
    Runtime 41ms Beats 97.65%
    Memory 57.32MB Beats 81.18%
    """

    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        trans = {}
        for x, y in reversed(operations):
            trans[x] = trans.get(y, y)

        for i, x in enumerate(nums):
            nums[i] = trans.get(x, x)
        return nums
